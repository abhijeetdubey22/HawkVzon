import os
import win32com.client
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEMPLATE_PATH = os.path.join(BASE_DIR, "scratch", "hackkshetra_template.pptx")
OUT_DIR = os.path.join(BASE_DIR, "exports")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PPTX = os.path.join(OUT_DIR, "HawkVzon_HackKshetra_3.0_READY.pptx")
OUT_PDF = os.path.join(OUT_DIR, "HawkVzon_HackKshetra_3.0_READY.pdf")
ASSETS_DIR = os.path.join(BASE_DIR, "assets", "slides")
ARCH_IMG = os.path.join(ASSETS_DIR, "hawkvzon_main_architecture.png")
QR_PROTO = os.path.join(ASSETS_DIR, "qr_prototype.png")
QR_VIDEO = os.path.join(ASSETS_DIR, "qr_video.png")

prs = Presentation(TEMPLATE_PATH)

NAVY_CARD = RGBColor(15, 23, 56)
GOLD = RGBColor(251, 191, 36)
CYAN = RGBColor(56, 189, 248)
EMERALD = RGBColor(52, 211, 153)
ROSE = RGBColor(248, 113, 113)
PURPLE = RGBColor(192, 132, 252)
WHITE = RGBColor(255, 255, 255)
SLATE_LIGHT = RGBColor(226, 232, 240)

def remove_slide(prs, slide_index):
    rId = prs.slides._sldIdLst[slide_index].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[slide_index]

def add_kv_card(slide, left, top, width, height, title, items, accent_color=GOLD, title_size=24, item_size=20):
    """Adds a clean visual card with bold lead-ins and short scannable points (no paragraphs)."""
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.04
    card.fill.solid()
    card.fill.fore_color.rgb = NAVY_CARD
    card.line.color.rgb = accent_color
    card.line.width = Pt(2)

    tb = slide.shapes.add_textbox(Inches(left + 0.35), Inches(top + 0.3), Inches(width - 0.7), Inches(height - 0.6))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(title_size)
    p0.font.bold = True
    p0.font.color.rgb = accent_color
    p0.space_after = Pt(16)

    for lead, body in items:
        p = tf.add_paragraph()
        p.space_after = Pt(14)
        r1 = p.add_run()
        r1.text = f"▸ {lead} "
        r1.font.size = Pt(item_size)
        r1.font.bold = True
        r1.font.color.rgb = WHITE
        if body:
            r2 = p.add_run()
            r2.text = body
            r2.font.size = Pt(item_size)
            r2.font.color.rgb = SLATE_LIGHT

def add_stat_pill(slide, left, top, width, height, big_val, label, sub, accent_color=CYAN):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.06
    card.fill.solid()
    card.fill.fore_color.rgb = NAVY_CARD
    card.line.color.rgb = accent_color
    card.line.width = Pt(2.5)

    tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.2), Inches(width - 0.4), Inches(height - 0.4))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p0 = tf.paragraphs[0]
    p0.text = big_val
    p0.alignment = PP_ALIGN.CENTER
    p0.font.size = Pt(30)
    p0.font.bold = True
    p0.font.color.rgb = accent_color
    p0.space_after = Pt(4)

    p1 = tf.add_paragraph()
    p1.text = label
    p1.alignment = PP_ALIGN.CENTER
    p1.font.size = Pt(18)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.space_after = Pt(4)

    p2 = tf.add_paragraph()
    p2.text = sub
    p2.alignment = PP_ALIGN.CENTER
    p2.font.size = Pt(15)
    p2.font.color.rgb = SLATE_LIGHT

# ==============================================================================
# DELETE SLIDE 7 (IMPORTANT INSTRUCTIONS) -> Strictly 6 slides
# ==============================================================================
if len(prs.slides) >= 7:
    remove_slide(prs, 6)

# ==============================================================================
# SLIDE 1: TITLE & TEAM DETAILS
# ==============================================================================
s1 = prs.slides[0]
s1.shapes[13].width = Inches(10.8)
s1.shapes[13].height = Inches(3.4)
tf1 = s1.shapes[13].text_frame
tf1.word_wrap = True
team_lines = [
    ("College Name : ", "St. Joseph College of Arts and Commerce"),
    ("Team Name : ", "HawkVzon AI"),
    ("Team Leader : ", "Abhijeet Dubey"),
    ("Team Member Details : ", "Shiva Pandey, Keval Shinde"),
    ("Domain : ", "AI for IoT"),
    ("Idea Title : ", "HawkVzon: Turning Normal CCTV into an AI Security Guard")
]
while len(tf1.paragraphs) < len(team_lines):
    tf1.add_paragraph()
