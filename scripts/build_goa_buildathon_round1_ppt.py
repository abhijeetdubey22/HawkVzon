"""Build the Goa Buildathon Round 1 PowerPoint deck (6 main slides + 2 extra slides = 8 slides total)."""

import os
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

OUTPUT_PATH = os.path.join("exports", "Goa_Buildathon_Round1_HawkVzon.pptx")

BG_DARK = RGBColor(3, 20, 23)        # #031417
CARD_BG = RGBColor(11, 43, 49)       # #0B2B31
CARD_BORDER = RGBColor(20, 184, 166) # #14B8A6
TEXT_LIGHT = RGBColor(240, 253, 250) # #F0FDFA
TEXT_MUTED = RGBColor(153, 246, 228) # #99F6E4
ACCENT_CYAN = RGBColor(34, 211, 238) # #22D3EE
ACCENT_AMBER = RGBColor(251, 191, 36)# #FBBF24
ACCENT_RED = RGBColor(248, 113, 113) # #F87171
ACCENT_GREEN = RGBColor(52, 211, 153)# #34D399
MUTED_SLICE = RGBColor(19, 78, 74)   # #134E4A


def set_slide_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, tag, title, page_num):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = CARD_BORDER
    bar.line.fill.background()

    tb_tag = slide.shapes.add_textbox(Inches(0.6), Inches(0.25), Inches(10.0), Inches(0.3))
    p_tag = tb_tag.text_frame.paragraphs[0]
    p_tag.text = f"HAWKVZON AI  |  GOA BUILDATHON ROUND 1  |  {tag.upper()}"
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ACCENT_CYAN

    tb_title = slide.shapes.add_textbox(Inches(0.6), Inches(0.55), Inches(11.2), Inches(0.6))
    p_title = tb_title.text_frame.paragraphs[0]
    p_title.text = title
    p_title.font.size = Pt(25)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_LIGHT

    tb_pg = slide.shapes.add_textbox(Inches(11.8), Inches(0.3), Inches(1.0), Inches(0.4))
    p_pg = tb_pg.text_frame.paragraphs[0]
    p_pg.alignment = PP_ALIGN.RIGHT
    p_pg.text = f"{page_num:02d} / 08"
    p_pg.font.size = Pt(13)
    p_pg.font.bold = True
    p_pg.font.color.rgb = TEXT_MUTED


def add_card(slide, left, top, width, height, title, bullets, accent=CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = accent
    shape.line.width = Pt(1.5)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.18)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(15.5)
    p0.font.bold = True
    p0.font.color.rgb = accent
    p0.space_after = Pt(8)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"• {b}"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_LIGHT
        p.space_after = Pt(5.5)
    return shape


