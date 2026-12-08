"""Builds the Word and PowerPoint templates for the CardioVex seminar labs.

Run from the kit folder after the lab scripts (so the charts exist):
    python code/make_templates.py
Writes to templates/. Needs: python-docx, python-pptx
"""
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor
from pptx import Presentation
from pptx.dml.color import RGBColor as PRGB
from pptx.util import Inches
from pptx.util import Pt as PPt

ROOT = Path(__file__).resolve().parents[1]
T = ROOT / "templates"
T.mkdir(exist_ok=True)
OUT = ROOT / "outputs"
GREY = RGBColor(0x5B, 0x66, 0x80)


def word(name: str, title: str, purpose: str, sections: list[tuple[str, str]], limit: str) -> None:
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Arial"
    st.font.size = Pt(11)
    for lvl in ("Heading 1", "Heading 2"):
        doc.styles[lvl].font.name = "Arial"
    doc.add_heading(title, level=1)
    p = doc.add_paragraph()
    r = p.add_run(f"{purpose} Length: {limit}. Replace every [bracketed] prompt with your own text, and give every number a source in [square brackets].")
    r.italic = True
    r.font.color.rgb = GREY
    for heading, prompt in sections:
        doc.add_heading(heading, level=2)
        doc.add_paragraph(f"[{prompt}]")
    doc.save(T / name)
    print("Wrote templates/" + name)


word("lab1_gap_memo_template.docx", "Evidence gap memo",
     "Lab 1, task 4: tell the client what evidence is missing and what to do about it.",
     [("To / Re", "Client HEOR lead (health economics and outcomes research); subject line naming CardioVex and the comparators"),
      ("What the review found", "Included trials, their sizes and comparators"),
      ("Why an indirect comparison is needed", "No head-to-head trial; name the common comparator"),
      ("Threats to validity", "The left ventricular ejection fraction (LVEF) threshold difference and other possible effect modifiers"),
      ("Recommendations", "Numbered steps: subgroup base case, sensitivity analyses, matching-adjusted indirect comparison (MAIC), network meta-analysis (NMA)")],
     "230-270 words")
word("lab3_gvd_section_4_2_template.docx", "Global Value Dossier (GVD) Section 4.2: Economic value",
     "Lab 3, task 4: present the cost-utility results objectively for affiliates.",
     [("Model overview", "Model type, population, perspective, horizon, discount rate, data sources"),
      ("Base-case results", "Costs, quality-adjusted life years (QALYs), incremental cost-effectiveness ratio (ICER), net monetary benefit"),
      ("Uncertainty", "Probabilistic sensitivity analysis results and the main one-way drivers"),
      ("Link between clinical and economic outcomes", "How fewer heart failure hospitalisations (HHF) offset costs"),
      ("Limitations", "Single trial, extrapolation, non-significant cardiovascular-death effect, comparator"),
      ("Local adaptation", "What affiliates must replace")],
     "about 400 words")
word("lab3_amcp_executive_summary_template.docx", "AMCP Format dossier: executive summary",
     "Lab 3, task 5: Academy of Managed Care Pharmacy (AMCP) Format executive summary for United States formulary decision-makers. Before approval, call the product investigational.",
     [("1. Product overview", "Name, class, proposed indication, assumed net price"),
      ("2. Place in therapy", "Current standard of care and where CardioVex would fit; populations not studied"),
      ("3. Clinical evidence summary", "APEX-HF results with hazard ratios, absolute effects, patient-reported outcomes and safety"),
      ("4. Economic value and budget impact", "Per-member-per-month (PMPM) budget impact first, then the cost-utility result")],
     "about 1.5 pages")
word("lab4_jca_rea_template.docx", "Joint Clinical Assessment (JCA): relative effectiveness section",
     "Lab 4, task 2: strictly objective relative effectiveness assessment (REA). No costs, prices or value judgments.",
     [("PICO 1: CardioVex + GDMT vs GDMT alone", "Population, intervention, comparator, outcomes (PICO); guideline-directed medical therapy (GDMT). Trial design, every requested outcome with effect size and 95% confidence interval, and outcomes with no data"),
      ("PICO 2: CardioVex + GDMT vs SGLT2 inhibitor + GDMT", "Sodium-glucose cotransporter 2 (SGLT2) inhibitors. Indirect comparison method, result, assumptions and their likely violations"),
      ("PICO 3: CardioVex + GDMT vs dapagliflozin + GDMT", "What was and was not submitted"),
      ("Certainty and applicability", "Precision, number of events, populations the results cannot be extended to")],
     "about 500 words")
doc = Document()
doc.styles["Normal"].font.name = "Arial"
doc.add_heading("Health technology assessment (HTA) objection handler", level=1)
doc.add_paragraph("Lab 4, task 3: one row per assessor critique. Never argue that a non-significant result is a benefit.").runs[0].italic = True
tbl = doc.add_table(rows=4, cols=5)
tbl.style = "Table Grid"
for j, h in enumerate(["Critique", "Acknowledge", "Evidence", "Context or supporting analysis", "Residual uncertainty"]):
    tbl.cell(0, j).text = h
