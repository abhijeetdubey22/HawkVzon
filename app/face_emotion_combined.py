# face_emotion_combined.py
import cv2
import face_recognition
import numpy as np
import os
import time
from emotion_predictor import EmotionClassifier
from silhouette_segmenter import SilhouetteSegmenter
import pyttsx3
import csv
from datetime import datetime
import threading
import queue
import sys
import json
import math
import io
import hashlib
import hmac
import base64

try:
    from cryptography.fernet import Fernet
except ImportError:
    class Fernet:
        def __init__(self, key):
            if isinstance(key, str):
                key = key.encode("utf-8")
            self._key = hashlib.sha256(key).digest()

        def decrypt(self, token):
            if isinstance(token, str):
                token = token.encode("utf-8")
            raw = base64.urlsafe_b64decode(token)
            if len(raw) < 49 or raw[0] != 0x80:
                raise ValueError("Invalid token format")
            nonce = raw[1:17]
            tag = raw[-32:]
            ct = raw[17:-32]
            expected_tag = hmac.new(self._key, nonce + ct, hashlib.sha256).digest()
            if not hmac.compare_digest(tag, expected_tag):
                raise ValueError("Token verification failed")
            keystream = b""
            block = 0
            while len(keystream) < len(ct):
                keystream += hmac.new(self._key, nonce + block.to_bytes(4, "big"), hashlib.sha256).digest()
                block += 1
            return bytes(b ^ k for b, k in zip(ct, keystream))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Asynchronous, non-blocking TTS engine & Alert Dispatcher
speech_queue = queue.Queue()

def tts_worker():
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 160)
        while True:
            text = speech_queue.get()
            if text is None:
                break
            try:
                engine.say(text)
                engine.runAndWait()
            except Exception as e:
                print(f"[TTS Error] {e}")
            speech_queue.task_done()
    except Exception as e:
        print(f"[TTS Init Error] {e}")

threading.Thread(target=tts_worker, daemon=True).start()

def speak_async(text):
    """Queue speech without blocking video processing, dropping stale audio."""
    if globals().get("is_silent_mode", False):
        return
    if speech_queue.qsize() < 2:
        speech_queue.put(text)

def trigger_siren_async():
    """Triggers an audible security siren pulse in a background thread."""
    def _siren():
        try:
            import winsound
            for freq in (2200, 1800, 2400, 1900):
                winsound.Beep(freq, 120)
        except Exception:
            pass
    threading.Thread(target=_siren, daemon=True).start()

def dispatch_whatsapp_intruder_alert(snap_path, age_str, emotion_str, is_agitated):
    """Dispatches asynchronous security alert via SchoolHub WhatsApp engine and logs alert JSON."""
    def _worker():
        try:
            alert_file = os.path.join(logs_dir, "security_alerts.json")
            alerts = []
            if os.path.exists(alert_file):
                try:
                    with open(alert_file, "r", encoding="utf-8") as f:
                        loaded = json.load(f)
                        if isinstance(loaded, list):
                            alerts = loaded
                        else:
                            raise ValueError("Alerts root is not a list")
                except Exception:
                    # Backup damaged JSON to prevent data loss and allow recovery
                    corrupt_path = os.path.join(logs_dir, f"security_alerts_corrupt_{int(time.time())}.json")
                    try:
                        import shutil
                        shutil.copy2(alert_file, corrupt_path)
                    except Exception:
                        pass
                    alerts = []

            delivery_status = "PENDING"
            # Trigger WhatsApp alert via SchoolHub if recipient configured
            try:
                from school_hub import SchoolHub
                hub = SchoolHub()
                recipient = hub.s.get("whatsapp_staff") or hub.s.get("sms_recipient", "")
                if recipient:
                    threat_tag = "🚨 HIGH THREAT (AGITATED)" if is_agitated else "⚠️ UNAUTHORIZED"
                    msg = (
                        f"*[HawkVzon Security Alert]*\n"
                        f"Status: {threat_tag} Intruder Detected!\n"
                        f"Est. Demographics: {age_str}\n"
                        f"Observed State: {emotion_str}\n"
                        f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                        f"Immediate guard dispatch recommended."
                    )
                    hub.send_whatsapp(recipient, msg, media_path=snap_path)
                    delivery_status = "DISPATCHED"
                else:
                    delivery_status = "UNCONFIGURED"
            except Exception:
                delivery_status = "FAILED"

            event = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "event": "INTRUDER_DETECTED",
                "threat_level": "CRITICAL" if is_agitated else "WARNING",
                "estimated_demographics": age_str,
                "emotion_state": emotion_str,
                "snapshot": os.path.abspath(snap_path) if snap_path else "",
                "status": delivery_status
            }
            alerts.append(event)
            # Atomic replacement to avoid exposing partial JSON
            tmp_alert_file = alert_file + ".tmp"
            with open(tmp_alert_file, "w", encoding="utf-8") as f:
                json.dump(alerts[-100:], f, indent=2)
            os.replace(tmp_alert_file, alert_file)
        except Exception:
            pass
    threading.Thread(target=_worker, daemon=True).start()

