import os
from PIL import Image, ImageDraw, ImageFont

WIDTH = 2400
HEIGHT = 760

img = Image.new("RGBA", (WIDTH, HEIGHT), (7, 11, 20, 255))
draw = ImageDraw.Draw(img)

font_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 33)
font_subtitle = ImageFont.truetype(r"C:\Windows\Fonts\consolab.ttf", 20)
font_sec_head = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 23)
font_card_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 23)
font_card_desc = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 19)
font_badge = ImageFont.truetype(r"C:\Windows\Fonts\consolab.ttf", 16)
font_arrow = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 15)


def text_width(d, text, font):
    bbox = d.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0]


def wrap_text(d, text, font, max_width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        if text_width(d, test, font) <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_card(d, x1, y1, x2, y2, title, desc, badge, accent):
    d.rounded_rectangle([x1, y1, x2, y2], radius=12, fill=(15, 23, 42, 255), outline=(35, 50, 75, 255), width=2)
    d.rounded_rectangle([x1 + 14, y1 + 16, x1 + 21, y1 + 44], radius=3, fill=accent)
    d.text((x1 + 32, y1 + 14), title, font=font_card_title, fill=(248, 250, 252, 255))

    max_w = (x2 - x1) - 44
    lines = wrap_text(d, desc, font_card_desc, max_w)
    ty = y1 + 50
    for line in lines[:2]:
        d.text((x1 + 20, ty), line, font=font_card_desc, fill=(175, 190, 210, 255))
        ty += 26

    bw = text_width(d, badge, font_badge) + 24
    by1 = y2 - 42
    by2 = y2 - 14
    d.rounded_rectangle([x1 + 20, by1, x1 + 20 + bw, by2], radius=6, fill=(10, 18, 34, 255), outline=accent, width=1)
    d.text((x1 + 32, by1 + 5), badge, font=font_badge, fill=accent)


# Outer frame
draw.rounded_rectangle([4, 4, WIDTH - 5, HEIGHT - 5], radius=20, outline=(30, 41, 59, 255), width=3)

# Top Banner
draw.rounded_rectangle([20, 18, WIDTH - 20, 82], radius=12, fill=(15, 23, 42, 235), outline=(56, 189, 248, 130), width=2)
draw.text((40, 30), "HOW HAWKVZON WORKS — FROM NORMAL CAMERA TO INSTANT PROTECTION", font=font_title, fill=(255, 255, 255, 255))

top_right = "[ NO NEW CAMERAS  |  WORKS OFFLINE  |  ZERO CLOUD FEES ]"
tr_w = text_width(draw, top_right, font_subtitle)
draw.text((WIDTH - 40 - tr_w, 38), top_right, font=font_subtitle, fill=(56, 189, 248, 255))

# Column coordinates with 96px gaps for clean arrows
col1_box = [24, 100, 686, HEIGHT - 20]
col2_box = [784, 100, 1646, HEIGHT - 20]
col3_box = [1744, 100, WIDTH - 24, HEIGHT - 20]

# ---------------- COL 1: INPUTS ----------------
draw.rounded_rectangle(col1_box, radius=16, fill=(11, 19, 38, 240), outline=(30, 58, 95, 220), width=2)
draw.rounded_rectangle([col1_box[0] + 14, col1_box[1] + 14, col1_box[2] - 14, col1_box[1] + 56], radius=8, fill=(15, 30, 60, 255))
draw.text((col1_box[0] + 26, col1_box[1] + 21), "1. EXISTING HARDWARE INPUT", font=font_sec_head, fill=(56, 189, 248, 255))

cards_c1 = [
    ("Normal CCTV / Webcam", "Uses existing cameras at gates, shops, hostels, and factories.", "EXISTING CAMERAS", (6, 182, 212)),
    ("Doors, Sirens & Machines", "Connects to alarms, smart locks, and machine power switches.", "IOT HARDWARE", (245, 158, 11)),
    ("Private Local Face List", "Saves staff & student faces safely on-site (no cloud upload).", "100% PRIVATE", (16, 185, 129)),
]
c1_y = col1_box[1] + 74
for title, desc, badge, accent in cards_c1:
    draw_card(draw, col1_box[0] + 14, c1_y, col1_box[2] - 14, c1_y + 168, title, desc, badge, accent)
    c1_y += 184

# Arrow 1 -> 2 (gap 686..784, center 735)
arr_y = (col1_box[1] + col1_box[3]) // 2
draw.line([(700, arr_y), (748, arr_y)], fill=(56, 189, 248, 255), width=7)
draw.polygon([(744, arr_y - 18), (774, arr_y), (744, arr_y + 18)], fill=(56, 189, 248, 255))
lbl1 = "VIDEO"
lw1 = text_width(draw, lbl1, font_arrow)
draw.rounded_rectangle([735 - lw1 // 2 - 10, arr_y - 48, 735 + lw1 // 2 + 10, arr_y - 22], radius=6, fill=(15, 30, 60, 255), outline=(56, 189, 248, 200), width=1)
draw.text((735 - lw1 // 2, arr_y - 44), lbl1, font=font_arrow, fill=(56, 189, 248, 255))

# ---------------- COL 2: AI BRAIN ----------------
draw.rounded_rectangle(col2_box, radius=16, fill=(11, 19, 38, 240), outline=(6, 182, 212, 160), width=2)
draw.rounded_rectangle([col2_box[0] + 14, col2_box[1] + 14, col2_box[2] - 14, col2_box[1] + 56], radius=8, fill=(8, 47, 73, 255))
draw.text((col2_box[0] + 26, col2_box[1] + 21), "2. WHAT OUR AI DOES (ON NORMAL PC)", font=font_sec_head, fill=(6, 182, 212, 255))

grid_gap = 16
grid_w = (col2_box[2] - col2_box[0] - 28 - grid_gap) // 2
cards_c2 = [
    (col2_box[0] + 14, col2_box[1] + 74, "Auto Attendance", "Recognizes known staff & students in crowds—no ID cards.", "ZERO QUEUES", (16, 185, 129)),
    (col2_box[0] + 14 + grid_w + grid_gap, col2_box[1] + 74, "Stranger & Threat Check", "Spots unknown intruders and detects panic, anger, or danger.", "INTRUDER ALERT", (244, 63, 94)),
    (col2_box[0] + 14, col2_box[1] + 276, "Safety & Helmet Check", "Checks if factory or site workers wear helmets & safety gear.", "SAFETY CHECK", (245, 158, 11)),
    (col2_box[0] + 14 + grid_w + grid_gap, col2_box[1] + 276, "1-Click Industry Modes", "Switch rules for Schools, Jewelry Vaults, Sites & Factories.", "4 USE CASES", (168, 85, 247)),
]
for gx, gy, title, desc, badge, accent in cards_c2:
    draw_card(draw, gx, gy, gx + grid_w, gy + 184, title, desc, badge, accent)

bar_y1 = col2_box[1] + 482
bar_y2 = col2_box[3] - 16
draw.rounded_rectangle([col2_box[0] + 14, bar_y1, col2_box[2] - 14, bar_y2], radius=10, fill=(15, 23, 42, 230), outline=(56, 189, 248, 100), width=1)
b_top = "RUNS ON A NORMAL COMPUTER  |  NO EXPENSIVE GPU NEEDED  |  WORKS OFFLINE"
b_sub = "No monthly cloud video bills — all camera processing stays safely inside your building"
draw.text((col2_box[0] + 28, bar_y1 + 22), b_top, font=font_badge, fill=(56, 189, 248, 255))
draw.text((col2_box[0] + 28, bar_y1 + 52), b_sub, font=font_card_desc, fill=(175, 190, 210, 255))

# Arrow 2 -> 3 (gap 1646..1744, center 1695)
draw.line([(1660, arr_y), (1708, arr_y)], fill=(16, 185, 129, 255), width=7)
draw.polygon([(1704, arr_y - 18), (1734, arr_y), (1704, arr_y + 18)], fill=(16, 185, 129, 255))
lbl2 = "ACTION"
lw2 = text_width(draw, lbl2, font_arrow)
draw.rounded_rectangle([1695 - lw2 // 2 - 10, arr_y - 48, 1695 + lw2 // 2 + 10, arr_y - 22], radius=6, fill=(10, 35, 30, 255), outline=(16, 185, 129, 200), width=1)
draw.text((1695 - lw2 // 2, arr_y - 44), lbl2, font=font_arrow, fill=(16, 185, 129, 255))

# ---------------- COL 3: REAL-TIME ACTION ----------------
draw.rounded_rectangle(col3_box, radius=16, fill=(11, 19, 38, 240), outline=(30, 58, 95, 220), width=2)
draw.rounded_rectangle([col3_box[0] + 14, col3_box[1] + 14, col3_box[2] - 14, col3_box[1] + 56], radius=8, fill=(15, 30, 60, 255))
draw.text((col3_box[0] + 26, col3_box[1] + 21), "3. INSTANT REAL-WORLD ACTION", font=font_sec_head, fill=(16, 185, 129, 255))

cards_c3 = [
    ("4 Real-World Uses", "Schools & Hostels, Jewelry Vaults, Construction Sites & Factories.", "4 INDUSTRIES", (56, 189, 248)),
    ("Rings Alarm & Locks Gate", "Triggers loud siren, locks doors, or stops unsafe machines.", "INSTANT SAFETY", (239, 68, 68)),
    ("WhatsApp Photo to Owner", "Sends intruder photo, threat level & report to owner's phone.", "WHATSAPP PROOF", (34, 197, 94)),
]
c3_y = col3_box[1] + 74
for title, desc, badge, accent in cards_c3:
    draw_card(draw, col3_box[0] + 14, c3_y, col3_box[2] - 14, c3_y + 168, title, desc, badge, accent)
    c3_y += 184

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hawkvzon_main_architecture.png")
img.save(OUT_PATH, "PNG", dpi=(300, 300))
print("Generated plain-English architecture diagram:", OUT_PATH)
