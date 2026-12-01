"""Build the Goa Buildathon Round 1 PPTX using the Google Startup Buildathon template and HawkVzon logo."""

import os
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

TEMPLATE_PATH = os.path.join("exports", "HawkVzon_Google_Startup_Buildathon_Deck.pptx")
LOGO_PATH = os.path.join("exports", "hawkvzon_logo_transparent.png")
OUTPUT_PATH = os.path.join("exports", "Goa_Buildathon_Round1_HawkVzon_Template.pptx")

# Clean light-canvas palette matching the Google Startup Buildathon template
TEXT_DARK = RGBColor(15, 23, 42)     # #0F172A
TEXT_MUTED = RGBColor(71, 85, 105)   # #475569
CARD_BG = RGBColor(248, 250, 252)    # #F8FAFC
BLUE = RGBColor(26, 115, 232)        # #1A73E8
RED = RGBColor(217, 48, 37)          # #D93025
AMBER = RGBColor(227, 116, 0)        # #E37400
GREEN = RGBColor(24, 128, 56)        # #188038
MUTED_SLICE = RGBColor(226, 232, 240)# #E2E8F0


def delete_slide(prs, index):
    rId = prs.slides._sldIdLst[index].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[index]


def clear_non_banner_shapes(slide):
    """Keep only the top template banner picture (y=0, h<=0.8 in) and remove old text/shapes."""
    to_remove = []
    for sh in slide.shapes:
        if sh.top == 0 and sh.height <= Inches(0.85):
            continue
        to_remove.append(sh)
    for sh in to_remove:
        sp = sh._element
        sp.getparent().remove(sp)


def add_hawkvzon_logo_badge(slide):
    """Cover/replace the right-side Google logo area in the template header with HawkVzon logo."""
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.15), Inches(0.08), Inches(1.72), Inches(0.58))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(255, 255, 255)
    badge.line.color.rgb = BLUE
    badge.line.width = Pt(1.0)

    if os.path.exists(LOGO_PATH):
        slide.shapes.add_picture(LOGO_PATH, Inches(8.22), Inches(0.13), height=Inches(0.48))

    tb = slide.shapes.add_textbox(Inches(8.72), Inches(0.14), Inches(1.1), Inches(0.45))
    p = tb.text_frame.paragraphs[0]
    p.text = "HawkVzon\nAI Security"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_DARK


def add_slide_title(slide, subtitle, title, page_num):
    tb = slide.shapes.add_textbox(Inches(0.4), Inches(0.85), Inches(8.6), Inches(0.65))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = subtitle.upper()
    p0.font.size = Pt(9)
    p0.font.bold = True
    p0.font.color.rgb = BLUE

    p1 = tf.add_paragraph()
    p1.text = title
    p1.font.size = Pt(19)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_DARK

    pg = slide.shapes.add_textbox(Inches(9.0), Inches(0.85), Inches(0.65), Inches(0.35))
    p_pg = pg.text_frame.paragraphs[0]
    p_pg.alignment = PP_ALIGN.RIGHT
    p_pg.text = f"{page_num}/8"
    p_pg.font.size = Pt(10)
    p_pg.font.bold = True
    p_pg.font.color.rgb = TEXT_MUTED


def add_card(slide, left, top, width, height, title, bullets, accent=BLUE):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = CARD_BG
    shape.line.color.rgb = accent
    shape.line.width = Pt(1.5)

    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.14)
    tf.margin_right = Inches(0.14)
    tf.margin_top = Inches(0.12)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.size = Pt(12.5)
    p0.font.bold = True
    p0.font.color.rgb = accent
    p0.space_after = Pt(5)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = f"• {b}"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_DARK
        p.space_after = Pt(4)
    return shape


