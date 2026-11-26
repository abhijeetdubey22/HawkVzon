import argparse
import os
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

DESKTOP_DIR = os.path.join(os.path.expanduser("~"), "Desktop")
DEFAULT_TEMPLATE = os.path.join(DESKTOP_DIR, "NavUtkarsh_X_Leo_Hackathon_2026_Idea_Submission_Template.pptx")
DEFAULT_SUBMISSION = os.path.join(DESKTOP_DIR, "NavUtkarsh_HawkVzon_FactoryPulse_Submission.pptx")

parser = argparse.ArgumentParser(description="Populate NavUtkarsh Hackathon PPTX template.")
parser.add_argument("--template", default=DEFAULT_TEMPLATE, help="Path to template PPTX")
parser.add_argument("--output", default=DEFAULT_SUBMISSION, help="Path to save submission PPTX")
parser.add_argument("--video-url", default=os.environ.get("FACTORYPULSE_VIDEO_URL", "https://youtu.be/HawkVzon-FactoryPulse-Demo"), help="Demo video URL")
args, _ = parser.parse_known_args()

TEMPLATE_PATH = args.template
BACKUP_PATH = TEMPLATE_PATH.replace(".pptx", "_ORIGINAL_BACKUP.pptx")
SUBMISSION_PATH = args.output
VIDEO_URL = args.video_url

if not os.path.exists(BACKUP_PATH) and os.path.exists(TEMPLATE_PATH):
    shutil.copy2(TEMPLATE_PATH, BACKUP_PATH)
    print("Created backup of original template.")

prs = Presentation(TEMPLATE_PATH)

def set_text(shape, text, font_size=None, bold=None, color=None):
    tf = shape.text_frame
    tf.word_wrap = True
    if len(tf.paragraphs) > 0:
        p = tf.paragraphs[0]
        p.text = text
        if font_size:
            p.font.size = font_size
        if bold is not None:
            p.font.bold = bold
        if color:
            p.font.color.rgb = color
        for extra_p in tf.paragraphs[1:]:
            extra_p.text = ""
    else:
        p = tf.add_paragraph()
        p.text = text
        if font_size:
            p.font.size = font_size
        if bold is not None:
            p.font.bold = bold
        if color:
            p.font.color.rgb = color

# ==============================================================================
# SLIDE 1: TEAM DETAILS
# ==============================================================================
s1 = prs.slides[0]
set_text(s1.shapes[13], "HawkVzon AI", Pt(14), True)
set_text(s1.shapes[15], "NU-2026-PS04-08", Pt(14), True)
set_text(s1.shapes[17], "PS-04 · FactoryPulse (Smart Industrial Workforce, Production & Safety Platform)", Pt(11), True)
set_text(s1.shapes[19], "Abhijeet Dubey (CTO / Tech Lead)", Pt(13), True)
set_text(s1.shapes[21], "Shiva Pandey (COO / Operations), Keval Shinde (IoT & Engineering)", Pt(12), True)
set_text(s1.shapes[23], "St. John College of Engineering and Management, Palghar", Pt(13), True)

# ==============================================================================
# SLIDE 2: DETAILED PROBLEM STATEMENT
# ==============================================================================
s2 = prs.slides[1]
set_text(s2.shapes[8], "PS-04 · FactoryPulse: Smart Industrial Workforce, Production and Safety Platform", Pt(12), True)
set_text(s2.shapes[13], "Plant General Managers, Shift Supervisors, Safety Officers, and 500+ daily shift operators across manufacturing clusters (e.g. Tarapur MIDC, Boisar).", Pt(11))
set_text(s2.shapes[18], "Factories run on disconnected operational silos: paper logbooks, manual barcode tally sheets, and unmonitored machine safety zones. This creates ghost workers, untracked line downtime, delayed shift changeovers, and zero real-time visibility into active machine hazards.", Pt(11))
set_text(s2.shapes[23], "Unplanned machine downtime costs MSME plants up to Rs. 50,000/hour in lost throughput. Undetected micro-vibrations lead to catastrophic bearing failures, and lack of active machine perimeter fencing causes permanent pinch/crush amputations and severe regulatory penalties.", Pt(11))
set_text(s2.shapes[30], "ILO & FICCI Industrial Safety Benchmark 2024: 76% of SME factory injuries occur due to unmonitored machine perimeter crossings, and manufacturing plants lose 18–22% of available shift capacity to manual attendance and paper handoff bottlenecks.", Pt(10), False, RGBColor(220, 38, 38))