# Cooldown trackers to prevent flooding
last_spoken = {}
last_logged = {}
last_unknown_snapshot = 0
SPEECH_COOLDOWN = 15.0     # seconds before repeating greeting for same person
LOG_COOLDOWN = 30.0        # seconds before logging attendance again for same person
UNKNOWN_COOLDOWN = 10.0    # seconds between unknown snapshots / alerts

# Load known face data (Encrypted .face files with fallback to .npy)
def _get_face_key():
    k = os.environ.get("FACE_KEY", "").strip()
    if k:
        return k.encode()
    for kf in (os.path.join(os.path.expanduser("~"), ".face_dashboard", "face.key"),
               os.path.join(BASE_DIR, "data", "face.key")):
        if os.path.exists(kf):
            try:
                with open(kf, "rb") as f:
                    return f.read().strip()
            except OSError:
                pass
    return None

def load_known_faces(faces_dir):
    k = _get_face_key()
    fer = Fernet(k) if k and Fernet is not None else None
    encs, names, ages = [], [], []
    if os.path.exists(faces_dir):
        for fn in sorted(os.listdir(faces_dir)):
            if fn.endswith(".face") and fer:
                try:
                    with open(os.path.join(faces_dir, fn), "rb") as f:
                        enc = np.load(io.BytesIO(fer.decrypt(f.read())), allow_pickle=False)
                    parts = fn[:-5].split("_")
                    encs.append(enc)
                    names.append(" ".join(parts[:-1]) if len(parts) >= 2 else parts[0])
                    ages.append(parts[-1] if len(parts) >= 2 else "-")
                except Exception as e:
                    print(f"[Warning] Failed to decrypt {fn}: {e}")
            elif fn.endswith(".npy"):
                try:
                    enc = np.load(os.path.join(faces_dir, fn), allow_pickle=True)
                    parts = fn[:-4].split("_")
                    encs.append(enc)
                    names.append(" ".join(parts[:-1]) if len(parts) >= 2 else parts[0])
                    ages.append(parts[-1] if len(parts) >= 2 else "-")
                except Exception:
                    pass
    if not encs:
        # Fallback to flat files if faces/ had no usable entries
        flat_enc = os.path.join(BASE_DIR, "data", "known_face_encodings.npy")
        flat_name = os.path.join(BASE_DIR, "data", "known_face_names.npy")
        flat_age = os.path.join(BASE_DIR, "data", "known_face_ages.npy")
        if os.path.exists(flat_enc) and os.path.exists(flat_name):
            try:
                encs = list(np.load(flat_enc, allow_pickle=True))
                names = list(np.load(flat_name, allow_pickle=True))
                ages = list(np.load(flat_age, allow_pickle=True)) if os.path.exists(flat_age) else ["-"] * len(names)
            except Exception:
                pass
    valid_encs, valid_names, valid_ages = [], [], []
    for e, n, a in zip(encs, names, ages):
        try:
            arr = np.asarray(e, dtype=np.float64).ravel()
            if arr.shape == (128,):
                valid_encs.append(arr)
                valid_names.append(n)
                valid_ages.append(a)
        except Exception:
            continue

    if valid_encs:
        return np.array(valid_encs, dtype=np.float64), np.array(valid_names), np.array(valid_ages)
    return np.empty((0, 128), dtype=np.float64), np.array([]), np.array([])