for idx, (k, v) in enumerate(team_lines):
    p = tf1.paragraphs[idx]
    p.text = ""
    r1 = p.add_run()
    r1.text = k
    r1.font.size = Pt(23)
    r1.font.bold = True
    r1.font.color.rgb = GOLD
    r2 = p.add_run()
    r2.text = v
    r2.font.size = Pt(23)
    r2.font.bold = True
    r2.font.color.rgb = WHITE if idx < 4 else CYAN
    p.space_after = Pt(8)

# ==============================================================================
# SLIDE 2: PROBLEM STATEMENT & EXISTING SOLUTIONS (Short Infographic Points!)
# ==============================================================================
s2 = prs.slides[1]
sp2 = s2.shapes[8]._element
sp2.getparent().remove(sp2)

add_kv_card(
    s2, left=1.2, top=3.2, width=8.6, height=7.8,
    title="CORE PROBLEM",
    items=[
        ("4.85L+ Missing/Yr (NCRB):", "4L+ untraced in India; blind CCTV cannot spot missing faces live."),
        ("Passive CCTV:", "Only records theft & accidents after damage is done."),
        ("Biometric Queues:", "30-min gate jams; fingerprint fails on wet/oily hands."),
        ("Proxy Attendance:", "Easy buddy-punching in schools, hostels & factories."),
        ("No Real-Time Action:", "Cameras cannot ring sirens, lock doors or cut machine power.")
    ],
    accent_color=ROSE, title_size=24, item_size=20
)

add_kv_card(
    s2, left=10.2, top=3.2, width=8.6, height=7.8,
    title="EXISTING GAPS VS. HAWKVZON",
    items=[
        ("Normal CCTV:", "Only checks video hours later -> We alert in <1 sec."),
        ("Fingerprint Scanners:", "Slow 1-by-1 queues -> We scan whole crowds at 25+ ft."),
        ("Cloud AI Tools:", "Stop without internet -> Ours runs 100% offline locally."),
        ("Expensive AI Systems:", "Need Rs. 1L+ GPUs -> Ours runs on a normal office PC."),
        ("Separate Apps:", "4 tools for 4 places -> 1 app for Schools, Vaults & Plants.")
    ],
    accent_color=GOLD, title_size=24, item_size=20
)

# ==============================================================================
# SLIDE 3: YOUR SOLUTION (Plain-English 3-Step Pills + Clear Visual Flow Diagram)
# ==============================================================================
s3 = prs.slides[2]
sp3 = s3.shapes[8]._element
sp3.getparent().remove(sp3)

add_stat_pill(s3, 1.2,  2.1, 5.6, 3.3, "STEP 1", "CONNECT EXISTING CCTV", "Plug into any normal CCTV or webcam.\nNo new cameras or GPUs needed.", EMERALD)
add_stat_pill(s3, 7.2,  2.1, 5.6, 3.3, "STEP 2", "AI DETECTS PEOPLE & THREATS", "Auto-marks known staff/students.\nSpots intruders, panic & missing gear.", CYAN)
add_stat_pill(s3, 13.2, 2.1, 5.6, 3.3, "STEP 3", "SIREN + WHATSAPP ALERT", "Rings alarm, locks doors or stops\nmachines & sends photo to owner.", ROSE)

if os.path.exists(ARCH_IMG):
    s3.shapes.add_picture(ARCH_IMG, Inches(1.2), Inches(5.75), Inches(17.6), Inches(6.05))

# ==============================================================================
# SLIDE 4: TECH STACK (Visual 5-Card Grid)
# ==============================================================================
s4 = prs.slides[3]
sp4 = s4.shapes[8]._element
sp4.getparent().remove(sp4)

tech_cards = [
    ("EDGE VISION & AI", CYAN, [
        ("OpenCV 4.10:", "30 FPS Video Engine"),
        ("dlib 128-D:", "Crowd Face Vectors"),
        ("Caffe DNN:", "Age & Gender Scan"),
        ("Otsu AI (~2.7ms):", "Zero-Lag Cutouts"),
        ("face-api.js:", "Mobile Browser AI")
    ]),
    ("IoT & HARDWARE", GOLD, [
        ("RTSP CCTV:", "Reuses Existing Cams"),
        ("24V Relay:", "Kill / Lock Switch"),
        ("Audio Siren:", "Instant Floor Alarm"),
        ("Piezo Hub:", "Vibration RMS Bus"),
        ("WebRTC:", "Phone Back/Front Cam")
    ]),
    ("BACKEND & PRIVACY", EMERALD, [
        ("Python 3.10:", "Multi-Thread Server"),
        ("Fast-Path:", "<0.01ms Known Match"),
        ("AES-128 Vault:", "Encrypted Biometrics"),
        ("DPDP 2023:", "100% On-Prem Storage"),
        ("Atomic JSON:", "Crash-Safe Logs")
    ]),
    ("MULTI-SECTOR UI", PURPLE, [
        ("Tailwind + HUD:", "Clean 30 FPS View"),
        ("Schools Mode:", "Attendance + Curfew"),
        ("Jewelry Mode:", "Zero-Trust Vaults"),
        ("Site Mode:", "Night Theft Guard"),
        ("Factory Mode:", "PPE + OEE Metrics")
    ]),
    ("CLOUD & ALERTS", ROSE, [
        ("WhatsApp API:", "Auto Photo Alerts"),
        ("Web Console:", "Local Admin Dashboard"),
        ("Rs. 0 Cloud:", "Zero Video API Bills"),
        ("Offline LAN:", "Works Without Net"),
        ("Unit Testing:", "Automated Accuracy Checks")
    ])
]