def add_donut(slide, left, top, size, pct, accent_color):
    chart_data = CategoryChartData()
    chart_data.categories = ["Share", "Rest"]
    chart_data.add_series("Percentage", (pct, max(0.0, 100.0 - pct)))

    chart_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.DOUGHNUT, Inches(left), Inches(top), Inches(size), Inches(size), chart_data
    )
    chart = chart_frame.chart
    chart.has_legend = False
    chart.has_title = False
    plot = chart.plots[0]
    plot.has_data_labels = False

    series = plot.series[0]
    series.points[0].format.fill.solid()
    series.points[0].format.fill.fore_color.rgb = accent_color
    series.points[1].format.fill.solid()
    series.points[1].format.fill.fore_color.rgb = MUTED_SLICE

    lbl = slide.shapes.add_textbox(Inches(left), Inches(top + size * 0.36), Inches(size), Inches(0.5))
    p = lbl.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = f"{pct:.2f}%"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = TEXT_LIGHT


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    slides = [prs.slides.add_slide(blank_layout) for _ in range(8)]
    for s in slides:
        set_slide_bg(s)

    # SLIDE 1: PROBLEM STATEMENT (Main 1/6)
    add_header(slides[0], "Main Slide 1/6", "Problem Statement: Reactive Security & Blind Spots in India", 1)
    add_card(slides[0], 0.6, 1.35, 3.85, 5.5, "1. Student Hostels & Schools", [
        "Manual guard logs miss unauthorized student exits or abductions until hours later.",
        "Ryan International (2017): Non-functional CCTV & blind spots delayed response.",
        "JNU Hostel (2016): No verified gate exit timeline for missing student Najeeb Ahmed.",
        "127,874 children under 18 reported missing in India (NCRB 2022)."
    ], ACCENT_RED)
    add_card(slides[0], 4.75, 1.35, 3.85, 5.5, "2. Factories & Industrial Plants", [
        "No automated closing-time headcount of employees still inside.",
        "Risk of locking workers inside, unauthorized after-hours entry, and fire hazards.",
        "Paper attendance and buddy-punching distort shift & safety compliance.",
        "Slow forensic verification delays insurance & safety audits."
    ], ACCENT_AMBER)
    add_card(slides[0], 8.9, 1.35, 3.85, 5.5, "3. Jewelry Shops & Owner Losses", [
        "Passive CCTV records break-ins after stock is already stolen.",
        "Owners visit police stations monthly for FIR & recovery follow-ups.",
        "Burglary/fire insurance claims stall 9–12+ months waiting for Final Police Reports.",
        "652,731 theft & 107,222 burglary cases in India (NCRB 2022)."
    ], ACCENT_CYAN)

    # SLIDE 2: EXTRA SLIDE 1 — CIRCULAR PERCENTAGE CHARTS (NCRB 2022)
    add_header(slides[1], "Extra Slide 1/2  |  Click Any Circle for Case & Owner Impact", "India Crime & Missing Data (NCRB 2022) — Circular Breakdown", 2)
    circle_specs = [
        ("Kidnapping & Abduction", 3.02, "107,588 of 3,561,379 IPC crimes (9.3% body offences)", ACCENT_RED),
        ("Murder (Sec. 302 IPC)", 0.80, "28,522 of 3,561,379 IPC crimes", ACCENT_AMBER),
        ("Jewelry / Property Burglary", 3.01, "107,222 burglary (18.33% theft = 652,731)", ACCENT_CYAN),
        ("Lost / Missing (Under 18)", 16.29, "127,874 <18 (50.79% aged 16–18); 83.71% 18+", ACCENT_GREEN),
    ]
    for idx, (label, pct, sub, color) in enumerate(circle_specs):
        x = 0.65 + idx * 3.1
        card = add_card(slides[1], x, 1.4, 2.85, 5.3, label, ["", "", "", "", sub, "Click for Case & Loss Details ->"], color)
        add_donut(slides[1], x + 0.32, 2.15, 2.2, pct, color)
        card.click_action.target_slide = slides[7]

    # SLIDE 3: PROPOSED SOLUTION (Main 2/6)
    add_header(slides[2], "Main Slide 2/6", "Proposed Solution: HawkVzon Proactive Face Recognition System", 3)
    add_card(slides[2], 0.6, 1.35, 3.85, 5.5, "Hostel & School Gate AI", [
        "Enrolls each student's official photo into a secure local database.",
        "Logs exact entry/exit timestamps automatically at hostel & school gates.",
        "Sends instant warden & parent alerts on curfew breach or unknown-adult exit.",
        "Eliminates hours of manual CCTV scrubbing."
    ], ACCENT_GREEN)
    add_card(slides[2], 4.75, 1.35, 3.85, 5.5, "Factory Closing Headcount", [
        "Bi-directional face tracking maintains a live 'Currently Inside' roster.",
        "Generates automated closing-time roll call: exact count & names still inside.",
        "Prevents accidental lock-ins and flags unauthorized after-hours presence.",
        "Stops buddy-punching at shift handovers."
    ], ACCENT_CYAN)
    add_card(slides[2], 8.9, 1.35, 3.85, 5.5, "Jewelry Shop 'Closed Mode'", [
        "Arms zero-tolerance intruder detection automatically after closing hours.",
        "Triggers instant siren + mobile alert with intruder face snapshot.",
        "Gives police an immediate face-matched lead instead of an untraced file.",
        "Speeds up FIR & commercial insurance claim verification."
    ], ACCENT_AMBER)

    # SLIDE 4: INNOVATION & UNIQUENESS (Main 3/6)
    add_header(slides[3], "Main Slide 3/6", "Innovation & Uniqueness: Beyond Passive CCTV", 4)
    add_card(slides[3], 0.6, 1.4, 5.9, 2.6, "Proactive Identity-First Alerts", [
        "Converts existing RTSP CCTV streams into real-time identity triggers.",
        "Answers 'Who left, how many remain, or who broke in?' in < 1 second."
    ], ACCENT_CYAN)
    add_card(slides[3], 6.8, 1.4, 5.9, 2.6, "Camera Health & Tamper Heartbeat", [
        "Detects offline, covered, or broken cameras immediately.",
        "Prevents silent dead-camera failures seen in real school tragedies."
    ], ACCENT_RED)
    add_card(slides[3], 0.6, 4.25, 5.9, 2.6, "Anti-Spoofing & Low-Light Ready", [
        "Liveness checks block photo/phone-screen spoofing attempts.",
        "IR/low-light tuning supports dark closed jewelry shops & night gates."
    ], ACCENT_GREEN)
    add_card(slides[3], 6.8, 4.25, 5.9, 2.6, "Edge-First Privacy & Evidence Trail", [
        "Stores encrypted face embeddings locally without cloud dependency.",
        "Exports tamper-evident logs for police & insurance surveyors."
    ], ACCENT_AMBER)

    # SLIDE 5: TARGET USERS & EXPECTED IMPACT (Main 4/6)
    add_header(slides[4], "Main Slide 4/6", "Target Users & Expected Impact", 5)
    add_card(slides[4], 0.6, 1.4, 5.9, 5.4, "Target Users in India", [
        "Residential Schools, Colleges & Student Hostels (wardens, principals, parents).",
        "MSME Factories & Warehouses (plant managers, safety officers, HR).",
        "Jewelry Showrooms & High-Value Retail (owners, security teams).",
        "Works with existing IP/CCTV cameras—no expensive proprietary hardware."
    ], ACCENT_CYAN)
    add_card(slides[4], 6.8, 1.4, 5.9, 5.4, "Expected Measurable Impact", [
        "Missing-student alert time reduced from hours to < 10 seconds.",
        "100% accurate factory closing headcount for fire & lockup safety.",
        "Faster police identification & reduced 9–12 month insurance claim bottlenecks.",
        "Lower security manpower fatigue via automated exception alerts."
    ], ACCENT_GREEN)

    # SLIDE 6: PROPOSED TECHNOLOGY STACK (Main 5/6)
    add_header(slides[5], "Main Slide 5/6", "Proposed Technology Stack", 6)
    add_card(slides[5], 0.6, 1.4, 3.85, 5.4, "AI & Computer Vision", [
        "Python 3.10+, OpenCV for 30 FPS RTSP stream ingestion.",
        "dlib / 128-D Face Embeddings for fast, accurate identity matching.",
        "Caffe / ONNX lightweight models for edge deployment.",
        "Liveness & motion-zone filtering."
    ], ACCENT_CYAN)
    add_card(slides[5], 4.75, 1.4, 3.85, 5.4, "Backend & Local Edge", [
        "FastAPI / Python local hub server for real-time state tracking.",
        "Encrypted NumPy / SQLite embedding & event logs.",
        "Heartbeat watchdog for camera uptime monitoring.",
        "Offline-first operation with local backup."
    ], ACCENT_GREEN)
    add_card(slides[5], 8.9, 1.4, 3.85, 5.4, "Alerts & Reporting UI", [
        "Live HTML/HUD Management Dashboard.",
        "Instant WhatsApp / SMS / Push alerts with snapshots.",
        "One-click Closing Headcount & Police/Insurance PDF reports.",
        "Role-based access for Wardens, Managers & Owners."
    ], ACCENT_AMBER)

    # SLIDE 7: IMPLEMENTATION PLAN (Main 6/6)
    add_header(slides[6], "Main Slide 6/6", "Implementation Plan & Roadmap", 7)
    add_card(slides[6], 0.6, 1.4, 3.85, 5.4, "Phase 1: Pilot & Enrollment (Weeks 1–4)", [
        "Connect to existing RTSP CCTV at 1 hostel gate & 1 jewelry/factory site.",
        "Enroll student, staff, and owner photo databases.",
        "Validate accuracy in day & night lighting."
    ], ACCENT_CYAN)
    add_card(slides[6], 4.75, 1.4, 3.85, 5.4, "Phase 2: Live Alerts & Modes (Weeks 5–8)", [
        "Deploy Hostel Curfew Alerts, Factory Closing Headcount, and Shop Closed Mode.",
        "Enable camera-health watchdog & WhatsApp/SMS notifications.",
        "Field-test false-positive reduction."
    ], ACCENT_GREEN)
    add_card(slides[6], 8.9, 1.4, 3.85, 5.4, "Phase 3: Scale & Audit Export (Weeks 9–12)", [
        "Launch multi-camera dashboard & automated police/insurance evidence PDFs.",
        "Onboard Goa & Maharashtra schools, MSME factories, and jewelers.",
        "SaaS + Edge Box subscription rollout."
    ], ACCENT_AMBER)

    # SLIDE 8: EXTRA SLIDE 2 — CASE STUDIES & OWNER LOSS DEEP-DIVE
    add_header(slides[7], "Extra Slide 2/2  |  Real Cases & Owner Losses", "Why This Matters in India: Case Studies & Insurance Bottlenecks", 8)
    add_card(slides[7], 0.6, 1.4, 5.9, 5.4, "Indian School & Hostel Cases", [
        "Case 1 — Pradyuman Thakur (Ryan International, 2017): Non-functional CCTV & blind spots delayed detection.",
        "Case 2 — Najeeb Ahmed (JNU Hostel, 2016): No automated gate exit timeline; case remained untraced.",
        "NCRB 2022: 81–82% of child kidnapping victims are girls; 50.79% of missing children are aged 16–18."
    ], ACCENT_RED)
    add_card(slides[7], 6.8, 1.4, 5.9, 4.3, "Jewelry Shop & Factory Owner Losses", [
        "Owners suffer stock/fire loss plus monthly police station visits for FIR & recovery.",
        "Burglary/fire insurance claims stall 9–12+ months awaiting Final Police Untraced Reports.",
        "HawkVzon provides instant intruder face snapshots & closing headcounts to speed up police & surveyor sign-off."
    ], ACCENT_AMBER)
    back_btn = add_card(slides[7], 6.8, 5.95, 5.9, 0.85, "<- Back to Circular Percentages (Slide 2)", [], ACCENT_CYAN)
    back_btn.click_action.target_slide = slides[1]

    os.makedirs("exports", exist_ok=True)
    prs.save(OUTPUT_PATH)
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == "__main__":
    build_deck()