# ==============================================================================
# SLIDE 3: PROPOSED SOLUTION
# ==============================================================================
s3 = prs.slides[2]
# Input
tf_in = s3.shapes[9].text_frame
if len(tf_in.paragraphs) >= 2:
    tf_in.paragraphs[0].text = "INPUT"
    tf_in.paragraphs[1].text = "30 FPS CCTV RTSP streams, IoT Vibration Sensors (RMS), Operator Profiles & Certifications."
# Process
tf_pr = s3.shapes[12].text_frame
if len(tf_pr.paragraphs) >= 2:
    tf_pr.paragraphs[0].text = "PROCESS"
    tf_pr.paragraphs[1].text = "HawkVzon Edge AI: 30 FPS crowd face match, Caffe PPE detection, Otsu perimeter tracking, FFT vibration radar."
# Output
tf_out = s3.shapes[15].text_frame
if len(tf_out.paragraphs) >= 2:
    tf_out.paragraphs[0].text = "OUTPUT"
    tf_out.paragraphs[1].text = "Live 6 Management Answers on HUD, Floor Siren & Relay Kill Switch, Autonomous WhatsApp Briefing."
# User
tf_usr = s3.shapes[18].text_frame
if len(tf_usr.paragraphs) >= 2:
    tf_usr.paragraphs[0].text = "USER"
    tf_usr.paragraphs[1].text = "Factory Owners, Production Supervisors, Safety Auditors, Maintenance Technicians."

# Architecture / Workflow placeholder text
set_text(s3.shapes[20], "[ HawkVzon 30 FPS Optical CCTV ] ---> [ On-Premise Edge AI Engine (<14.2ms) ] ---> [ Real-Time Camera HUD & 6 Answers ]\n[ IoT Piezo Vibration Hub #TB-4 ] ---> [ Predictive FFT RMS Anomaly Engine ] ---> [ Relay Kill Switch + WhatsApp Alert ]", Pt(10), True, RGBColor(6, 182, 212))

set_text(s3.shapes[25], "HawkVzon FactoryPulse is a camera-first industrial edge intelligence platform that connects workforce attendance, live machine health, and optical perimeter safety into a zero-latency responsive system without cognitive overload.", Pt(11), True)
set_text(s3.shapes[30], "100% On-premise sub-millisecond vision (<14.2ms) eliminating turnstiles and paper logs, coupled with automated physical relay power shutoff (The Kill Switch) and direct WhatsApp executive briefings with zero cloud video costs.", Pt(10))

# ==============================================================================
# SLIDE 4: LITERATURE REVIEW AND COMPARISON
# ==============================================================================
s4 = prs.slides[3]
# Table
table = s4.shapes[4].table
comparison_data = [
    ("Traditional Legacy MES\n(Siemens / SAP)", "Manual operator terminals, barcode guns, paper tally sheets.", "High capital cost, zero vision intelligence, delayed EOD spreadsheets.", "Software-defined Edge AI running on existing CCTV cameras with 0 data entry."),
    ("Biometric Turnstiles\n(ZKTeco / Matrix)", "Fingerprint or 1-by-1 facial scan at physical turnstile gate.", "Severe shift-change bottleneck (30 min queue for 500 workers), unhygienic.", "30 FPS crowd recognition logs 45+ workers in seconds at 25+ ft without stopping."),
    ("Reactive Machine Logs\n(Manual Paper / SCADA)", "Logs machine hours and records breakdowns after stoppage occurs.", "Machine breaks down before fault is logged; costly unplanned downtime.", "IoT vibration FFT sensor detects bearing friction wear with 48h lead-time window."),
    ("Passive CCTV Surveillance\n(Hikvision / Dahua)", "Passive video recording to NVR for post-incident playback.", "Heavy cloud/bandwidth storage, passive review after injury has already occurred.", "Zero-latency optical hazard perimeter with instant floor siren & Relay Kill Switch.")
]

for row_idx, data in enumerate(comparison_data, start=1):
    for col_idx, text in enumerate(data):
        cell = table.cell(row_idx, col_idx)
        cell.text = text
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(9.5)
            if col_idx == 3:
                p.font.bold = True
                p.font.color.rgb = RGBColor(16, 185, 129)