card_w = 5.6
card_h = 4.2
positions = [
    (1.2, 2.3), (7.2, 2.3), (13.2, 2.3),
    (3.9, 7.1), (10.5, 7.1)
]

for (title, col, items), (lx, ty) in zip(tech_cards, positions):
    add_kv_card(s4, left=lx, top=ty, width=card_w, height=card_h, title=title, items=items, accent_color=col, title_size=20, item_size=17)

# ==============================================================================
# SLIDE 5: FEASIBILITY, IMPACT & 24-HR HACKATHON BUILD PLAN (NO PRE-BUILT CLAIMS)
# ==============================================================================
s5 = prs.slides[4]
sp5 = s5.shapes[8]._element
sp5.getparent().remove(sp5)

# Top Row: 3 Big Feasibility Pills (left 11.4" wide)
add_stat_pill(s5, 1.2, 2.2, 3.6, 3.2, "Rs. 0",     "NEW CAMERAS",      "Uses Existing\nCCTV & Webcams", EMERALD)
add_stat_pill(s5, 5.1, 2.2, 3.6, 3.2, "Rs. 0/mo",  "CLOUD BILLS",      "Runs Locally on\nNormal Office PC", CYAN)
add_stat_pill(s5, 9.0, 2.2, 3.6, 3.2, "4 SECTORS", "HIGH SCALABILITY", "Schools, Vaults,\nSites & Factories", GOLD)

# Bottom Left Card: Crisp Impact & Conclusion Points
add_kv_card(
    s5, left=1.2, top=5.7, width=11.4, height=5.9,
    title="EXPECTED IMPACT & CONCLUSION",
    items=[
        ("No Attendance Queues:", "Marks entire groups automatically via existing gate cameras."),
        ("Instant Theft & Safety Stop:", "Rings siren, locks doors or stops unsafe machines & alerts owner."),
        ("False-Alarm Guard:", "Multi-frame confirmation prevents accidental sirens or power cuts."),
        ("100% Private & Offline:", "Video stays inside the building—no internet or cloud bills."),
        ("Conclusion:", "Turns any ordinary CCTV into an affordable, real-time AI Security Guard.")
    ],
    accent_color=GOLD, title_size=23, item_size=18
)

# Right Column: 24-Hour Hackathon Build Plan
add_kv_card(
    s5, left=13.0, top=2.2, width=5.8, height=9.4,
    title="HACKATHON BUILD PLAN",
    items=[
        ("Hr 1-6 (Video + AI):", "Connect camera stream & build local face + intruder detection."),
        ("Hr 7-12 (Safety Modes):", "Add helmet/PPE check & 1-click School, Vault & Plant rules."),
        ("Hr 13-18 (IoT Hardware):", "Wire ESP32/Arduino relay + buzzer & WhatsApp photo alert."),
        ("Hr 19-24 (Live Demo):", "Build 1-screen dashboard & test webcam + IoT kit at venue.")
    ],
    accent_color=CYAN, title_size=22, item_size=18
)

prs.save(OUT_PPTX)
print("Saved Visual Infographic PPTX:", OUT_PPTX)

out_png_dir = os.path.join(BASE_DIR, "scratch", "hk_slides")
os.makedirs(out_png_dir, exist_ok=True)
app = win32com.client.Dispatch("PowerPoint.Application")
pres = app.Presentations.Open(OUT_PPTX, ReadOnly=True, Untitled=False, WithWindow=False)
pres.SaveAs(OUT_PDF, 32)
for i, sl in enumerate(pres.Slides, 1):
    sl.Export(os.path.join(out_png_dir, f"infographic_{i}.png"), "PNG", 1280, 853)
pres.Close()
print("Exported PDF:", OUT_PDF, "Size:", os.path.getsize(OUT_PDF), "bytes")