for i, c in enumerate(["No significant reduction in cardiovascular death alone",
                       "Indirect comparison vs empagliflozin is imprecise; LVEF threshold mismatch",
                       "More symptomatic hypotension in older patients"], start=1):
    tbl.cell(i, 0).text = c
    for j in range(1, 5):
        tbl.cell(i, j).text = "[ ]"
doc.save(T / "lab4_objection_handler_template.docx")
print("Wrote templates/lab4_objection_handler_template.docx")


# ---------------------------------------------------------------- PowerPoint
def textbox(slide, x, y, w, h, text, size=14, bold=False, colour=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for k, line in enumerate(text.split("\n")):
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        para.text = line
        para.font.size = PPt(size)
        para.font.bold = bold
        para.font.name = "Arial"
        if colour:
            para.font.color.rgb = colour
    return tb


def picture_or_box(slide, path: Path, x, y, w, h, label):
    if path.exists():
        slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w))
    else:
        box = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
        box.text_frame.text = f"[{label}: run the lab script first]"


# Poster wireframe (one slide, 3 columns)
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(16), Inches(9)
s = prs.slides.add_slide(prs.slide_layouts[6])
textbox(s, 0.4, 0.2, 15.2, 0.9, "[Five-second headline: the main finding as one sentence with a number]", 28, True, PRGB(0x1F, 0x6F, 0xD6))
textbox(s, 0.4, 1.0, 15.2, 0.4, "[Title] · [Authors and affiliations] · Synthetic training data", 12, colour=PRGB(0x5B, 0x66, 0x80))
textbox(s, 0.4, 1.6, 4.6, 7, "BACKGROUND AND METHODS\n[Objective in one line]\n[Model structure: two-state Markov, annual cycles, lifetime]\n[Key inputs table]\n[Budget impact: 1,000,000 members; uptake 5%, 12%, 20%]", 13)
picture_or_box(s, OUT / "lab3" / "psa_plane_ceac.png", 5.3, 1.6, 5.6, 3.2, "Cost-effectiveness plane and CEAC")
picture_or_box(s, OUT / "lab3" / "bim_pmpm.png", 5.3, 5.0, 5.6, 3.2, "PMPM bars by year")
textbox(s, 11.2, 1.6, 4.4, 7, "KEY TAKEAWAYS\n1. [ ]\n2. [ ]\n3. [ ]\n\nLIMITATIONS\n[ ]\n\nDISCLOSURES\n[Funding, medical writing support, conflicts of interest]\n\n[QR code]", 13)
prs.save(T / "lab5_poster_wireframe.pptx")
print("Wrote templates/lab5_poster_wireframe.pptx")

# RFP pitch (3 slides)
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
s1 = prs.slides.add_slide(prs.slide_layouts[6])
textbox(s1, 0.5, 0.3, 12, 0.8, "Proposed workstreams and objectives", 28, True)
for i, (h, body) in enumerate([("1. Systematic literature review (SLR)", "Protocol, searches, AI-assisted dual screening, extraction, risk of bias, ITC update"),
                               ("2. AMCP Format dossier", "Clinical and economic sections, adaptable budget impact model"),
                               ("3. ISPOR abstract and poster", "Cost-utility and budget impact results for payers")]):
    textbox(s1, 0.5 + i * 4.2, 1.6, 3.9, 3.5, h + "\n\n" + body + "\n\n[What it hands to the next workstream]", 14)
textbox(s1, 0.5, 6.4, 12, 0.6, "AI = artificial intelligence; ITC = indirect treatment comparison; AMCP = Academy of Managed Care Pharmacy; ISPOR = The Professional Society for Health Economics and Outcomes Research", 10, colour=PRGB(0x5B, 0x66, 0x80))
s2 = prs.slides.add_slide(prs.slide_layouts[6])
textbox(s2, 0.5, 0.3, 12, 0.8, "24-week plan with client review gates", 28, True)
picture_or_box(s2, OUT / "lab6" / "gantt_24_weeks.png", 0.6, 1.3, 12, 5.6, "Gantt chart")
s3 = prs.slides.add_slide(prs.slide_layouts[6])
textbox(s3, 0.5, 0.3, 12, 0.8, "Team, budget, assumptions and exclusions", 28, True)
textbox(s3, 0.5, 1.4, 6, 5.5, "TEAM AND HOURS\n[Director, Manager, Senior Research Associate, Research Associate, editor, project manager]\n\nBUDGET\n[Fees by workstream; pass-through; total vs US$280,000 target]", 14)
textbox(s3, 6.8, 1.4, 6, 5.5, "ASSUMPTIONS\n[Records screened; review rounds; United States only]\n\nEXCLUSIONS\n[New model build; congress travel; printing; ex-US adaptation]", 14)
prs.save(T / "lab6_rfp_pitch_template.pptx")
print("Wrote templates/lab6_rfp_pitch_template.pptx")