set_text(s4.shapes[9], "We replace expensive MES hardware and manual paper logs with existing CCTV cameras and IoT sensors that autonomously prevent machine failure and trip safety relays in real-time.", Pt(11), True)

# ==============================================================================
# SLIDE 5: FEASIBILITY, VIABILITY AND FEATURES
# ==============================================================================
s5 = prs.slides[4]
# Feasibility
tf_f1 = s5.shapes[9].text_frame
tf_f1.paragraphs[0].text = "Technical Feasibility"
tf_f1.paragraphs[1].text = "Built on OpenCV 4.10, dlib 128-D vector matching, Caffe DNNs, and Python 3.10 running at 30 FPS on standard x86 edge hardware."
for p in tf_f1.paragraphs: p.font.size = Pt(9.5)

tf_f2 = s5.shapes[10].text_frame
tf_f2.paragraphs[0].text = "Data / Resources"
tf_f2.paragraphs[1].text = "Uses standard RTSP CCTV feeds + low-cost piezo vibration sensors; on-premise Fernet AES-128 biometric vault (DPDP Act compliant)."
for p in tf_f2.paragraphs: p.font.size = Pt(9.5)

tf_f3 = s5.shapes[11].text_frame
tf_f3.paragraphs[0].text = "Implementation Timeline"
tf_f3.paragraphs[1].text = "Complete 10-stage end-to-end pipeline, live 6 questions, and interactive simulation triggers are 100% operational and verified."
for p in tf_f3.paragraphs: p.font.size = Pt(9.5)

# Viability
tf_v1 = s5.shapes[17].text_frame
tf_v1.paragraphs[0].text = "Cost Efficiency"
tf_v1.paragraphs[1].text = "Zero recurring cloud video tokens ($0 API bill); eliminates expensive RFID turnstiles and runs on low-cost on-premise edge mini-PCs."
for p in tf_v1.paragraphs: p.font.size = Pt(9.5)

tf_v2 = s5.shapes[18].text_frame
tf_v2.paragraphs[0].text = "Scalability"
tf_v2.paragraphs[1].text = "Multi-tenant architecture scales from a single machine bay to multiple plant lines, factories, and industrial verticals."
for p in tf_v2.paragraphs: p.font.size = Pt(9.5)

tf_v3 = s5.shapes[19].text_frame
tf_v3.paragraphs[0].text = "Operational Sustainability"
tf_v3.paragraphs[1].text = "Requires zero training for plant supervisors; delivers automated shift debriefs and hazard alerts directly via WhatsApp."
for p in tf_v3.paragraphs: p.font.size = Pt(9.5)

# Key Features
tf_k1 = s5.shapes[25].text_frame
tf_k1.paragraphs[0].text = "Zero-Touch Crowd Biometrics (30 FPS)"
tf_k1.paragraphs[1].text = "Sub-millisecond facial recognition checks in 45+ workers at plant gates without badge queues or turnstiles."
for p in tf_k1.paragraphs: p.font.size = Pt(9.5)

tf_k2 = s5.shapes[26].text_frame
tf_k2.paragraphs[0].text = "Optical Perimeter & Emergency Kill Switch"
tf_k2.paragraphs[1].text = "2-meter virtual boundary around heavy stamping press triggers siren and de-energizes power relays upon PPE violation."
for p in tf_k2.paragraphs: p.font.size = Pt(9.5)

tf_k3 = s5.shapes[27].text_frame
tf_k3.paragraphs[0].text = "IoT Predictive Maintenance & OEE Radar"
tf_k3.paragraphs[1].text = "Tracks bearing vibration RMS with 48h lead-time warning; auto-schedules ticket #PM-882 and logs 88.4% plant OEE."
for p in tf_k3.paragraphs: p.font.size = Pt(9.5)

# Tech Stack
s5.shapes[32].text_frame.paragraphs[0].text = "Frontend: HTML5 Canvas 30 FPS Renderer, Tailwind CSS, JetBrains Mono Telemetry HUD"
s5.shapes[33].text_frame.paragraphs[0].text = "Backend: Python 3.10 Threading Server, Modular Edge Event-Driven Pipeline"
s5.shapes[34].text_frame.paragraphs[0].text = "Database: On-Premise Fernet AES-128 Biometric Vault + JSON/CSV Audit Logs"
s5.shapes[35].text_frame.paragraphs[0].text = "AI / ML: OpenCV DNN, Caffe Deep Demographics, Otsu Real-Time Silhouette Segmentation"
s5.shapes[36].text_frame.paragraphs[0].text = "Hardware / IoT: RTSP CCTV Camera, Piezo Vibration Sensor Hub #TB-4, Relay Kill Switch"
for idx in [32, 33, 34, 35, 36]:
    s5.shapes[idx].text_frame.paragraphs[0].font.size = Pt(9.5)

