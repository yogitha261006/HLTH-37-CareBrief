import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # Set slide dimensions to 16:9 widescreen (13.333 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    blank_layout = prs.slide_layouts[6]
    
    # Colors
    NAVY = RGBColor(15, 23, 42)        # #0F172A
    BLUE = RGBColor(2, 132, 199)       # #0284C7
    TEAL = RGBColor(13, 148, 136)      # #0D9488
    PURPLE = RGBColor(126, 34, 206)    # #7E22CE
    ROSE = RGBColor(225, 29, 72)       # #E11D48
    GREEN = RGBColor(22, 163, 74)      # #16A34A
    GOLD = RGBColor(217, 119, 6)       # #D97706
    GRAY_BG = RGBColor(248, 250, 252)  # #F8FAFC
    CARD_BG = RGBColor(255, 255, 255)  # #FFFFFF
    TEXT_DARK = RGBColor(30, 41, 59)   # #1E293B
    TEXT_MUTED = RGBColor(100, 116, 139)# #64748B
    BORDER_COLOR = RGBColor(203, 213, 225) # Crisp slate border

    def set_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = GRAY_BG
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="Review 2 — Panel Evaluation"):
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.9))
        banner.fill.solid()
        banner.fill.fore_color.rgb = CARD_BG
        banner.line.color.rgb = BORDER_COLOR
        banner.line.width = Pt(1.5)
        
        tf = banner.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3)
        tf.margin_top = Inches(0.1)
        
        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = TEAL
        
        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(21) # Increased header size
        p1.font.bold = True
        p1.font.color.rgb = NAVY

    def add_footer(slide, slide_num):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
        tf = footer_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"Department of Artificial Intelligence & Data Science  |  KL University  •  HLTH-37  |  Slide {slide_num} of 10"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED

    # -------------------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    set_bg(slide1)
    
    tbox = slide1.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(11.733), Inches(2.5))
    tf1 = tbox.text_frame
    tf1.word_wrap = True
    
    p = tf1.paragraphs[0]
    p.text = "Generating Hospital-Course Summaries and\nPatient-Facing Discharge Instructions"
    p.font.size = Pt(32) # Increased from 28pt
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER
    
    p_sub = tf1.add_paragraph()
    p_sub.text = "CP2 Review 2 — Panel Evaluation (50 Marks)"
    p_sub.font.size = Pt(22) # Increased from 20pt
    p_sub.font.bold = True
    p_sub.font.color.rgb = ROSE
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.space_before = Pt(14)

    p_proj = tf1.add_paragraph()
    p_proj.text = "HLTH-37  |  CareBrief — AI-Assisted Clinical Discharge Intelligence"
    p_proj.font.size = Pt(16) # Increased from 14pt
    p_proj.font.bold = True
    p_proj.font.color.rgb = TEAL
    p_proj.alignment = PP_ALIGN.CENTER
    p_proj.space_before = Pt(8)

    # Team & Guide Card
    card1 = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.8), Inches(3.7), Inches(9.733), Inches(2.9))
    card1.fill.solid()
    card1.fill.fore_color.rgb = CARD_BG
    card1.line.color.rgb = BORDER_COLOR
    card1.line.width = Pt(1.5)
    
    tf_c = card1.text_frame
    tf_c.word_wrap = True
    tf_c.margin_top = Inches(0.2)
    
    p = tf_c.paragraphs[0]
    p.text = "TEAM MEMBERS (IDs)"
    p.font.size = Pt(14) # Increased from 12pt
    p.font.bold = True
    p.font.color.rgb = PURPLE
    p.alignment = PP_ALIGN.CENTER
    
    p_ids = tf_c.add_paragraph()
    p_ids.text = "2300080209   •   2300080272   •   2300080303   •   2300080421"
    p_ids.font.size = Pt(18) # Increased from 15pt
    p_ids.font.bold = True
    p_ids.font.color.rgb = NAVY
    p_ids.alignment = PP_ALIGN.CENTER
    p_ids.space_before = Pt(6)
    
    p_guide_head = tf_c.add_paragraph()
    p_guide_head.text = "Under Guidance of"
    p_guide_head.font.size = Pt(13)
    p_guide_head.font.color.rgb = TEXT_MUTED
    p_guide_head.alignment = PP_ALIGN.CENTER
    p_guide_head.space_before = Pt(12)

    p_guide = tf_c.add_paragraph()
    p_guide.text = "Dr. Ravuri Daniel, Professor\nDepartment of Artificial Intelligence & Data Science\nKoneru Lakshmaiah Educational Foundation (Deemed to be University)"
    p_guide.font.size = Pt(14) # Increased from 12pt
    p_guide.font.bold = True
    p_guide.font.color.rgb = NAVY
    p_guide.alignment = PP_ALIGN.CENTER

    add_footer(slide1, 1)

    # -------------------------------------------------------------------------
    # SLIDE 2: Executive Summary & Project Goal
    # -------------------------------------------------------------------------
    slide2 = prs.slides.add_slide(blank_layout)
    set_bg(slide2)
    add_header(slide2, "Executive Summary & Problem Statement Alignment")
    
    # Left Card: Problem Statement
    c_left = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.6), Inches(5.4))
    c_left.fill.solid()
    c_left.fill.fore_color.rgb = CARD_BG
    c_left.line.color.rgb = BORDER_COLOR
    c_left.line.width = Pt(1.5)
    
    tf = c_left.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.25)
    
    p = tf.paragraphs[0]
    p.text = "CLINICAL PROBLEM STATEMENT"
    p.font.size = Pt(15) # Increased from 13pt
    p.font.bold = True
    p.font.color.rgb = ROSE
    
    probs = [
        "• Hospital records are fragmented across unstructured clinical notes.",
        "• Manual discharge documentation is time-consuming for clinicians.",
        "• Critical events (procedures/meds) risk omission during summary drafting.",
        "• Generative AI models may hallucinate ungrounded medical facts.",
        "• Complex medical language is incomprehensible for patients at home."
    ]
    for pb in probs:
        p_b = tf.add_paragraph()
        p_b.text = pb
        p_b.font.size = Pt(12.5) # Increased from 11pt
        p_b.font.color.rgb = TEXT_DARK
        p_b.space_before = Pt(10)

    # Right Card: Project Goal & Review 2 Focus
    c_right = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.4), Inches(5.733), Inches(5.4))
    c_right.fill.solid()
    c_right.fill.fore_color.rgb = CARD_BG
    c_right.line.color.rgb = BORDER_COLOR
    c_right.line.width = Pt(1.5)
    
    tf_r = c_right.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = Inches(0.3)
    tf_r.margin_top = Inches(0.25)
    
    p = tf_r.paragraphs[0]
    p.text = "PROJECT GOAL & REVIEW 2 FOCUS"
    p.font.size = Pt(15) # Increased from 13pt
    p.font.bold = True
    p.font.color.rgb = BLUE
    
    goals = [
        "• Core Objective: Build an end-to-end safety-aware clinical NLP pipeline (CareBrief).",
        "• O2 Subsystem: Generate faithful hospital-course summaries with claim-level evidence grounding.",
        "• O3 Subsystem: Generate patient-facing discharge instructions at a controlled reading level (Grade ≤ 8.0).",
        "• Review 2 Focus: Deliver complete specs, design architecture, working React+FastAPI prototype, tools justification, and agile practice."
    ]
    for gl in goals:
        p_g = tf_r.add_paragraph()
        p_g.text = gl
        p_g.font.size = Pt(12.5) # Increased from 11pt
        p_g.font.color.rgb = TEXT_DARK
        p_g.space_before = Pt(10)

    add_footer(slide2, 2)

    # -------------------------------------------------------------------------
    # SLIDE 3: Criterion 1 — System Requirements & Specs (10 Marks)
    # -------------------------------------------------------------------------
    slide3 = prs.slides.add_slide(blank_layout)
    set_bg(slide3)
    add_header(slide3, "Criterion 1: System Requirements & Functional Specifications [10 Marks]", "System Requirements & Specs")
    
    rows, cols = 7, 4
    table_shape = slide3.shapes.add_table(rows, cols, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.4))
    table = table_shape.table
    table.columns[0].width = Inches(1.6)
    table.columns[1].width = Inches(4.5)
    table.columns[2].width = Inches(3.433)
    table.columns[3].width = Inches(2.2)
    
    headers = ["Req ID", "Functional Specification Description", "Technical System Component", "Target Metric"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(12.5) # Increased from 11pt
        p.font.color.rgb = CARD_BG
        
    req_data = [
        ("FR-01 / FR-02", "Ingest discharge notes & support synthetic fixture fallback", "Data Loader & Validator (`src/data`)", "100% Schema Validation"),
        ("FR-03 / FR-04", "Dual O2 summarization (Extractive A vs Generative B)", "O2 Reference Generator (`src/o2_reference`)", "ROUGE-L > 0.35"),
        ("FR-05 / FR-06", "Medical jargon detection & plain-language translation", "Jargon Transformer (`src/o3_patient`)", "Jargon Density < 3.0%"),
        ("FR-07", "Iterative readability control for grade level tuning", "Readability Controller (`src/o3_patient`)", "FKGL Grade Level ≤ 8.0"),
        ("FR-08 / FR-09", "Claim extraction, NLI entailment check & 3-state gate", "Factuality & Safety Gate (`src/safety`)", "Factuality > 90%"),
        ("FR-10 / FR-11", "FastAPI REST endpoints & 11-view React web application", "API & Web UI (`src/api`, `frontend/`)", "Latency < 500ms (P95)")
    ]
    
    for row_idx, data in enumerate(req_data, start=1):
        for col_idx, text in enumerate(data):
            cell = table.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if row_idx % 2 == 1 else GRAY_BG
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.size = Pt(11.5) # Increased from 10pt
            p.font.color.rgb = TEXT_DARK
            if col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = BLUE

    add_footer(slide3, 3)

    # -------------------------------------------------------------------------
    # SLIDE 4: Criterion 1 — Requirements Traceability Matrix
    # -------------------------------------------------------------------------
    slide4 = prs.slides.add_slide(blank_layout)
    set_bg(slide4)
    add_header(slide4, "Criterion 1: Requirements Traceability Matrix & Non-Functional Specs", "System Requirements & Specs")
    
    col_w = Inches(3.7)
    gap = Inches(0.3)
    
    # Card 1: Traceability
    c1 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), col_w, Inches(5.4))
    c1.fill.solid()
    c1.fill.fore_color.rgb = CARD_BG
    c1.line.color.rgb = BORDER_COLOR
    c1.line.width = Pt(1.5)
    tf1 = c1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = Inches(0.25)
    tf1.margin_top = Inches(0.25)
    p = tf1.paragraphs[0]
    p.text = "PROBLEM TRACEABILITY"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = PURPLE
    
    t_items = [
        ("Fragmented EHR Notes", "→ Parsed into structured sections (Chief Complaint, HPI, Labs, Meds)."),
        ("Omission Risks", "→ Verified by Clinical Event Completeness Checker (100% Critical Event Retention)."),
        ("AI Hallucination", "→ Verified by DeBERTa NLI Claim Entailment (Factuality > 90%)."),
        ("Unreadable Jargon", "→ Controlled by Flesch-Kincaid Grade Rewriter (Grade ≤ 8.0).")
    ]
    for prob, sol in t_items:
        p_t = tf1.add_paragraph()
        p_t.text = f"• {prob}\n  {sol}"
        p_t.font.size = Pt(11.5) # Increased from 10pt
        p_t.font.color.rgb = TEXT_DARK
        p_t.space_before = Pt(10)

    # Card 2: Non-Functional Specs
    c2 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + col_w + gap, Inches(1.4), col_w, Inches(5.4))
    c2.fill.solid()
    c2.fill.fore_color.rgb = CARD_BG
    c2.line.color.rgb = BORDER_COLOR
    c2.line.width = Pt(1.5)
    tf2 = c2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = Inches(0.25)
    tf2.margin_top = Inches(0.25)
    p = tf2.paragraphs[0]
    p.text = "NON-FUNCTIONAL SPECS (NFRs)"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = TEAL
    
    nfrs = [
        ("NFR-01: PHI & Privacy", "Zero external API leakage; local synthetic fixture fallback."),
        ("NFR-02: Sub-500ms Latency", "P95 end-to-end execution time under 500 milliseconds."),
        ("NFR-03: Reproducibility", "Fixed seed control (`seed.py`) and 1-command build (`make reproduce`)."),
        ("NFR-04: Modular Monorepo", "Decoupled architecture allowing isolated component unit testing.")
    ]
    for title, desc in nfrs:
        p_n = tf2.add_paragraph()
        p_n.text = f"• {title}\n  {desc}"
        p_n.font.size = Pt(11.5) # Increased from 10pt
        p_n.font.color.rgb = TEXT_DARK
        p_n.space_before = Pt(10)

    # Card 3: Verification & Auditing
    c3 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + (col_w + gap)*2, Inches(1.4), col_w, Inches(5.4))
    c3.fill.solid()
    c3.fill.fore_color.rgb = CARD_BG
    c3.line.color.rgb = BORDER_COLOR
    c3.line.width = Pt(1.5)
    tf3 = c3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = Inches(0.25)
    tf3.margin_top = Inches(0.25)
    p = tf3.paragraphs[0]
    p.text = "AUDIT & ACCEPTANCE HARNESS"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = BLUE
    
    auds = [
        ("Audit Matrix", "Full traceability in `docs/REQUIREMENTS_TRACEABILITY.md`."),
        ("Automated Tests", "59 automated pytest assertions passing 100%."),
        ("Negative Harness", "5 failure mode tests (NT-1 to NT-5) verified."),
        ("Final Audit", "`FINAL_AUDIT.md` confirms 100% specification compliance.")
    ]
    for title, desc in auds:
        p_a = tf3.add_paragraph()
        p_a.text = f"• {title}\n  {desc}"
        p_a.font.size = Pt(11.5) # Increased from 10pt
        p_a.font.color.rgb = TEXT_DARK
        p_a.space_before = Pt(10)

    add_footer(slide4, 4)

    # -------------------------------------------------------------------------
    # SLIDE 5: Criterion 2 — System Design & High-Level Architecture (10 Marks)
    # -------------------------------------------------------------------------
    slide5 = prs.slides.add_slide(blank_layout)
    set_bg(slide5)
    add_header(slide5, "Criterion 2: System Design & High-Level Architecture [10 Marks]", "System Design & Architecture")
    
    stages = [
        ("1. INGEST & EXTRACT", "• Discharge Note Parsing\n• Section Segmentation\n• Event Extraction (`EVT-xxxx`)", BLUE),
        ("2. O2 REFERENCE", "• Baseline A: TextRank\n• Baseline B: distilBART\n• Hospital Course Summary", PURPLE),
        ("3. VERIFY & CONTROL", "• DeBERTa NLI Claim Check\n• Event Completeness (>85%)\n• O3 Readability (Grade ≤8.0)", TEAL),
        ("4. SAFETY & OUTPUT", "• 3-State Safety Gate\n• ACCEPT / REVIEW / ABSTAIN\n• CareBrief Web UI & API", ROSE)
    ]
    
    s_w = Inches(2.7)
    s_gap = Inches(0.3)
    for idx, (title, desc, color) in enumerate(stages):
        box = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + idx*(s_w + s_gap), Inches(1.4), s_w, Inches(3.2))
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = color
        box.line.width = Pt(2.5)
        
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.15)
        tf.margin_top = Inches(0.2)
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.size = Pt(12.5) # Increased from 11pt
        p.font.color.rgb = color
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(11.5) # Increased from 10pt
        p_d.font.color.rgb = TEXT_DARK
        p_d.space_before = Pt(8)

    # Bottom Callout: Key Architecture Design Rationale
    c_bot = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.8), Inches(11.733), Inches(2.0))
    c_bot.fill.solid()
    c_bot.fill.fore_color.rgb = CARD_BG
    c_bot.line.color.rgb = BORDER_COLOR
    c_bot.line.width = Pt(1.5)
    
    tf_b = c_bot.text_frame
    tf_b.word_wrap = True
    tf_b.margin_left = Inches(0.3)
    tf_b.margin_top = Inches(0.2)
    
    p = tf_b.paragraphs[0]
    p.text = "KEY ARCHITECTURAL DESIGN DECISIONS & JUSTIFICATION"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = NAVY
    
    decisions = [
        "1. Decoupled Monorepo Architecture: Isolates data loading, core NLP, safety verification, API routes, and React UI for clean testing.",
        "2. Dual-Baseline Summarization Engine: Evaluates extractive factuality (Baseline A) vs generative fluency (Baseline B) under equal workload.",
        "3. Claim-Level Evidence Grounding: Deconstructs output into atomic claims mapped directly to extracted note evidence IDs (`EVT-0001`)."
    ]
    for dec in decisions:
        p_dc = tf_b.add_paragraph()
        p_dc.text = dec
        p_dc.font.size = Pt(11.5) # Increased from 10pt
        p_dc.font.color.rgb = TEXT_DARK
        p_dc.space_before = Pt(4)

    add_footer(slide5, 5)

    # -------------------------------------------------------------------------
    # SLIDE 6: Criterion 2 — Subsystem Interaction & Data Flow
    # -------------------------------------------------------------------------
    slide6 = prs.slides.add_slide(blank_layout)
    set_bg(slide6)
    add_header(slide6, "Criterion 2: Subsystem Interaction & Data Flow Architecture", "System Design & Architecture")
    
    # Left Box: Sequence Flow Steps
    c_flow = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(6.0), Inches(5.4))
    c_flow.fill.solid()
    c_flow.fill.fore_color.rgb = CARD_BG
    c_flow.line.color.rgb = BORDER_COLOR
    c_flow.line.width = Pt(1.5)
    
    tf = c_flow.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.25)
    
    p = tf.paragraphs[0]
    p.text = "END-TO-END PIPELINE DATA FLOW"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = PURPLE
    
    steps = [
        "1. Ingestion: Client posts note to `/api/v1/analyze`.",
        "2. Preprocessing: Section Parser splits note into Chief Complaint, HPI, Meds, Labs, Course.",
        "3. Evidence Layer: Extracts structured evidence items assigned with IDs (`EVT-0001` to `EVT-0004`).",
        "4. O2 Generation: Extractive / Generative engine generates hospital-course summary.",
        "5. NLI Verification: DeBERTa cross-encoder evaluates claim entailment (Factuality = 94.2%).",
        "6. O3 Translation: Jargon rewriter & FKGL controller produce patient text (Grade 7.8).",
        "7. Safety Gate: Evaluates threshold rules → outputs `ACCEPT`, `REVIEW`, or `ABSTAIN`."
    ]
    for st in steps:
        p_s = tf.add_paragraph()
        p_s.text = st
        p_s.font.size = Pt(11.5) # Increased from 10pt
        p_s.font.color.rgb = TEXT_DARK
        p_s.space_before = Pt(6)

    # Right Box: Component Interaction & Design Consistency
    c_comp = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(1.4), Inches(5.433), Inches(5.4))
    c_comp.fill.solid()
    c_comp.fill.fore_color.rgb = CARD_BG
    c_comp.line.color.rgb = BORDER_COLOR
    c_comp.line.width = Pt(1.5)
    
    tf_c = c_comp.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = Inches(0.3)
    tf_c.margin_top = Inches(0.25)
    
    p = tf_c.paragraphs[0]
    p.text = "DESIGN CONSISTENCY & FAIL-SAFE PROOF"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = BLUE
    
    proofs = [
        ("Unidirectional Data Flow", "Data flows strictly from raw note → evidence → summary → verification → safety gate → UI."),
        ("Graceful Model Fallbacks", "If HuggingFace downloads are offline or sandboxed, system smoothly activates deterministic rule fallbacks without throwing 500 errors."),
        ("Typed Pydantic Contracts", "Strict schema validation (`AnalyzeResponse`, `VerifyResponse`) ensures complete backend/frontend synchronization.")
    ]
    for title, desc in proofs:
        p_p = tf_c.add_paragraph()
        p_p.text = f"• {title}\n  {desc}"
        p_p.font.size = Pt(11.5) # Increased from 10pt
        p_p.font.color.rgb = TEXT_DARK
        p_p.space_before = Pt(10)

    add_footer(slide6, 6)

    # -------------------------------------------------------------------------
    # SLIDE 7: Criterion 3 — Initial Implementation & CareBrief Prototype (10 Marks)
    # -------------------------------------------------------------------------
    slide7 = prs.slides.add_slide(blank_layout)
    set_bg(slide7)
    add_header(slide7, "Criterion 3: Initial Implementation & CareBrief Working Prototype [10 Marks]", "Initial Implementation / Prototype")
    
    w_half = Inches(5.7)
    
    # Left Card: CareBrief UI Overview
    c_ui = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), w_half, Inches(5.4))
    c_ui.fill.solid()
    c_ui.fill.fore_color.rgb = CARD_BG
    c_ui.line.color.rgb = BORDER_COLOR
    c_ui.line.width = Pt(1.5)
    tf_u = c_ui.text_frame
    tf_u.word_wrap = True
    tf_u.margin_left = Inches(0.3)
    tf_u.margin_top = Inches(0.25)
    p = tf_u.paragraphs[0]
    p.text = "CAREBRIEF HOSPITAL WEB INTERFACE"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = ROSE
    
    views = [
        "1. Dashboard: Command center with live KPI cards & system health.",
        "2. Patient Record: EHR viewer with 10 synthetic fixture records.",
        "3. Generate Summary: Two-column workflow with baseline selector.",
        "4. Evidence View: Traceable claim-to-source evidence matrix (`EVT-xxxx`).",
        "5. Patient Instructions: Clinical vs Patient-Friendly side-by-side view.",
        "6. Readability Controller: Live FKGL grade slider (Grade 5.0 to 12.0).",
        "7. System Status: Real-time API endpoint & model environment monitor."
    ]
    for vw in views:
        p_v = tf_u.add_paragraph()
        p_v.text = vw
        p_v.font.size = Pt(11.5) # Increased from 10pt
        p_v.font.color.rgb = TEXT_DARK
        p_v.space_before = Pt(5)

    # Right Card: Core Functionality Demonstrated
    c_fn = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.833), Inches(1.4), Inches(5.7), Inches(5.4))
    c_fn.fill.solid()
    c_fn.fill.fore_color.rgb = CARD_BG
    c_fn.line.color.rgb = BORDER_COLOR
    c_fn.line.width = Pt(1.5)
    tf_fn = c_fn.text_frame
    tf_fn.word_wrap = True
    tf_fn.margin_left = Inches(0.3)
    tf_fn.margin_top = Inches(0.25)
    p = tf_fn.paragraphs[0]
    p.text = "CORE DEMONSTRATED FUNCTIONALITY"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = TEAL
    
    fns = [
        ("EHR Ingestion & Parsing", "Ingests 10 clinical fixture cases (Cardiac, COPD, Appendicitis, DVT, Urosepsis, Stroke, Pneumonia, etc.)."),
        ("O2 Hospital Course", "Generates concise summary grounded in extracted clinical note events."),
        ("O3 Patient Translation", "Translates medical terms (e.g. NSTEMI → Heart Attack, LAD Stent → Artery Tube) while preserving Aspirin 81mg dose."),
        ("Traceable Evidence Matrix", "Clicking any generated claim dynamically highlights its source note text and NLI confidence score.")
    ]
    for title, desc in fns:
        p_f = tf_fn.add_paragraph()
        p_f.text = f"• {title}\n  {desc}"
        p_f.font.size = Pt(11.5) # Increased from 10pt
        p_f.font.color.rgb = TEXT_DARK
        p_f.space_before = Pt(8)

    add_footer(slide7, 7)

    # -------------------------------------------------------------------------
    # SLIDE 8: Criterion 3 — Verification Engine & Negative Testing
    # -------------------------------------------------------------------------
    slide8 = prs.slides.add_slide(blank_layout)
    set_bg(slide8)
    add_header(slide8, "Criterion 3: Safety Gate & Negative Testing Framework (NT-1 to NT-5)", "Initial Implementation / Prototype")
    
    card_w = Inches(3.7)
    
    c_acc = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), card_w, Inches(2.2))
    c_acc.fill.solid()
    c_acc.fill.fore_color.rgb = RGBColor(220, 252, 231)
    c_acc.line.color.rgb = GREEN
    c_acc.line.width = Pt(1.5)
    tf = c_acc.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "✓ ACCEPT (Safe Output)"
    p.font.bold = True
    p.font.size = Pt(13) # Increased from 11pt
    p.font.color.rgb = GREEN
    p_t = tf.add_paragraph()
    p_t.text = "• Factuality ≥ 80.0%\n• Critical Completeness = 100%\n• Reading Grade ≤ 8.0\n• Zero ungrounded claims"
    p_t.font.size = Pt(11) # Increased from 9.5pt
    p_t.font.color.rgb = TEXT_DARK

    c_rev = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(1.4), card_w, Inches(2.2))
    c_rev.fill.solid()
    c_rev.fill.fore_color.rgb = RGBColor(254, 243, 199)
    c_rev.line.color.rgb = GOLD
    c_rev.line.width = Pt(1.5)
    tf = c_rev.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "⚠ REVIEW (Human Review)"
    p.font.bold = True
    p.font.size = Pt(13) # Increased from 11pt
    p.font.color.rgb = GOLD
    p_t = tf.add_paragraph()
    p_t.text = "• Factuality 70.0% – 79.9%\n• Non-critical event missing\n• Minor jargon remaining\n• Flags clinician for review"
    p_t.font.size = Pt(11) # Increased from 9.5pt
    p_t.font.color.rgb = TEXT_DARK

    c_abs = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.8), Inches(1.4), card_w, Inches(2.2))
    c_abs.fill.solid()
    c_abs.fill.fore_color.rgb = RGBColor(254, 226, 226)
    c_abs.line.color.rgb = ROSE
    c_abs.line.width = Pt(1.5)
    tf = c_abs.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "⛔ ABSTAIN (Suppressed)"
    p.font.bold = True
    p.font.size = Pt(13) # Increased from 11pt
    p.font.color.rgb = ROSE
    p_t = tf.add_paragraph()
    p_t.text = "• Factuality < 70.0%\n• Critical procedure missing\n• Hallucinated drug/dose\n• Output safely suppressed"
    p_t.font.size = Pt(11) # Increased from 9.5pt
    p_t.font.color.rgb = TEXT_DARK

    # Table of Negative Tests
    t_shape = slide8.shapes.add_table(6, 4, Inches(0.8), Inches(3.8), Inches(11.733), Inches(3.0))
    tbl = t_shape.table
    tbl.columns[0].width = Inches(1.2)
    tbl.columns[1].width = Inches(3.8)
    tbl.columns[2].width = Inches(5.0)
    tbl.columns[3].width = Inches(1.733)
    
    nt_headers = ["Code", "Negative Test Scenario", "System Detection & Recovery Reaction", "Result"]
    for i, h in enumerate(nt_headers):
        cell = tbl.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(11.5) # Increased from 10pt
        p.font.color.rgb = CARD_BG

    nt_rows = [
        ("NT-1", "Fluent but unfaithful summary (hallucinated dose)", "NLI catches ungrounded claim → Triggers ABSTAIN", "PASSED"),
        ("NT-2", "Omitting key clinical events (appendectomy missing)", "Completeness checker flags missing procedure → Triggers REVIEW", "PASSED"),
        ("NT-3", "Heavy clinical jargon in patient text", "Jargon analyzer detects >5% jargon → Forces plain-language rewrite pass", "PASSED"),
        ("NT-4", "Simulated model / data drift", "Triggers automated safe degraded execution mode", "PASSED"),
        ("NT-5", "Subgroup collapse on complex cases", "Preserves safety thresholds without swallowing exceptions", "PASSED")
    ]
    for r_idx, r_data in enumerate(nt_rows, start=1):
        for c_idx, txt in enumerate(r_data):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if r_idx % 2 == 1 else GRAY_BG
            p = cell.text_frame.paragraphs[0]
            p.text = txt
            p.font.size = Pt(10.5) # Increased from 9.5pt
            p.font.color.rgb = TEXT_DARK
            if c_idx == 3:
                p.font.bold = True
                p.font.color.rgb = GREEN

    add_footer(slide8, 8)

    # -------------------------------------------------------------------------
    # SLIDE 9: Criterion 4 — Use of Tools & Tech (10 Marks)
    # -------------------------------------------------------------------------
    slide9 = prs.slides.add_slide(blank_layout)
    set_bg(slide9)
    add_header(slide9, "Criterion 4: Use of Tools, Technologies & Justification [10 Marks]", "Use of Tools & Technologies")
    
    tbl_s = slide9.shapes.add_table(8, 3, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.4))
    t_tools = tbl_s.table
    t_tools.columns[0].width = Inches(2.5)
    t_tools.columns[1].width = Inches(3.5)
    t_tools.columns[2].width = Inches(5.733)
    
    headers = ["Technology Category", "Selected Tool / Framework", "Engineering Justification & Project Role"]
    for i, h in enumerate(headers):
        cell = t_tools.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(12.5) # Increased from 11pt
        p.font.color.rgb = CARD_BG
        
    tools_data = [
        ("Primary Language & Runtime", "Python 3.11 / 3.13", "Native support for PyTorch, Transformers, spaCy NLP, and FastAPI."),
        ("Backend Web Framework", "FastAPI + Pydantic + Uvicorn", "Async I/O, strict Pydantic schemas, sub-millisecond route dispatch, auto OpenAPI docs."),
        ("ML & NLP Core", "PyTorch + Hugging Face Transformers", "Fine-tuning seq2seq summarization (distilBART) and sentence embedding generation."),
        ("Factuality Verification", "DeBERTa-v3 (`nli-deberta-v3-small`)", "State-of-the-art NLI cross-encoder for claim-to-evidence entailment verification."),
        ("Clinical NLP Parsing", "spaCy (`en_core_web_sm`)", "Fast clinical sentence segmentation, entity recognition, and section parsing."),
        ("Frontend Application", "React 18 + Vite + Tailwind CSS", "Component modularity, zero-latency state updates, polished clinical UI design."),
        ("Containerization & Testing", "Docker + Docker Compose + pytest", "Reproducibility package (`make reproduce`), isolated build environment, 59 tests.")
    ]
    
    for r_i, data in enumerate(tools_data, start=1):
        for c_i, txt in enumerate(data):
            cell = t_tools.cell(r_i, c_i)
            cell.fill.solid()
            cell.fill.fore_color.rgb = CARD_BG if r_i % 2 == 1 else GRAY_BG
            p = cell.text_frame.paragraphs[0]
            p.text = txt
            p.font.size = Pt(11.5) # Increased from 10pt
            p.font.color.rgb = TEXT_DARK
            if c_i == 1:
                p.font.bold = True
                p.font.color.rgb = BLUE

    add_footer(slide9, 9)

    # -------------------------------------------------------------------------
    # SLIDE 10: Criterion 5 — Teamwork & Agile Practice (10 Marks)
    # -------------------------------------------------------------------------
    slide10 = prs.slides.add_slide(blank_layout)
    set_bg(slide10)
    add_header(slide10, "Criterion 5: Teamwork, Agile Practice & Collaboration [10 Marks]", "Teamwork & Agile Practice")
    
    # Left Box: Team Member ID Split
    c_tm = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    c_tm.fill.solid()
    c_tm.fill.fore_color.rgb = CARD_BG
    c_tm.line.color.rgb = BORDER_COLOR
    c_tm.line.width = Pt(1.5)
    tf = c_tm.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "TEAM MEMBER WORK DISTRIBUTION (IDs)"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = PURPLE
    
    roles = [
        ("ID: 2300080209 (Lead AI/ML Engineer)", "Architected evidence extraction layer, O2 reference baselines (Extractive A vs Generative B), and model benchmarking."),
        ("ID: 2300080272 (Clinical NLP Researcher)", "Developed O3 controlled readability rewriter, medical jargon dictionary, and Flesch-Kincaid grade controller."),
        ("ID: 2300080303 (Full-Stack & API Engineer)", "Built FastAPI REST endpoints, Pydantic schemas, and CareBrief 11-page React web application."),
        ("ID: 2300080421 (MLOps & QA/Safety Engineer)", "Implemented DeBERTa NLI factuality checker, 3-state Safety Gate, negative test suite (NT-1 to NT-5), and Docker pipeline.")
    ]
    for r_title, r_desc in roles:
        p_r = tf.add_paragraph()
        p_r.text = f"• {r_title}\n  {r_desc}"
        p_r.font.size = Pt(11) # Increased from 9.5pt
        p_r.font.color.rgb = TEXT_DARK
        p_r.space_before = Pt(8)

    # Right Box: Agile Practice & Sprint Execution
    c_agile = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.4), Inches(5.633), Inches(5.4))
    c_agile.fill.solid()
    c_agile.fill.fore_color.rgb = CARD_BG
    c_agile.line.color.rgb = BORDER_COLOR
    c_agile.line.width = Pt(1.5)
    tf_a = c_agile.text_frame
    tf_a.word_wrap = True
    tf_a.margin_left = Inches(0.3)
    tf_a.margin_top = Inches(0.25)
    p = tf_a.paragraphs[0]
    p.text = "AGILE SPRINTS & COLLABORATION EVIDENCE"
    p.font.bold = True
    p.font.size = Pt(14) # Increased from 12pt
    p.font.color.rgb = TEAL
    
    agiles = [
        ("Sprint 1 (Weeks 1-2)", "Problem definition, functional specs (FR-01 to 11), dataset validation."),
        ("Sprint 2 (Weeks 3-4)", "Core O2/O3 model development, evidence extraction pipeline, jargon transformer."),
        ("Sprint 3 (Weeks 5-6)", "DeBERTa NLI factuality verification, 3-state Safety Gate, negative testing harness."),
        ("Sprint 4 (Review 2)", "CareBrief 11-view React web UI, FastAPI REST integration, Docker containerization, 100% test pass rate."),
        ("Collaboration Evidence", "Git feature branching (`feature/o2-models`, `feature/react-ui`), 59 automated CI tests, and 1-command build (`make reproduce`).")
    ]
    for title, desc in agiles:
        p_ag = tf_a.add_paragraph()
        p_ag.text = f"• {title}: {desc}"
        p_ag.font.size = Pt(11) # Increased from 9.5pt
        p_ag.font.color.rgb = TEXT_DARK
        p_ag.space_before = Pt(8)

    add_footer(slide10, 10)

    # Save presentation
    output_path = "/Users/yogitha/.gemini/antigravity/scratch/HLTH-37/HLTH-37_Review2_Presentation.pptx"
    prs.save(output_path)
    
    # Also copy to Downloads folder
    downloads_path = "/Users/yogitha/Downloads/HLTH-37_Review2_Presentation.pptx"
    prs.save(downloads_path)
    print(f"Presentation saved to: {output_path} and copied to: {downloads_path}")

if __name__ == "__main__":
    create_presentation()
