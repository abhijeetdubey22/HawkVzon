import os
from PIL import Image, ImageDraw, ImageFont

WIDTH = 2400
HEIGHT = 700

img = Image.new("RGBA", (WIDTH, HEIGHT), (7, 11, 20, 255))
draw = ImageDraw.Draw(img)

# Fonts
font_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 36)
font_subtitle = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 22)
font_sec_head = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26)
font_card_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 23)
font_card_desc = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 19)
font_badge = ImageFont.truetype(r"C:\Windows\Fonts\consolab.ttf", 17)

# Background border
draw.rounded_rectangle([4, 4, WIDTH - 5, HEIGHT - 5], radius=20, outline=(30, 41, 59, 255), width=3)

# Top Banner Header
draw.rounded_rectangle([20, 18, WIDTH - 20, 80], radius=12, fill=(15, 23, 42, 230), outline=(56, 189, 248, 120), width=2)
draw.text((40, 28), "HAWKVZON: FACTORYPULSE AI — END-TO-END SYSTEM ARCHITECTURE", font=font_title, fill=(255, 255, 255, 255))
draw.text((WIDTH - 640, 37), "[ ON-PREMISE EDGE INGRESS · ZERO CLOUD TOKENS · <14.2ms ]", font=font_subtitle, fill=(56, 189, 248, 255))

# Draw 3 Main Column Containers
# Col 1: INPUT SENSING (x: 30 to 680)
# Col 2: HAWKVZON EDGE AI (x: 770 to 1660)
# Col 3: ACTUATION & STAKEHOLDERS (x: 1750 to 2370)

col1_box = [30, 95, 690, HEIGHT - 25]
col2_box = [760, 95, 1660, HEIGHT - 25]
col3_box = [1730, 95, 2370, HEIGHT - 25]

# Column 1 Container
draw.rounded_rectangle(col1_box, radius=16, fill=(11, 19, 38, 240), outline=(30, 58, 95, 220), width=2)
draw.rounded_rectangle([col1_box[0] + 15, col1_box[1] + 15, col1_box[2] - 15, col1_box[1] + 55], radius=8, fill=(15, 30, 60, 255))
draw.text((col1_box[0] + 25, col1_box[1] + 22), "1. INPUT & SHOP FLOOR SENSING", font=font_sec_head, fill=(56, 189, 248, 255))

# Col 1 Cards
cards_c1 = [
    ("📹 Industrial CCTV Cameras", "30 FPS RTSP surveillance streams over on-prem local network. 1080p full factory view.", "RTSP VIDEO INGRESS", (6, 182, 212)),
    ("📡 IoT Piezo Sensor Hub #TB-4", "High-frequency vibration transducers on motor bearings. Real-time RMS telemetry.", "IOT TELEMETRY (RMS)", (245, 158, 11)),
    ("📋 Certified Workforce Registry", "Operator competency database, safety clearances, and Shift-A production roster.", "SQL DATABASE ROSTER", (16, 185, 129))
]

c1_y = col1_box[1] + 70
for title, desc, badge, badge_color in cards_c1:
    draw.rounded_rectangle([col1_box[0] + 15, c1_y, col1_box[2] - 15, c1_y + 145], radius=12, fill=(15, 23, 42, 255), outline=(30, 41, 59, 255), width=2)
    draw.text((col1_box[0] + 30, c1_y + 14), title, font=font_card_title, fill=(241, 245, 249, 255))
    draw.text((col1_box[0] + 30, c1_y + 48), desc, font=font_card_desc, fill=(148, 163, 184, 255))
    # Badge
    draw.rounded_rectangle([col1_box[0] + 30, c1_y + 104, col1_box[0] + 280, c1_y + 132], radius=6, fill=(15, 23, 42, 255), outline=badge_color, width=1)
    draw.text((col1_box[0] + 40, c1_y + 109), badge, font=font_badge, fill=badge_color)
    c1_y += 165

# Connector 1 -> 2
arr_y = HEIGHT // 2
draw.polygon([(705, arr_y - 25), (745, arr_y), (705, arr_y + 25)], fill=(56, 189, 248, 255))
draw.line([(690, arr_y), (725, arr_y)], fill=(56, 189, 248, 255), width=6)
draw.text((695, arr_y - 55), "14.2ms", font=font_badge, fill=(56, 189, 248, 255))

# Column 2 Container (EDGE AI CORE)
draw.rounded_rectangle(col2_box, radius=16, fill=(11, 19, 38, 240), outline=(6, 182, 212, 160), width=2)
draw.rounded_rectangle([col2_box[0] + 15, col2_box[1] + 15, col2_box[2] - 15, col2_box[1] + 55], radius=8, fill=(8, 47, 73, 255))
draw.text((col2_box[0] + 25, col2_box[1] + 22), "2. HAWKVZON EDGE AI ENGINE (ON-PREMISE)", font=font_sec_head, fill=(6, 182, 212, 255))

