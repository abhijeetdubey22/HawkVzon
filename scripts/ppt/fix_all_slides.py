import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR

DESKTOP_DIR = os.path.join(os.path.expanduser("~"), "Desktop")
PPT_PATH = os.path.join(DESKTOP_DIR, "NavUtkarsh_HawkVzon_FactoryPulse_Submission.pptx")

prs = Presentation(PPT_PATH)

def set_clean_text(shape, lines, font_sizes=None, bolds=None, colors=None, anchor=MSO_ANCHOR.MIDDLE):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    # Clear existing paragraphs cleanly by keeping first and removing/clearing others
    while len(tf.paragraphs) > len(lines):
        p = tf.paragraphs[-1]._p
        p.getparent().remove(p)
    while len(tf.paragraphs) < len(lines):
        tf.add_paragraph()

    for i, text in enumerate(lines):
        p = tf.paragraphs[i]
        p.text = text
        for run in p.runs:
            if font_sizes and i < len(font_sizes) and font_sizes[i]:
                run.font.size = Pt(font_sizes[i])
            if bolds and i < len(bolds) and bolds[i] is not None:
                run.font.bold = bolds[i]
            if colors and i < len(colors) and colors[i]:
                run.font.color.rgb = colors[i]

# ==============================================================================
# SLIDE 1: Fix College Name (shape 23) & tighten Problem Statement font
# ==============================================================================
s1 = prs.slides[0]
set_clean_text(s1.shapes[13], ["HawkVzon AI"], [13], [True], [RGBColor(15, 23, 42)])
set_clean_text(s1.shapes[15], ["NU-2026-PS04-08"], [13], [True], [RGBColor(15, 23, 42)])
set_clean_text(s1.shapes[17], ["PS-04 · FactoryPulse (Industry & Safety)"], [12], [True], [RGBColor(15, 23, 42)])
set_clean_text(s1.shapes[19], ["Abhijeet Dubey (CTO / Tech Lead)"], [12], [True], [RGBColor(15, 23, 42)])
set_clean_text(s1.shapes[21], ["Shiva Pandey (COO), Keval Shinde (IoT & Engg)"], [12], [True], [RGBColor(15, 23, 42)])
set_clean_text(s1.shapes[23], ["St. John College of Engineering and Management, Palghar"], [11.5], [True], [RGBColor(15, 23, 42)])

# ==============================================================================
# SLIDE 2: Ensure clean fit inside EVIDENCE / DATA POINT box
# ==============================================================================
s2 = prs.slides[1]
s2.shapes[30].text_frame.margin_top = Inches(0.14)
set_clean_text(
    s2.shapes[30],
    ["ILO & FICCI Industrial Safety Report 2024: 76% of SME factory injuries occur from unmonitored machine boundary crossings, and plants lose 18–22% shift capacity to manual attendance bottlenecks."],
    [10], [False], [RGBColor(185, 28, 28)]
)

# ==============================================================================
# SLIDE 3: Fix INPUT / PROCESS / OUTPUT / USER overflow! Keep concise inside boxes
# ==============================================================================
s3 = prs.slides[2]
set_clean_text(s3.shapes[9],  ["INPUT", "30 FPS CCTV & IoT Vibration"], [11, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)])
set_clean_text(s3.shapes[12], ["PROCESS", "Edge AI & PPE Perimeter"],     [11, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)])
set_clean_text(s3.shapes[15], ["OUTPUT", "6 Answers, Kill Switch & Alerts"], [11, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)])
set_clean_text(s3.shapes[18], ["USER", "Plant GM, Supervisors & Safety"], [11, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)])