known_face_encodings, known_face_names, known_face_ages = load_known_faces(os.path.join(BASE_DIR, "faces"))

# Load school settings and match threshold
settings_path = os.path.join(BASE_DIR, "data", "school_settings.json")
min_match_thresh = 50.0
if os.path.exists(settings_path):
    try:
        with open(settings_path, "r", encoding="utf-8") as sf:
            s_data = json.load(sf)
            parsed_thresh = float(s_data.get("min_match", 50.0))
            if math.isfinite(parsed_thresh) and 1.0 <= parsed_thresh <= 99.0:
                min_match_thresh = parsed_thresh
    except Exception:
        min_match_thresh = 50.0

# Load emotion model & Real-Time Edge Silhouette Segmenter (Zero-Lag SAM alternative)
model_path = os.path.join(BASE_DIR, "models", "emotion_model.hdf5")
emotion_classifier = EmotionClassifier(model_path)
silhouette_segmenter = SilhouetteSegmenter()

# Load age and gender models for unknown person profiling
age_proto = os.path.join(BASE_DIR, "models", "age_deploy.prototxt")
age_weights = os.path.join(BASE_DIR, "models", "age_net.caffemodel")
gender_proto = os.path.join(BASE_DIR, "models", "deploy_gender.prototxt")
gender_weights = os.path.join(BASE_DIR, "models", "gender_net.caffemodel")

age_net = None
gender_net = None
if os.path.exists(age_proto) and os.path.exists(age_weights):
    try:
        age_net = cv2.dnn.readNetFromCaffe(age_proto, age_weights)
        print(" [AI Engine] Age estimation neural network loaded.")
    except Exception as e:
        print(f"[Warning] Could not load age model: {e}")

if os.path.exists(gender_proto) and os.path.exists(gender_weights):
    try:
        gender_net = cv2.dnn.readNetFromCaffe(gender_proto, gender_weights)
        print(" [AI Engine] Gender estimation neural network loaded.")
    except Exception as e:
        print(f"[Warning] Could not load gender model: {e}")

AGE_BUCKETS = ['(0-2)', '(4-6)', '(8-12)', '(15-20)', '(25-32)', '(38-43)', '(48-53)', '(60-100)']
GENDER_LIST = ['Male', 'Female']

# Create folders
logs_dir = os.path.join(BASE_DIR, "logs")
snapshots_dir = os.path.join(BASE_DIR, "snapshots")
os.makedirs(logs_dir, exist_ok=True)
os.makedirs(snapshots_dir, exist_ok=True)
log_file = os.path.join(logs_dir, "recognized_faces.csv")

