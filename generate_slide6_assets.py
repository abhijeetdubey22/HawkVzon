import os
import sys
import urllib.parse
import urllib.request
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches

DIR = os.path.dirname(os.path.abspath(__file__))
DESKTOP_DIR = os.path.join(os.path.expanduser("~"), "Desktop")
SEGOEI_B = r"C:\Windows\Fonts\segoeuib.ttf"
SEGOEI = r"C:\Windows\Fonts\segoeui.ttf"
CONSOLA_B = r"C:\Windows\Fonts\consolab.ttf"
CONSOLA = r"C:\Windows\Fonts\consola.ttf"

# ==============================================================================
# 1. FETCH SCAN-READY QR CODES
# ==============================================================================
def fetch_qr(url_data, out_path):
    api_url = f"https://api.qrserver.com/v1/create-qr-code/?size=400x400&margin=10&data={urllib.parse.quote(url_data)}"
    req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            tmp_path = out_path + ".tmp"
            with open(tmp_path, "wb") as f:
                f.write(resp.read())
            os.replace(tmp_path, out_path)
        print(f"Downloaded QR code: {out_path}")
        return True
    except Exception as e:
        if os.path.exists(out_path):
            print(f"QR service unreachable ({e}); preserving existing valid QR asset: {out_path}")
            return True
        raise RuntimeError(f"Failed to fetch QR code for {url_data}: {e}") from e

proto_url = os.environ.get("FACTORYPULSE_PROTO_URL", "https://github.com/abhijeetdubey22/HawkVzon")
video_url = os.environ.get("FACTORYPULSE_VIDEO_URL", "https://youtu.be/HawkVzon-FactoryPulse-Demo")
if "--video-url" in sys.argv:
    v_idx = sys.argv.index("--video-url")
    if v_idx + 1 < len(sys.argv):
        video_url = sys.argv[v_idx + 1]

qr_proto_path = os.path.join(DIR, "qr_prototype.png")
qr_video_path = os.path.join(DIR, "qr_video.png")
fetch_qr(proto_url, qr_proto_path)
fetch_qr(video_url, qr_video_path)

# ==============================================================================
# 2. GENERATE ULTRA-CRISP UI SCREENSHOT 1: CCTV OPTICAL STREAM
# ==============================================================================
W, H = 1200, 480
s1 = Image.new("RGBA", (W, H), (10, 16, 31, 255))
d1 = ImageDraw.Draw(s1)

# Grid
for x in range(0, W, 40):
    d1.line([(x, 0), (x, H)], fill=(22, 34, 56), width=1)
for y in range(0, H, 40):
    d1.line([(0, y), (W, y)], fill=(22, 34, 56), width=1)

# Top Bar inside CCTV
d1.rectangle([0, 0, W, 42], fill=(15, 23, 42, 240))
d1.ellipse([16, 14, 28, 26], fill=(239, 68, 68))
font_cctv_top = ImageFont.truetype(SEGOEI_B, 18)
font_mono_sm = ImageFont.truetype(CONSOLA_B, 15)
font_mono_xs = ImageFont.truetype(CONSOLA, 13)

d1.text((38, 10), "HAWKVZON OPTICAL FEED · CAM 03 (STAMPING LINE & GATE B)", font=font_cctv_top, fill=(255, 255, 255))
d1.text((W - 380, 12), "30.2 FPS | CONF: 98.4% | AES-128 ON-PREM", font=font_mono_sm, fill=(56, 189, 248))

# 2m Restricted Perimeter Zone
zone_x1, zone_y1, zone_x2, zone_y2 = 540, 75, 1150, 420
d1.rectangle([zone_x1, zone_y1, zone_x2, zone_y2], fill=(239, 68, 68, 35), outline=(239, 68, 68), width=3)
d1.text((zone_x1 + 15, zone_y1 + 12), "⚡ RESTRICTED MACHINE PERIMETER (PRESS #02)", font=font_mono_sm, fill=(248, 113, 113))