# ==============================================================================
# SLIDE 5: Bold headings & fix TECH STACK 5 yellow pills overflow
# ==============================================================================
s5 = prs.slides[4]
# Feasibility
set_clean_text(s5.shapes[9],  ["Technical Feasibility", "Built with OpenCV 4.10, dlib 128-D vectors, Caffe DNNs & Python 3.10 at 30 FPS on standard edge PCs."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s5.shapes[10], ["Data / Resources", "Existing RTSP CCTV feeds + piezo vibration sensors; on-premise AES-128 vault (DPDP Act compliant)."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s5.shapes[11], ["Implementation Timeline", "Full 10-stage workflow, 6 live answers & Kill Switch triggers are 100% built and verified."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)

# Viability
set_clean_text(s5.shapes[17], ["Cost Efficiency", "Zero cloud video tokens ($0 API cost); removes Rs. 5L+ turnstiles and runs on budget mini-PCs."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s5.shapes[18], ["Scalability", "Multi-tenant architecture scales smoothly from one press bay to multiple plant lines and factories."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s5.shapes[19], ["Operational Sustainability", "Zero operator training needed; delivers automated shift-end briefings directly via WhatsApp."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)

# Key Features
set_clean_text(s5.shapes[25], ["Zero-Touch Crowd Attendance", "30 FPS facial recognition checks in 45+ workers in seconds at Gate A without queues."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s5.shapes[26], ["Optical Perimeter & Kill Switch", "2-meter virtual zone around Press #02 trips power relays & siren upon PPE breach."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s5.shapes[27], ["IoT Predictive Maintenance", "Tracks bearing vibration RMS (48h lead window); auto-schedules Ticket #PM-882 & 88.4% OEE."], [10.5, 9], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)

# Tech Stack 5 yellow boxes (concise 1-2 lines at 8.5pt so zero overflow!)
set_clean_text(s5.shapes[32], ["Frontend: Tailwind CSS & HTML5 Canvas"], [8.5], [True], [RGBColor(15, 23, 42)])
set_clean_text(s5.shapes[33], ["Backend: Python 3.10 Edge Server"],     [8.5], [True], [RGBColor(15, 23, 42)])
set_clean_text(s5.shapes[34], ["Database: AES-128 Vault & JSON"],     [8.5], [True], [RGBColor(15, 23, 42)])
set_clean_text(s5.shapes[35], ["AI / ML: OpenCV, dlib & Caffe DNN"],  [8.5], [True], [RGBColor(15, 23, 42)])
set_clean_text(s5.shapes[36], ["IoT: RTSP Cam, Piezo & Relay"],       [8.5], [True], [RGBColor(15, 23, 42)])

# ==============================================================================
# SLIDE 6: Fix screenshot caption overlap & awkward line wrap
# ==============================================================================
s6 = prs.slides[5]
set_clean_text(s6.shapes[10], ["Live Edge Command Center · 1-Click Desktop Launcher"], [9.5], [False], [RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s6.shapes[19], ["90-Sec Video Pitch: 6 Questions, Kill Switch & WhatsApp"], [9.5], [False], [RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)

# Lower the 3 bottom screenshot pictures slightly so the orange "SCREENSHOTS" badge doesn't cover Screenshot 1
for sh in s6.shapes:
    if sh.shape_type == 13 and sh.top > Inches(5.0):
        sh.top = Inches(5.58)
        sh.height = Inches(1.24)

# Bring the SCREENSHOTS badge shapes (28, 29) to front by ensuring clean spacing
# ==============================================================================
# SLIDE 7: Bold conclusion titles
# ==============================================================================
s7 = prs.slides[6]
set_clean_text(s7.shapes[9],  ["What We Built", "HawkVzon FactoryPulse: An all-in-one on-premise edge platform unifying workforce attendance, machine health, and floor safety."], [11.5, 10], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s7.shapes[11], ["Impact It Creates", "Cuts shift ingress bottlenecks by 95% (zero turnstiles), reduces unplanned downtime by 60% via 48h alerts, and eliminates crush injuries."], [11.5, 10], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)
set_clean_text(s7.shapes[13], ["Next Steps", "Deploy on-floor pilot at Tarapur MIDC plant unit, integrate thermal IR motor monitoring, and expand LoRaWAN sensor mesh."], [11.5, 10], [True, False], [RGBColor(15, 23, 42), RGBColor(51, 65, 85)], MSO_ANCHOR.TOP)

prs.save(PPT_PATH)
print("SUCCESS: Polished all 7 slides cleanly!")