# CSV header
if not os.path.exists(log_file):
    with open(log_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Age", "Match %", "Emotion", "Timestamp", "Camera"])

# Initialize camera backend with environment variable support from dashboard
src = os.environ.get("FACE_SOURCE", "0")
if isinstance(src, str) and src.startswith("enc:"):
    try:
        k = _get_face_key()
        if k and Fernet is not None:
            src = Fernet(k).decrypt(src[4:].encode("ascii")).decode("utf-8")
    except Exception as e:
        print(f"[Warning] Failed to decrypt FACE_SOURCE: {e}")
src = int(src) if str(src).isdigit() else src
cam_name = os.environ.get("FACE_CAMERA_NAME", "Camera 0")
cam_room = os.environ.get("FACE_CLASS", "")
cam_mode = os.environ.get("FACE_CAMERA_MODE", "Classroom (Indoor / Standard)")
is_principal_office = ("principal" in cam_name.lower() or 
                       "principal" in cam_room.lower() or 
                       "principal" in cam_mode.lower())
is_silent_mode = ("library" in cam_mode.lower() or "silent" in cam_mode.lower() or "exam" in cam_mode.lower())
is_corridor_mode = ("corridor" in cam_mode.lower() or "transit" in cam_mode.lower())
is_outdoor_mode = ("outdoor" in cam_mode.lower() or "gate" in cam_mode.lower())

window_title = f"Face & Emotion Recognition - {cam_name} [{cam_mode.split(' ')[0]}]"
HEADLESS = os.environ.get("FACE_HEADLESS", "0") == "1" or "--headless" in sys.argv
try:
    zoom_factor = max(1.0, min(4.0, float(os.environ.get("FACE_ZOOM", "1.0"))))
except (ValueError, TypeError):
    zoom_factor = 1.0

class ThreadedStream:
    """High-performance threaded stream reader. Always discards queued frames to eliminate RTSP lag."""
    def __init__(self, source, name="Camera"):
        self.source = source
        self.name = name
        self.cap = None
        self.frame = None
        self.ret = False
        self.seq = 0
        self.lock = threading.Lock()
        self.running = True
        self.last_grab = time.time()
        self._open()
        self.thread = threading.Thread(target=self._worker, daemon=True)
        self.thread.start()

    def _open(self):
        try:
            if isinstance(self.source, int) and os.name == "nt":
                self.cap = cv2.VideoCapture(self.source, cv2.CAP_DSHOW)
                if not self.cap.isOpened():
                    self.cap = cv2.VideoCapture(self.source)
            elif isinstance(self.source, str) and self.source.startswith("rtsp"):
                # Ultra-low latency RTSP configuration
                os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp|buffer_size;1024000|max_delay;500000"
                self.cap = cv2.VideoCapture(self.source, cv2.CAP_FFMPEG)
            else:
                self.cap = cv2.VideoCapture(self.source)

            if self.cap is not None and self.cap.isOpened():
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        except Exception as e:
            print(f"[Stream Open Error] {e}")

    def _worker(self):
        drops = 0
        while self.running:
            if self.cap is None or not self.cap.isOpened():
                time.sleep(1.0)
                if not self.running:
                    break
                self._open()
                if not self.running:
                    if self.cap is not None:
                        try:
                            self.cap.release()
                        except Exception:
                            pass
                    break
                continue
            ret, frame = self.cap.read()
            if ret and frame is not None:
                drops = 0
                with self.lock:
                    self.ret = ret
                    self.frame = frame
                    self.seq += 1
                    self.last_grab = time.time()
            else:
                drops += 1
                if drops > 25:
                    print(f"⚠️ Video stream lost on '{self.name}'. Auto-reconnecting...")
                    try:
                        self.cap.release()
                    except Exception:
                        pass
                    time.sleep(1.5)
                    if not self.running:
                        break
                    self._open()
                    drops = 0
                else:
                    time.sleep(0.01)

    def read(self):
        with self.lock:
            if not self.ret or self.frame is None:
                return False, None, 0
            # Do not return frames older than 4 seconds
            if time.time() - self.last_grab > 4.0:
                return False, None, 0
            return True, self.frame.copy(), self.seq

    def release(self):
        self.running = False
        if hasattr(self, "thread") and self.thread.is_alive():
            self.thread.join(timeout=3.0)
        worker_stopped = not (hasattr(self, "thread") and self.thread.is_alive())
        if worker_stopped and self.cap is not None:
            try:
                self.cap.release()
            except Exception:
                pass

stream = ThreadedStream(src, cam_name)

mode_str = "Headless Background Mode" if HEADLESS else "HUD Window Mode"
print(f"🔍 Face & Emotion Recognition running on '{cam_name}' ({mode_str}). Press 'q' to quit.")

prev_time = time.time()
fps = 0.0

cached_faces = []
last_demographics = {}
frame_count = 0
PROCESS_EVERY_N_FRAMES = 2 if is_corridor_mode else 3  # High-speed interleaving: runs AI every 2nd frame in corridor/transit, 3rd in standard

# Wait up to 5 seconds for first valid frame; exit if stream is dead/unavailable
has_initial_frame = False
for _ in range(50):
    ret, frame, seq = stream.read()
    if ret and frame is not None:
        has_initial_frame = True
        break
    time.sleep(0.1)

if not has_initial_frame:
    print(f"❌ Error: Camera '{cam_name}' failed to supply a video frame within startup deadline. Check connection/URL.")
    stream.release()
    sys.exit(1)

last_processed_seq = -1

while True:
    ret, frame, seq = stream.read()
    if not ret or frame is None:
        if not HEADLESS:
            if cv2.waitKey(20) & 0xFF == ord('q'):
                break
        else:
            time.sleep(0.02)
        continue

    # Apply digital zoom crop if configured
    if zoom_factor > 1.0:
        zh, zw = frame.shape[:2]
        cw, ch = int(zw / zoom_factor), int(zh / zoom_factor)
        cx, cy = zw // 2, zh // 2
        x1 = max(0, min(zw - cw, cx - cw // 2))
        y1 = max(0, min(zh - ch, cy - ch // 2))
        frame = cv2.resize(frame[y1:y1 + ch, x1:x1 + cw], (zw, zh), interpolation=cv2.INTER_LINEAR)

    is_new_frame = (seq != last_processed_seq)
    if not is_new_frame:
        time.sleep(0.005)

    if is_new_frame:
        last_processed_seq = seq
        frame_count += 1
        current_time = time.time()
        fps = 0.9 * fps + 0.1 * (1.0 / max(current_time - prev_time, 1e-5))
        prev_time = current_time

    # Run heavy AI processing only on every Nth new captured frame (reduces CPU load by 67%)
    if is_new_frame and (frame_count % PROCESS_EVERY_N_FRAMES == 0):
        # Long-range outdoor & indoor detection engine
        # Detection scale factor: 0.50 retains 4x higher resolution for distant faces up to 25-30 ft
        # Can be set higher (e.g. 0.65) via FACE_DETECTION_SCALE for outdoor testing
        try:
            raw_scale = float(os.environ.get("FACE_DETECTION_SCALE", "0.50"))
            detection_scale = max(0.1, min(1.0, raw_scale)) if math.isfinite(raw_scale) else 0.50
        except Exception:
            detection_scale = 0.50
        inv_scale = 1.0 / detection_scale

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        if detection_scale < 1.0:
            small_frame = cv2.resize(rgb_frame, (0, 0), fx=detection_scale, fy=detection_scale)
        else:
            small_frame = rgb_frame

        # Run face detector with 1-level pyramid upsampling to catch distant small faces (15-30 ft)
        face_locations_small = face_recognition.face_locations(small_frame, number_of_times_to_upsample=1, model="hog")

        # Map bounding boxes accurately back to full-resolution coordinates
        full_face_locations = []
        for loc in face_locations_small:
            t, r, b, l = loc
            full_face_locations.append((
                int(max(0, t * inv_scale)),
                int(min(rgb_frame.shape[1], r * inv_scale)),
                int(min(rgb_frame.shape[0], b * inv_scale)),
                int(max(0, l * inv_scale))
            ))

        # CRITICAL: Compute 128-D embeddings on the crisp FULL-RESOLUTION frame, NOT the blurry thumbnail!
        # This dramatically raises recognition accuracy for distant faces and turns red stranger boxes into green student matches
        face_encodings = face_recognition.face_encodings(rgb_frame, full_face_locations)

        new_cached_faces = []
        for face_encoding, face_location in zip(face_encodings, full_face_locations):
            if len(known_face_encodings) > 0:
                distances = face_recognition.face_distance(known_face_encodings, face_encoding)
                best_match_index = np.argmin(distances) if len(distances) > 0 else -1
                match_percent = (1 - distances[best_match_index]) * 100 if best_match_index >= 0 else 0
            else:
                distances = np.empty((0,))
                best_match_index = -1
                match_percent = 0

            # Face bounding box coordinates on original frame
            top, right, bottom, left = face_location
            face_roi = frame[top:bottom, left:right]

            # ------------------------------------------------------------------
            # CONDITIONAL EVENT-DRIVEN PIPELINE: Fast-Path vs Deep Security Scan
            # ------------------------------------------------------------------
            if best_match_index >= 0 and match_percent >= min_match_thresh:
                # ==============================================================
                # ⚡ FAST PATH: KNOWN IDENTITY (Registered Student / Authorized)
                # ==============================================================
                # Latency: < 2ms (Heavy Caffe DNNs & Continuous Emotion SKIPPED)
                name = str(known_face_names[best_match_index])
                age = str(known_face_ages[best_match_index]) if best_match_index < len(known_face_ages) else "-"
                color = (0, 255, 0)
                detected_emotion_name = "Normal"
                emotion_str = "Verified / Authorized"

                # Audio greeting with cooldown
                if current_time - last_spoken.get(name, 0) > SPEECH_COOLDOWN:
                    last_spoken[name] = current_time
                    if is_principal_office:
                        speak_async(f"Authorized entry logged for {name}")
                    else:
                        speak_async(f"Hello, {name}")

                label = f"[⚡ VERIFIED] {name} (Age: {age}) | {match_percent:.0f}% Match"

                # Instant Attendance Punch with cooldown per person
                if current_time - last_logged.get(name, 0) > LOG_COOLDOWN:
                    last_logged[name] = current_time
                    with open(log_file, "a", newline="", encoding="utf-8") as f:
                        writer = csv.writer(f)
                        writer.writerow([name, age, f"{match_percent:.1f}%", "Verified", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), cam_name])

            else:
                # ==============================================================
                # 🚨 DEEP SECURITY SCAN: UNKNOWN FACE (Trespasser / Intruder)
                # ==============================================================
                name = "STRANGER / UNKNOWN"
                color = (0, 0, 255)

                # 1. Run Caffe Age & Gender DNNs for Deep Threat Profiling
                det_gender = "Unknown"
                det_age = "Unknown"
                cache_key = f"{left // 80}_{top // 80}"
                cached_demo = last_demographics.get(cache_key)

                if cached_demo and (current_time - cached_demo["time"] < 3.0):
                    det_gender = cached_demo.get("gender", "Unknown")
                    det_age = cached_demo.get("age", "Unknown")
                elif face_roi.size > 0 and (gender_net is not None or age_net is not None):
                    try:
                        blob = cv2.dnn.blobFromImage(
                            face_roi, 1.0, (227, 227),
                            (78.4263377603, 87.7689143744, 114.895847746),
                            swapRB=False
                        )
                        if gender_net is not None:
                            gender_net.setInput(blob)
                            g_preds = gender_net.forward()
                            det_gender = GENDER_LIST[g_preds[0].argmax()]

                        if age_net is not None:
                            age_net.setInput(blob)
                            a_preds = age_net.forward()
                            det_age = AGE_BUCKETS[a_preds[0].argmax()]

                        last_demographics[cache_key] = {
                            "gender": det_gender,
                            "age": det_age,
                            "time": current_time
                        }
                    except Exception:
                        pass

                demo_summary = f"{det_gender}, {det_age}"

                # 2. Run Emotion Model for Threat & Agitation Analysis
                detected_emotion_name = "Neutral"
                emotion_str = "Analyzing"
                if face_roi.size > 0 and emotion_classifier is not None:
                    try:
                        gray = cv2.cvtColor(face_roi, cv2.COLOR_BGR2GRAY)
                        roi_resized = cv2.resize(gray, (48, 48))
                        roi_normalized = roi_resized.astype("float32") / 255.0
                        detected_emotion_name, confidence, _ = emotion_classifier.predict(roi_normalized)
                        emotion_str = f"{detected_emotion_name} ({confidence*100:.0f}%)"
                    except Exception:
                        detected_emotion_name = "Unknown"
                        emotion_str = "Unknown"

                # 3. Assess Threat Level
                is_agitated = detected_emotion_name.lower() in ("angry", "fear", "surprise", "disgust")
                threat_tag = "🚨 AGITATED INTRUDER" if is_agitated else "⚠️ UNAUTHORIZED"

                if is_principal_office:
                    label = f"[RESTRICTED INTRUSION] {demo_summary} | {emotion_str}"
                else:
                    label = f"[{threat_tag}] {demo_summary} | {emotion_str}"

                # 4. Trigger Siren, Vocal Alert, Snapshot, Silhouette Mask & WhatsApp Dispatch (Cooldown-guarded)
                if current_time - last_unknown_snapshot > UNKNOWN_COOLDOWN:
                    last_unknown_snapshot = current_time
                    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
                    prefix = "breach_agitated" if is_agitated else "unknown_intruder"
                    snap_path = os.path.join(snapshots_dir, f"{prefix}_{timestamp_str}.jpg")
                    try:
                        cv2.imwrite(snap_path, frame)
                        cv2.imwrite(os.path.join(snapshots_dir, "latest_unknown.jpg"), frame)

                        # Generate pixel-level silhouette mask (Edge SAM alternative)
                        cnt_pts, mask, cutout = silhouette_segmenter.segment_subject(frame, (left, top, right, bottom))
                        if cutout is not None and cutout.size > 0:
                            cv2.imwrite(os.path.join(snapshots_dir, "latest_mask.jpg"), cutout)
                            cv2.imwrite(os.path.join(snapshots_dir, f"{prefix}_mask_{timestamp_str}.jpg"), cutout)
                        if cnt_pts is not None:
                            silhouette_segmenter.draw_silhouette_overlay(frame, cnt_pts, color=(0, 0, 255), fill_alpha=0.25)
                    except Exception:
                        snap_path = None

                    # Trigger audible siren
                    trigger_siren_async()

                    # Trigger vocal warning
                    if is_agitated or is_principal_office:
                        speak_async("Security Alert! High threat unauthorized intruder detected!")
                    else:
                        speak_async("Warning! Unknown person detected.")

                    # Asynchronously dispatch WhatsApp alert and log JSON
                    dispatch_whatsapp_intruder_alert(snap_path, demo_summary, detected_emotion_name, is_agitated)

                # Log stranger event with cooldown
                if current_time - last_logged.get("Stranger", 0) > LOG_COOLDOWN:
                    last_logged["Stranger"] = current_time
                    with open(log_file, "a", newline="", encoding="utf-8") as f:
                        writer = csv.writer(f)
                        writer.writerow(["Stranger", demo_summary, f"{match_percent:.1f}%", detected_emotion_name, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), cam_name])

            new_cached_faces.append({
                "box": (left, top, right, bottom),
                "color": color,
                "label": label
            })

        cached_faces = new_cached_faces

    # Render bounding boxes and HUD labels on EVERY frame (silky smooth 30 FPS!)
    for face in cached_faces:
        left, top, right, bottom = face["box"]
        color = face["color"]
        label = face["label"]
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        y_pos = max(24, top - 10)
        # 2-pass text outline: black stroke behind colored text for maximum contrast against any video background
        cv2.putText(frame, label, (left, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 4)
        cv2.putText(frame, label, (left, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)

    # Display FPS, Zoom, and active system info (with high-contrast shadow)
    if not HEADLESS:
        hud_info = f"FPS: {fps:.1f}"
        if zoom_factor > 1.0:
            hud_info += f" | Zoom: {zoom_factor:.1f}x"
        cv2.putText(frame, hud_info, (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4)
        cv2.putText(frame, hud_info, (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.imshow(window_title, frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        # In headless mode, keep CPU usage low
        time.sleep(0.01)

stream.release()
cv2.destroyAllWindows()