# Col 2 Cards (2x2 Grid)
grid_w = (col2_box[2] - col2_box[0] - 45) // 2
cards_c2 = [
    # Top-Left
    (col2_box[0] + 15, col2_box[1] + 70, 
     "⚡ Fast-Path Crowd Attendance", 
     "128-D vector matching checks in 45+ workers in seconds at Gate A. Zero turnstile queues.", 
     "SUB-MILLISEC FAST-PATH", (16, 185, 129)),
    # Top-Right
    (col2_box[0] + 25 + grid_w, col2_box[1] + 70, 
     "🛡️ 2m Optical Perimeter & PPE", 
     "Continuous Caffe helmet/vest audit + dynamic hazard boundary around Stamping Press #02.", 
     "SAFETY HAZARD SCANNER", (244, 63, 94)),
    # Bottom-Left
    (col2_box[0] + 15, col2_box[1] + 270, 
     "📈 IoT Predictive Vibration Radar", 
     "Real-time FFT frequency & RMS analysis. 48-hour safe window warning before bearing lock.", 
     "PREDICTIVE RADAR", (245, 158, 11)),
    # Bottom-Right
    (col2_box[0] + 25 + grid_w, col2_box[1] + 270, 
     "🔒 AES-128 Encrypted Biometric Vault", 
     "Hardware-isolated Fernet cryptography. Zero cloud biometric storage (DPDP Act 2023).", 
     "PRIVACY & DPDP COMPLIANT", (168, 85, 247))
]

for gx, gy, title, desc, badge, badge_color in cards_c2:
    draw.rounded_rectangle([gx, gy, gx + grid_w, gy + 175], radius=12, fill=(15, 23, 42, 255), outline=(30, 41, 59, 255), width=2)
    draw.text((gx + 18, gy + 14), title, font=font_card_title, fill=(241, 245, 249, 255))
    draw.text((gx + 18, gy + 48), desc, font=font_card_desc, fill=(148, 163, 184, 255))
    # Badge
    draw.rounded_rectangle([gx + 18, gy + 130, gx + 290, gy + 160], radius=6, fill=(15, 23, 42, 255), outline=badge_color, width=1)
    draw.text((gx + 28, gy + 136), badge, font=font_badge, fill=badge_color)

# Bottom strip in Col 2
draw.rounded_rectangle([col2_box[0] + 15, col2_box[1] + 465, col2_box[2] - 15, col2_box[1] + 535], radius=10, fill=(15, 23, 42, 220), outline=(56, 189, 248, 80), width=1)
draw.text((col2_box[0] + 30, col2_box[1] + 478), "ENGINE LATENCY: 14.2ms | OEE CALCULATOR: 88.4% | ACCURACY: 99.4% FACE · 98.2% PPE", font=font_badge, fill=(56, 189, 248, 255))
draw.text((col2_box[0] + 30, col2_box[1] + 504), "Zero cloud video compute costs · Operates 100% offline during plant internet outages", font=font_card_desc, fill=(148, 163, 184, 255))

# Connector 2 -> 3
draw.polygon([(1675, arr_y - 25), (1715, arr_y), (1675, arr_y + 25)], fill=(16, 185, 129, 255))
draw.line([(1660, arr_y), (1695, arr_y)], fill=(16, 185, 129, 255), width=6)
draw.text((1665, arr_y - 55), "ACTUATION", font=font_badge, fill=(16, 185, 129, 255))

# Column 3 Container (OUTPUT & STAKEHOLDERS)
draw.rounded_rectangle(col3_box, radius=16, fill=(11, 19, 38, 240), outline=(30, 58, 95, 220), width=2)
draw.rounded_rectangle([col3_box[0] + 15, col3_box[1] + 15, col3_box[2] - 15, col3_box[1] + 55], radius=8, fill=(15, 30, 60, 255))
draw.text((col3_box[0] + 25, col3_box[1] + 22), "3. REAL-TIME ACTUATION & CONTROL", font=font_sec_head, fill=(16, 185, 129, 255))

cards_c3 = [
    ("🖥️ Live Camera HUD & 6 Answers", "Answers who's working, machine status, batch #BP-904, output (890/1200), hazards, and maintenance.", "SINGLE-PANE VISIBILITY", (56, 189, 248)),
    ("🚨 Physical Relay Kill Switch & Siren", "Hardware power cut directly to Stamping Press #02 relay + audio buzzer if boundary breached.", "HARDWARE KILL SWITCH", (239, 68, 68)),
    ("📲 Autonomous WhatsApp Dispatch", "Instant Shift-A performance summary (88.4% OEE) and hazard snapshots sent to Plant GM.", "MOBILE EXECUTIVE BRIEFING", (34, 197, 94))
]

c3_y = col3_box[1] + 70
for title, desc, badge, badge_color in cards_c3:
    draw.rounded_rectangle([col3_box[0] + 15, c3_y, col3_box[2] - 15, c3_y + 145], radius=12, fill=(15, 23, 42, 255), outline=(30, 41, 59, 255), width=2)
    draw.text((col3_box[0] + 25, c3_y + 14), title, font=font_card_title, fill=(241, 245, 249, 255))
    draw.text((col3_box[0] + 25, c3_y + 48), desc, font=font_card_desc, fill=(148, 163, 184, 255))
    # Badge
    draw.rounded_rectangle([col3_box[0] + 25, c3_y + 104, col3_box[0] + 295, c3_y + 132], radius=6, fill=(15, 23, 42, 255), outline=badge_color, width=1)
    draw.text((col3_box[0] + 35, c3_y + 109), badge, font=font_badge, fill=badge_color)
    c3_y += 165

# Save high-res PNG image relative to project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.environ.get("FACTORYPULSE_ARCH_OUT", os.path.join(BASE_DIR, "factorypulse_architecture.png"))
img.save(OUT_PATH, "PNG", dpi=(300, 300))
print(f"Generated architecture diagram successfully: {OUT_PATH}")