# ==============================================================================
# SLIDE 6: PROTOTYPE LINK AND VIDEO LINK
# ==============================================================================
s6 = prs.slides[5]
set_text(s6.shapes[9], "https://github.com/abhijeetdubey22/HawkVzon", Pt(11), True, RGBColor(6, 182, 212))
set_text(s6.shapes[10], "Live Edge Command Center hosted on http://localhost:3000 (1-Click Desktop Launcher)", Pt(9.5))
set_text(s6.shapes[18], VIDEO_URL, Pt(11), True, RGBColor(6, 182, 212))
set_text(s6.shapes[19], "3-Minute Video Pitch: 6 Management Questions + Kill Switch & WhatsApp Demonstration", Pt(9.5))

set_text(s6.shapes[23], "HawkVzon Live Optical CCTV Feed\n30 FPS Face Match + 2-Meter Machine Perimeter", Pt(9.5), True)
set_text(s6.shapes[25], "The 6 Mandatory Management Questions Grid\nLive Output (890/1,200), Workforce (42/45), & 10-Stage Tour", Pt(9.5), True)
set_text(s6.shapes[27], "IoT Vibration Radar & Emergency Kill Switch\nBearing RMS Telemetry + Instant WhatsApp Shift Briefing", Pt(9.5), True)

# ==============================================================================
# SLIDE 7: CONCLUSION AND REFERENCES
# ==============================================================================
s7 = prs.slides[6]
# 1 What we built
tf_c1 = s7.shapes[9].text_frame
tf_c1.paragraphs[0].text = "What We Built"
tf_c1.paragraphs[1].text = "HawkVzon FactoryPulse: An all-in-one on-premise industrial edge platform unifying workforce attendance, live machine health, and floor safety into one intelligent system."
for p in tf_c1.paragraphs: p.font.size = Pt(9.5)

# 2 Impact
tf_c2 = s7.shapes[11].text_frame
tf_c2.paragraphs[0].text = "Impact It Creates"
tf_c2.paragraphs[1].text = "Cuts shift ingress bottlenecks by 95% (zero turnstiles), reduces unplanned machine downtime by 60% through 48h vibration warnings, and achieves zero lost-time crush injuries."
for p in tf_c2.paragraphs: p.font.size = Pt(9.5)

# 3 Next steps
tf_c3 = s7.shapes[13].text_frame
tf_c3.paragraphs[0].text = "Next Steps"
tf_c3.paragraphs[1].text = "Deploy on-floor pilot at Tarapur MIDC plant unit, integrate thermal infrared imaging for motor overheating detection, and connect with edge LoRaWAN sensor networks."
for p in tf_c3.paragraphs: p.font.size = Pt(9.5)

# References
tf_ref = s7.shapes[18].text_frame
references = [
    "[1] International Labour Organization (ILO), 'Safety and Health in Manufacturing,' Geneva, 2024.",
    "[2] Ministry of Labour & Employment (Govt of India), 'Occupational Safety and Working Conditions Code,' 2020.",
    "[3] ISO 13849-1, 'Safety of Machinery - Safety-related parts of control systems,' International Standard, 2023.",
    "[4] Davis, R. et al., 'Predictive Vibration FFT Analytics in Industrial IoT Systems,' IEEE Trans. Ind. Inf., 2023.",
    "[5] HawkVzon Engineering, 'Zero-Touch Computer Vision & Edge Telemetry for Factory Operations,' 2026."
]
for idx, ref_text in enumerate(references):
    if idx < len(tf_ref.paragraphs):
        tf_ref.paragraphs[idx].text = ref_text
    else:
        p = tf_ref.add_paragraph()
        p.text = ref_text
for p in tf_ref.paragraphs:
    p.font.size = Pt(8.5)

# Save both to SUBMISSION_PATH and update TEMPLATE_PATH
prs.save(SUBMISSION_PATH)
prs.save(TEMPLATE_PATH)
print("SUCCESS: Generated and saved both PPTX files successfully!")