# Worker 1: Abhijeet D. (Outside, Safe)
w1_x, w1_y, bw, bh = 180, 130, 140, 260
d1.rectangle([w1_x, w1_y, w1_x + bw, w1_y + bh], outline=(16, 185, 129), width=3)
d1.rectangle([w1_x + 35, w1_y + 15, w1_x + 105, w1_y + 80], fill=(6, 182, 212, 100), outline=(56, 189, 248), width=2)
d1.text((w1_x + 10, w1_y - 28), "Abhijeet D. [99.4%]", font=font_mono_sm, fill=(255, 255, 255))
d1.text((w1_x + 10, w1_y - 12), "✓ HELMET · ✓ VEST", font=font_mono_xs, fill=(52, 211, 153))

# Worker 2: Amit Verma (Inside, VIOLATION)
w2_x, w2_y = 740, 140
d1.rectangle([w2_x, w2_y, w2_x + bw, w2_y + bh], outline=(239, 68, 68), width=4)
d1.rectangle([w2_x + 35, w2_y + 15, w2_x + 105, w2_y + 80], fill=(239, 68, 68, 130), outline=(255, 255, 255), width=2)
d1.text((w2_x + 10, w2_y - 30), "Amit Verma [98.1%]", font=font_mono_sm, fill=(255, 255, 255))
d1.text((w2_x + 10, w2_y - 12), "⚠ NO HELMET [ALERT]", font=font_mono_sm, fill=(248, 113, 113))

# Alert Banner at Bottom of CCTV
d1.rectangle([0, H - 45, W, H], fill=(136, 19, 55, 240))
d1.text((25, H - 36), "🚨 CRITICAL BREACH: OPERATOR IN STAMPING PERIMETER WITHOUT HELMET · RELAY KILL SWITCH ARMED", font=font_mono_sm, fill=(254, 205, 211))

shot1_path = os.path.join(DIR, "shot1_cctv_optical.png")
s1.save(shot1_path)
print(f"Generated {shot1_path}")

# ==============================================================================
# 3. GENERATE ULTRA-CRISP UI SCREENSHOT 2: THE 6 QUESTIONS GRID & WORKFLOW
# ==============================================================================
s2 = Image.new("RGBA", (W, H), (15, 23, 42, 255))
d2 = ImageDraw.Draw(s2)

font_card_num = ImageFont.truetype(CONSOLA_B, 14)
font_card_head = ImageFont.truetype(SEGOEI_B, 18)
font_card_sub = ImageFont.truetype(SEGOEI, 13)

cards = [
    ("#1 ACTIVE WORKFORCE", "42 / 45 Logged", "Zero-Touch Gate A", (56, 189, 248)),
    ("#2 MACHINE STATUS", "3 / 4 RUNNING", "Press, CNC, Lathe", (52, 211, 153)),
    ("#3 ACTIVE BATCH", "#BP-904-AUTO", "High-Pressure Flanges", (192, 132, 252)),
    ("#4 OUTPUT VS GOAL", "890 / 1,200", "74.2% (Shift A)", (250, 204, 21)),
    ("#5 SAFETY HAZARD", "1 CRITICAL", "Zone 2 Pinch-Point", (248, 113, 113)),
    ("#6 NEXT MAINTENANCE", "Press #02", "Ticket #PM-882", (251, 146, 60))
]

cw = (W - 70) // 3
ch = 145