def add_donut(slide, left, top, size, pct, accent_color):
    chart_data = CategoryChartData()
    chart_data.categories = ["Share", "Rest"]
    chart_data.add_series("Pct", (pct, max(0.0, 100.0 - pct)))

    chart_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.DOUGHNUT, Inches(left), Inches(top), Inches(size), Inches(size), chart_data
    )
    chart = chart_frame.chart
    chart.has_legend = False
    chart.has_title = False
    series = chart.plots[0].series[0]
    series.points[0].format.fill.solid()
    series.points[0].format.fill.fore_color.rgb = accent_color
    series.points[1].format.fill.solid()
    series.points[1].format.fill.fore_color.rgb = MUTED_SLICE

    lbl = slide.shapes.add_textbox(Inches(left), Inches(top + size * 0.34), Inches(size), Inches(0.4))
    p = lbl.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = f"{pct:.2f}%"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_DARK


def build():
    prs = Presentation(TEMPLATE_PATH)

    # Remove Slide 1 (instruction note) and Slides 11-16, keeping 8 slides (indices 2..9 originally -> 0..7)
    delete_slide(prs, 0)
    # Also remove Slide 1 (former Slide 2 with big 3.07" banner) and keep 8 uniform header-banner slides
    delete_slide(prs, 0)
    while len(prs.slides) > 8:
        delete_slide(prs, len(prs.slides) - 1)

    slides = list(prs.slides)
    for s in slides:
        clear_non_banner_shapes(s)
        add_hawkvzon_logo_badge(s)

    # SLIDE 1: PROBLEM STATEMENT (Main 1/6)
    add_slide_title(slides[0], "Main Slide 1/6  •  Problem Statement", "Reactive Security & Blind Spots in India", 1)
    add_card(slides[0], 0.4, 1.55, 2.95, 3.75, "1. Student Hostels & Schools", [
        "Manual guard logs miss student exits or abductions until hours later.",
        "Ryan International (2017): Non-functional CCTV & blind spots.",
        "JNU Hostel (2016): No verified exit log for Najeeb Ahmed.",
        "127,874 children (<18) missing in India (NCRB 2022)."
    ], RED)
    add_card(slides[0], 3.52, 1.55, 2.95, 3.75, "2. Factories & Plants", [
        "No automated closing-time headcount of workers inside.",
        "Risk of locking staff inside, fire hazards & unauthorized entry.",
        "Paper attendance & buddy-punching distort shift records.",
        "Slow forensic proof delays safety & insurance audits."
    ], AMBER)
    add_card(slides[0], 6.65, 1.55, 2.95, 3.75, "3. Jewelry Shops & Losses", [
        "Passive CCTV records theft after gold/stock is stolen.",
        "Owners visit police stations monthly for FIR & recovery.",
        "Burglary/fire claims stall 9–12+ months for Final Police Reports.",
        "652,731 theft & 107,222 burglary cases (NCRB 2022)."
    ], BLUE)

    # SLIDE 2: EXTRA SLIDE 1 — CIRCULAR PERCENTAGE CHARTS
    add_slide_title(slides[1], "Extra Slide 1/2  •  Click Any Circle for Case & Owner Details", "India Crime & Missing Data (NCRB 2022) — Circular Breakdown", 2)
    circles = [
        ("Kidnapping & Abduction", 3.02, "107,588 of 3,561,379 IPC crimes (9.3% body offences)", RED),
        ("Murder (Sec. 302 IPC)", 0.80, "28,522 of 3,561,379 IPC crimes", AMBER),
        ("Jewelry / Burglary", 3.01, "107,222 burglary (18.33% theft = 652,731)", BLUE),
        ("Lost / Missing (<18)", 16.29, "127,874 <18 (50.79% 16–18); 83.71% 18+", GREEN),
    ]
    for idx, (label, pct, sub, color) in enumerate(circles):
        x = 0.4 + idx * 2.35
        card = add_card(slides[1], x, 1.55, 2.18, 3.75, label, ["", "", "", "", sub, "Click for details ->"], color)
        add_donut(slides[1], x + 0.24, 2.1, 1.7, pct, color)
        card.click_action.target_slide = slides[7]

    # SLIDE 3: PROPOSED SOLUTION (Main 2/6)
    add_slide_title(slides[2], "Main Slide 2/6  •  Proposed Solution", "HawkVzon Proactive Face Recognition System", 3)
    add_card(slides[2], 0.4, 1.55, 2.95, 3.75, "Hostel & School Gate AI", [
        "Enrolls each student's photo into a secure local database.",
        "Logs exact entry/exit timestamps automatically at gates.",
        "Alerts warden & parents on curfew breach or stranger exit.",
        "Replaces hours of manual CCTV scrubbing."
    ], GREEN)
    add_card(slides[2], 3.52, 1.55, 2.95, 3.75, "Factory Closing Headcount", [
        "Bi-directional face tracking keeps a live 'Inside' roster.",
        "Generates closing-time count & names of workers still inside.",
        "Prevents accidental lock-ins & unauthorized night entry.",
        "Eliminates buddy-punching at shift handovers."
    ], BLUE)
    add_card(slides[2], 6.65, 1.55, 2.95, 3.75, "Jewelry Shop 'Closed Mode'", [
        "Arms zero-tolerance intruder detection after closing hours.",
        "Triggers instant siren + mobile alert with intruder snapshot.",
        "Gives police an immediate face lead instead of untraced files.",
        "Accelerates FIR & commercial insurance claim proof."
    ], AMBER)

    # SLIDE 4: INNOVATION & UNIQUENESS (Main 3/6)
    add_slide_title(slides[3], "Main Slide 3/6  •  Innovation & Uniqueness", "Beyond Passive CCTV: Real-Time Identity Intelligence", 4)
    add_card(slides[3], 0.4, 1.55, 4.45, 1.8, "Proactive Identity Triggers", [
        "Turns existing RTSP CCTV into real-time identity alerts.",
        "Answers who left, how many remain, or who broke in (< 1 sec)."
    ], BLUE)
    add_card(slides[3], 5.15, 1.55, 4.45, 1.8, "Camera Health Heartbeat", [
        "Detects offline, covered, or tampered cameras immediately.",
        "Prevents silent dead-camera failures seen in real tragedies."
    ], RED)
    add_card(slides[3], 0.4, 3.5, 4.45, 1.8, "Anti-Spoofing & Low-Light", [
        "Liveness checks block photo/phone-screen spoofing.",
        "IR/low-light tuning works in dark closed jewelry shops."
    ], GREEN)
    add_card(slides[3], 5.15, 3.5, 4.45, 1.8, "Edge Privacy & Audit Trail", [
        "Encrypted local face embeddings—works even offline.",
        "Exports tamper-evident logs for police & insurance surveyors."
    ], AMBER)

    # SLIDE 5: TARGET USERS & EXPECTED IMPACT (Main 4/6)
    add_slide_title(slides[4], "Main Slide 4/6  •  Target Users & Expected Impact", "Who Benefits & Measurable Outcomes", 5)
    add_card(slides[4], 0.4, 1.55, 4.45, 3.75, "Target Users in India", [
        "Residential Schools, Colleges & Hostels (wardens, parents).",
        "MSME Factories & Warehouses (plant & safety managers).",
        "Jewelry Showrooms & High-Value Retail (owners, security).",
        "Works with existing IP/CCTV cameras—no costly rip-and-replace."
    ], BLUE)
    add_card(slides[4], 5.15, 1.55, 4.45, 3.75, "Expected Measurable Impact", [
        "Missing-student alert time cut from hours to < 10 seconds.",
        "100% accurate factory closing headcount for fire & lockup safety.",
        "Faster police leads & reduced 9–12 month insurance delays.",
        "Lower guard fatigue via automated exception alerts."
    ], GREEN)

    # SLIDE 6: PROPOSED TECHNOLOGY STACK (Main 5/6)
    add_slide_title(slides[5], "Main Slide 5/6  •  Proposed Technology Stack", "Edge-First AI Architecture", 6)
    add_card(slides[5], 0.4, 1.55, 2.95, 3.75, "AI & Computer Vision", [
        "Python 3.10+ & OpenCV (30 FPS RTSP).",
        "dlib / 128-D face embeddings.",
        "Caffe / ONNX edge models.",
        "Liveness & motion-zone filtering."
    ], BLUE)
    add_card(slides[5], 3.52, 1.55, 2.95, 3.75, "Backend & Local Edge", [
        "FastAPI / Python local hub server.",
        "Encrypted NumPy / SQLite logs.",
        "Camera uptime heartbeat watchdog.",
        "Offline-first local storage."
    ], GREEN)
    add_card(slides[5], 6.65, 1.55, 2.95, 3.75, "Alerts & Reporting UI", [
        "Live HTML / HUD dashboard.",
        "WhatsApp / SMS / Push alerts.",
        "One-click Closing & Audit PDFs.",
        "Role-based access control."
    ], AMBER)

    # SLIDE 7: IMPLEMENTATION PLAN (Main 6/6)
    add_slide_title(slides[6], "Main Slide 6/6  •  Implementation Plan", "12-Week Rollout Roadmap", 7)
    add_card(slides[6], 0.4, 1.55, 2.95, 3.75, "Phase 1: Pilot (Weeks 1–4)", [
        "Connect RTSP CCTV at 1 hostel gate & 1 factory/shop.",
        "Enroll student, staff & owner photos.",
        "Validate day & night accuracy."
    ], BLUE)
    add_card(slides[6], 3.52, 1.55, 2.95, 3.75, "Phase 2: Live Alerts (Weeks 5–8)", [
        "Enable Curfew, Closing Headcount & Closed Mode.",
        "Activate camera watchdog & WhatsApp alerts.",
        "Tune false-positive thresholds."
    ], GREEN)
    add_card(slides[6], 6.65, 1.55, 2.95, 3.75, "Phase 3: Scale (Weeks 9–12)", [
        "Launch multi-site dashboard & police/insurance PDFs.",
        "Onboard Goa & Maharashtra schools, factories & jewelers.",
        "SaaS + Edge Box subscription."
    ], AMBER)

    # SLIDE 8: EXTRA SLIDE 2 — CASE STUDIES & OWNER LOSS DEEP-DIVE
    add_slide_title(slides[7], "Extra Slide 2/2  •  Real Cases & Owner Losses", "Why This Matters in India: Case Studies & Insurance Bottlenecks", 8)
    add_card(slides[7], 0.4, 1.55, 4.45, 3.75, "Indian School & Hostel Cases", [
        "Pradyuman Thakur (Ryan International, 2017): Non-functional CCTV & blind spots delayed detection.",
        "Najeeb Ahmed (JNU Hostel, 2016): No automated gate exit log; case remained untraced.",
        "NCRB 2022: 81–82% of child kidnapping victims are girls; 50.79% of missing children are aged 16–18."
    ], RED)
    add_card(slides[7], 5.15, 1.55, 4.45, 2.85, "Jewelry Shop & Factory Owner Losses", [
        "Owners face stock/fire loss plus monthly police station visits for FIR & recovery.",
        "Burglary/fire claims stall 9–12+ months awaiting Final Police Untraced Reports.",
        "HawkVzon provides instant intruder snapshots & closing headcounts to speed up police & claims."
    ], AMBER)
    back_btn = add_card(slides[7], 5.15, 4.55, 4.45, 0.75, "<- Back to Circular Percentages (Slide 2)", [], BLUE)
    back_btn.click_action.target_slide = slides[1]

    prs.save(OUTPUT_PATH)
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == "__main__":
    build()