for idx, (head, val, sub, col) in enumerate(cards):
    rx = 20 + (idx % 3) * (cw + 15)
    ry = 20 + (idx // 3) * (ch + 15)
    d2.rounded_rectangle([rx, ry, rx + cw, ry + ch], radius=10, fill=(7, 11, 20, 240), outline=(30, 41, 59), width=2)
    d2.text((rx + 15, ry + 12), head, font=font_card_num, fill=col)
    d2.text((rx + 15, ry + 42), val, font=font_card_head, fill=(255, 255, 255))
    d2.text((rx + 15, ry + 95), sub, font=font_card_sub, fill=(148, 163, 184))

# Bottom Pipeline Strip
d2.rounded_rectangle([20, 345, W - 20, 455], radius=10, fill=(7, 11, 20, 255), outline=(56, 189, 248, 120), width=2)
d2.text((35, 360), "10-STAGE WORKFLOW PIPELINE: Setup -> Register -> Plan -> Allocate -> Produce -> Monitor -> Safety -> Detect -> Maintain -> Review", font=font_mono_sm, fill=(56, 189, 248))
d2.text((35, 400), "STATUS: All 6 Management Questions Answered Live synchronously with sub-millisecond edge database", font=font_card_sub, fill=(203, 213, 225))

shot2_path = os.path.join(DIR, "shot2_management_grid.png")
s2.save(shot2_path)
print(f"Generated {shot2_path}")

# ==============================================================================
# 4. GENERATE ULTRA-CRISP UI SCREENSHOT 3: IOT VIBRATION & WHATSAPP
# ==============================================================================
s3 = Image.new("RGBA", (W, H), (11, 19, 38, 255))
d3 = ImageDraw.Draw(s3)

# Left Side: IoT Vibration Telemetry (w: 540)
d3.rounded_rectangle([20, 20, 560, H - 20], radius=12, fill=(15, 23, 42, 255), outline=(245, 158, 11), width=2)
d3.text((40, 35), "PREDICTIVE IOT VIBRATION RADAR", font=font_cctv_top, fill=(251, 191, 36))
d3.text((40, 75), "Press #02 Bearing Vibration RMS: 3.82 mm/s", font=font_card_sub, fill=(203, 213, 225))

# Progress bar
d3.rounded_rectangle([40, 110, 520, 135], radius=6, fill=(30, 41, 59))
d3.rounded_rectangle([40, 110, 360, 135], radius=6, fill=(245, 158, 11))
d3.text((40, 145), "0.0 Normal       4.2 Warning Trigger       6.0 Trip Hazard", font=font_mono_xs, fill=(148, 163, 184))

# Big Red Kill Switch Box
d3.rounded_rectangle([40, 200, 520, 320], radius=10, fill=(136, 19, 55, 230), outline=(239, 68, 68), width=3)
d3.text((70, 225), "🛑 EMERGENCY KILL SWITCH", font=font_card_head, fill=(255, 255, 255))
d3.text((70, 265), "Power Relays De-energized · Machine Frozen Safely", font=font_mono_sm, fill=(254, 205, 211))

d3.text((40, 370), "MAINTENANCE WINDOW: 48h Safe Lead Time · Auto Ticket #PM-882", font=font_mono_sm, fill=(52, 211, 153))

# Right Side: WhatsApp Modal Mockup (w: 560)
d3.rounded_rectangle([600, 20, W - 20, H - 20], radius=12, fill=(7, 11, 20, 255), outline=(34, 197, 94), width=2)
d3.rectangle([600, 20, W - 20, 70], fill=(22, 101, 52))
d3.text((630, 32), "📲 AUTONOMOUS WHATSAPP SHIFT DEBRIEF", font=font_cctv_top, fill=(255, 255, 255))

wa_text = [
    "🏭 TARAPUR PLANT #04 SHIFT-A BRIEFING (16:30 PM)",
    "--------------------------------------------------",
    "• Active Workforce: 42/45 present (HawkVzon 30 FPS).",
    "• Line Output: 890 / 1,200 units (74.2% completion).",
    "• Plant OEE: 88.4% (World Class Tier).",
    "• Safety Audits: 1 near-miss corrected in Zone 2.",
    "• Maintenance: Press #02 bearing scheduled (#PM-882).",
    "Auto-sent to Plant General Manager via HawkVzon Edge."
]
y_wa = 90
for line in wa_text:
    d3.text((630, y_wa), line, font=font_mono_sm, fill=(220, 252, 231) if "•" in line or "🏭" in line else (148, 163, 184))
    y_wa += 38

shot3_path = os.path.join(DIR, "shot3_vibration_killswitch.png")
s3.save(shot3_path)
print(f"Generated {shot3_path}")

# ==============================================================================
# 5. INSERT ALL IMAGES INTO SLIDE 6 OF PRESENTATION
# ==============================================================================
PPT_TARGETS = [
    os.environ.get("FACTORYPULSE_SUBMISSION_PPT", os.path.join(DESKTOP_DIR, "NavUtkarsh_HawkVzon_FactoryPulse_Submission.pptx"))
]

for pth in PPT_TARGETS:
    if not os.path.exists(pth):
        print(f"Skipping missing deck: {pth}")
        continue
    prs = Presentation(pth)
    s6 = prs.slides[5]
    
    # 1. Clear placeholder texts
    s6.shapes[12].text_frame.text = ""  # QR 1
    s6.shapes[21].text_frame.text = ""  # QR 2
    s6.shapes[23].text_frame.text = ""  # Shot 1
    s6.shapes[25].text_frame.text = ""  # Shot 2
    s6.shapes[27].text_frame.text = ""  # Shot 3
    
    # Add QR 1 (Prototype Link)
    s11 = s6.shapes[11]
    s6.shapes.add_picture(qr_proto_path, s11.left + Inches(0.05), s11.top + Inches(0.05), s11.width - Inches(0.1), s11.height - Inches(0.1))
    
    # Add QR 2 (Video Link)
    s20 = s6.shapes[20]
    s6.shapes.add_picture(qr_video_path, s20.left + Inches(0.05), s20.top + Inches(0.05), s20.width - Inches(0.1), s20.height - Inches(0.1))
    
    # Add Screenshot 1 (CCTV Feed)
    s22 = s6.shapes[22]
    s6.shapes.add_picture(shot1_path, s22.left + Inches(0.02), s22.top + Inches(0.02), s22.width - Inches(0.04), s22.height - Inches(0.04))
    
    # Add Screenshot 2 (6 Questions Grid)
    s24 = s6.shapes[24]
    s6.shapes.add_picture(shot2_path, s24.left + Inches(0.02), s24.top + Inches(0.02), s24.width - Inches(0.04), s24.height - Inches(0.04))
    
    # Add Screenshot 3 (Vibration & WhatsApp)
    s26 = s6.shapes[26]
    s6.shapes.add_picture(shot3_path, s26.left + Inches(0.02), s26.top + Inches(0.02), s26.width - Inches(0.04), s26.height - Inches(0.04))
    
    prs.save(pth)
    print(f"Updated Slide 6 in {pth} with 2 QR codes and 3 UI screenshots!")

# Also update template if unlocked and present
try:
    tpl_path = os.environ.get("FACTORYPULSE_TEMPLATE_PPT", os.path.join(DESKTOP_DIR, "NavUtkarsh_X_Leo_Hackathon_2026_Idea_Submission_Template.pptx"))
    if os.path.exists(tpl_path):
        prs_tpl = Presentation(tpl_path)
        s6_tpl = prs_tpl.slides[5]
        s6_tpl.shapes[12].text_frame.text = ""
        s6_tpl.shapes[21].text_frame.text = ""
        s6_tpl.shapes[23].text_frame.text = ""
        s6_tpl.shapes[25].text_frame.text = ""
        s6_tpl.shapes[27].text_frame.text = ""
        s6_tpl.shapes.add_picture(qr_proto_path, s6_tpl.shapes[11].left + Inches(0.05), s6_tpl.shapes[11].top + Inches(0.05), s6_tpl.shapes[11].width - Inches(0.1), s6_tpl.shapes[11].height - Inches(0.1))
        s6_tpl.shapes.add_picture(qr_video_path, s6_tpl.shapes[20].left + Inches(0.05), s6_tpl.shapes[20].top + Inches(0.05), s6_tpl.shapes[20].width - Inches(0.1), s6_tpl.shapes[20].height - Inches(0.1))
        s6_tpl.shapes.add_picture(shot1_path, s6_tpl.shapes[22].left + Inches(0.02), s6_tpl.shapes[22].top + Inches(0.02), s6_tpl.shapes[22].width - Inches(0.04), s6_tpl.shapes[22].height - Inches(0.04))
        s6_tpl.shapes.add_picture(shot2_path, s6_tpl.shapes[24].left + Inches(0.02), s6_tpl.shapes[24].top + Inches(0.02), s6_tpl.shapes[24].width - Inches(0.04), s6_tpl.shapes[24].height - Inches(0.04))
        s6_tpl.shapes.add_picture(shot3_path, s6_tpl.shapes[26].left + Inches(0.02), s6_tpl.shapes[26].top + Inches(0.02), s6_tpl.shapes[26].width - Inches(0.04), s6_tpl.shapes[26].height - Inches(0.04))
        prs_tpl.save(tpl_path)
        print("Updated original template file successfully!")
except Exception as e:
    print("Template file was busy/locked by PowerPoint:", e)
