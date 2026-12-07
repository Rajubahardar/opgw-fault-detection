"""
Generates all deliverables for Sumit Karki's track (06_presentation_and_refs/):
  1. ieee_references.md             - IEEE-formatted bibliography & WBS mapping (10 core papers)
  2. abbreviations_nomenclature.md  - Thesis preliminary tables (Acronyms & Symbols/Units)
  3. OPGW_Defense_Slides.pptx       - 15-slide 16:9 warm-orange telemetry defense deck
"""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


CREAM_BG = RGBColor(250, 247, 242)      # #FAF7F2 warm off-white canvas
CARD_WHITE = RGBColor(255, 255, 255)    # #FFFFFF crisp telemetry card
PEACH_TINT = RGBColor(255, 243, 230)    # #FFF3E6 soft orange highlight card
ORANGE_MAIN = RGBColor(217, 83, 30)     # #D9531E MATLAB signature burnt orange
ORANGE_BRIGHT = RGBColor(235, 122, 36)  # #EB7A24 warm amber-orange accent
CHARCOAL = RGBColor(33, 37, 41)         # #212529 crisp dark ink
SLATE = RGBColor(92, 102, 112)          # #5C6670 muted caption slate
WARM_BORDER = RGBColor(230, 218, 204)   # #E6DACC subtle warm border
TEAL_KPI = RGBColor(15, 118, 110)       # #0F766E secondary KPI contrast


def apply_cream_canvas(slide) -> None:
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = CREAM_BG
    bg.line.fill.background()


def add_header(slide, title: str, subtitle: str, slide_num: int) -> None:
    apply_cream_canvas(slide)

    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = ORANGE_MAIN
    top_bar.line.fill.background()

    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(0.32), Inches(0.10), Inches(0.76))
    pill.fill.solid()
    pill.fill.fore_color.rgb = ORANGE_BRIGHT
    pill.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.78), Inches(0.26), Inches(11.8), Inches(0.52))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(23)
    p.font.bold = True
    p.font.color.rgb = CHARCOAL

    sb = slide.shapes.add_textbox(Inches(0.78), Inches(0.78), Inches(11.9), Inches(0.34))
    stf = sb.text_frame
    sp = stf.paragraphs[0]
    sp.text = subtitle
    sp.font.size = Pt(12.5)
    sp.font.color.rgb = ORANGE_MAIN
    sp.font.bold = True

    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.18), Inches(12.233), Inches(0.025))
    line.fill.solid()
    line.fill.fore_color.rgb = WARM_BORDER
    line.line.fill.background()

    fb = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(12.233), Inches(0.28))
    ftf = fb.text_frame
    fp = ftf.paragraphs[0]
    fp.text = f"IOE Pulchowk Campus  |  OPGW-Based Transmission Line Fault Detection & Location     •     Slide {slide_num} of 15"
    fp.font.size = Pt(10)
    fp.font.color.rgb = SLATE


def add_bullets(slide, left, top, width, height, items, font_size=14) -> None:
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_WHITE
    card.line.color.rgb = WARM_BORDER

    box = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.22), Inches(width - 0.5), Inches(height - 0.44))
    tf = box.text_frame
    tf.word_wrap = True
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(12)
        r1 = p.add_run()
        r1.text = f"▸ {lead}: " if lead else "▸ "
        r1.font.bold = True
        r1.font.size = Pt(font_size)
        r1.font.color.rgb = ORANGE_MAIN

        r2 = p.add_run()
        r2.text = body
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = CHARCOAL


def add_card(slide, left, top, width, height, heading: str, lines: list[str], accent=ORANGE_MAIN, tinted=False) -> None:
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = PEACH_TINT if tinted else CARD_WHITE
    card.line.color.rgb = ORANGE_BRIGHT if tinted else WARM_BORDER

    hbar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left + 0.14), Inches(top + 0.12), Inches(width - 0.28), Inches(0.04))
    hbar.fill.solid()
    hbar.fill.fore_color.rgb = accent
    hbar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.22), Inches(width - 0.36), Inches(height - 0.32))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = heading.upper()
    p0.font.bold = True
    p0.font.size = Pt(13)
    p0.font.color.rgb = accent
    p0.space_after = Pt(8)

    for line in lines:
        p = tf.add_paragraph()
        p.text = f"• {line}"
        p.font.size = Pt(12.2)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(5)


def add_image_card(slide, img_path: Path, left, top, width, height, caption: str) -> None:
    frame = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    frame.fill.solid()
    frame.fill.fore_color.rgb = CARD_WHITE
    frame.line.color.rgb = WARM_BORDER

    if img_path.exists():
        slide.shapes.add_picture(str(img_path), Inches(left + 0.12), Inches(top + 0.10), width=Inches(width - 0.24))
    else:
        tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + height / 2 - 0.3), Inches(width - 0.4), Inches(0.6))
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.text = f"[Missing image: {img_path.name}]"
        p.font.color.rgb = ORANGE_MAIN

    cap = slide.shapes.add_textbox(Inches(left + 0.12), Inches(top + height - 0.32), Inches(width - 0.24), Inches(0.28))
    cp = cap.text_frame.paragraphs[0]
    cp.alignment = PP_ALIGN.CENTER
    cp.text = caption
    cp.font.size = Pt(9.5)
    cp.font.italic = True
    cp.font.color.rgb = SLATE


def build_deck(repo_root: Path, out_pptx: Path) -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1: Warm-Orange Telemetry Title Slide
    s1 = prs.slides.add_slide(blank)
    apply_cream_canvas(s1)

    banner = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    banner.fill.solid()
    banner.fill.fore_color.rgb = ORANGE_MAIN
    banner.line.fill.background()

    btb = s1.shapes.add_textbox(Inches(0.75), Inches(0.24), Inches(11.8), Inches(0.5))
    bp = btb.text_frame.paragraphs[0]
    bp.text = "TRIBHUVAN UNIVERSITY   |   INSTITUTE OF ENGINEERING   |   PULCHOWK CAMPUS"
    bp.font.size = Pt(13.5)
    bp.font.bold = True
    bp.font.color.rgb = CARD_WHITE

    hero = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(1.35), Inches(11.833), Inches(3.85))
    hero.fill.solid()
    hero.fill.fore_color.rgb = CARD_WHITE
    hero.line.color.rgb = WARM_BORDER

    accent_left = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(1.35), Inches(0.14), Inches(3.85))
    accent_left.fill.solid()
    accent_left.fill.fore_color.rgb = ORANGE_BRIGHT
    accent_left.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.15), Inches(1.60), Inches(11.1), Inches(3.4))
    tf = tb.text_frame
    tf.word_wrap = True

    p_tag = tf.paragraphs[0]
    p_tag.text = "BE MAJOR PROJECT FINAL DEFENSE  •  POWER SYSTEMS & PROTECTION"
    p_tag.font.size = Pt(12.5)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ORANGE_MAIN
    p_tag.space_after = Pt(12)

    p_title = tf.add_paragraph()
    p_title.text = "OPGW-Based Transmission Line Fault Detection, Location & Electro-Thermo-Mechanical Diagnostics"
    p_title.font.size = Pt(29)
    p_title.font.bold = True
    p_title.font.color.rgb = CHARCOAL
    p_title.space_after = Pt(14)

    p_sub = tf.add_paragraph()
    p_sub.text = "Two-End Traveling-Wave Fault Location (64.17 m MAE), 10-Class Wavelet-ML Classification (97.08% RF) & 6-Layer COMSOL 6.4 Multiphysics Analysis on a 230 kV, 50 Hz, 100 km Line"
    p_sub.font.size = Pt(14.5)
    p_sub.font.color.rgb = SLATE

    team_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(5.48), Inches(11.833), Inches(1.45))
    team_card.fill.solid()
    team_card.fill.fore_color.rgb = PEACH_TINT
    team_card.line.color.rgb = ORANGE_BRIGHT

    tb_team = s1.shapes.add_textbox(Inches(1.05), Inches(5.65), Inches(11.2), Inches(1.15))
    ttf = tb_team.text_frame
    tp1 = ttf.paragraphs[0]
    tp1.text = "PROJECT TEAM:  Raju Bahardar (@Rajubahardar)  |  Rabi Jayswal (@RabiJayswal)  |  Rajesh (@Rajesh1318)  |  Sumit Karki (@karkisumit2580legend-code)"
    tp1.font.size = Pt(12.5)
    tp1.font.bold = True
    tp1.font.color.rgb = CHARCOAL
    tp1.space_after = Pt(6)
    tp2 = ttf.add_paragraph()
    tp2.text = "Department of Electrical Engineering, Pulchowk Campus, Lalitpur, Nepal   •   Repository: github.com/Rajubahardar/opgw-fault-detection"
    tp2.font.size = Pt(11.5)
    tp2.font.color.rgb = ORANGE_MAIN

    # Slide 2: Context & Problem Statement
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "1. Context & Problem Statement", "Why Classical Impedance Relays Fail & How OPGW Solves Both Protection and Asset Safety", 2)
    add_bullets(s2, 0.55, 1.42, 12.23, 5.45, [
        ("High-Resistance & Remote-Infeed Blindness", "Single-end impedance relays (Simple Reactance & Takagi) suffer severe reactance-effect shifts when fault resistance Rf reaches 50–100 Ω under active load flow, producing 16.35–31.37 km mean errors."),
        ("GPS Vulnerability vs. Deterministic OPGW Telemetry", "Conventional double-ended traveling-wave relays rely on external GPS clocks susceptible to spoofing/outages; existing Optical Ground Wire (OPGW) fibers provide deterministic sub-microsecond sync."),
        ("Unmodeled Electro-Thermo-Mechanical (ETM) Cable Risk", "During ground faults, high short-circuit currents (5–25 kA) divert into OPGW strands, risking aluminum thermal softening, yield-stress failure, or optical fiber attenuation if clearing exceeds 100 ms."),
        ("Unified Research Goal", "Combine two-end db4 DWT traveling-wave fault location (< 300 m target), 10-class ML fault classification, and 6-layer COMSOL ETM verification in one end-to-end framework.")
    ], font_size=14)

    # Slide 3: System Architecture
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "2. System Architecture & Research Pillars", "Four Integrated Engineering Modules Across Simulink, Python Signal/ML & COMSOL 6.4", 3)
    add_card(s3, 0.55, 1.45, 5.95, 2.55, "Pillar 1: 230 kV EMT Line & 720-Case Dataset", [
        "Distributed-parameter Bergeron line (230 kV, 50 Hz, 100 km)",
        "500 kHz sampling (Ts = 2 μs) capturing sharp current wavefronts",
        "720-case full factorial sweep (10 faults × 6 distances × 4 Rf × 3 angles)"
    ], ORANGE_MAIN)
    add_card(s3, 6.83, 1.45, 5.95, 2.55, "Pillar 2: Classical Impedance Benchmarking", [
        "720-case Single-End Simple Reactance & Takagi baselines",
        "Quantifies reactance-effect error across Rf (0.1–100 Ω) and distance",
        "Establishes rigorous benchmark against two-end OPGW TW locator"
    ], ORANGE_BRIGHT)
    add_card(s3, 0.55, 4.25, 5.95, 2.55, "Pillar 3: Two-End TW Locator & ML Classifier", [
        "Clarke aerial-mode transform + 4-level db4 DWT (64.17 m MAE)",
        "100.0% of all 720 cases within 300 m single-tower-span limit",
        "10-class RF (97.08%) & SVM (81.81%) tested under AWGN & jitter"
    ], TEAL_KPI, tinted=True)
    add_card(s3, 6.83, 4.25, 5.95, 2.55, "Pillar 4: 6-Layer COMSOL OPGW Multiphysics", [
        "Coupled Electromagnetic -> Heat Transfer -> Solid Mechanics (Ø20 mm)",
        "Evaluates 5–25 kA surges up to 500 ms against IEC 200 °C & yield limits",
        "Verifies 1550 nm FBG strain sensing & < 0.2 dB/km optical integrity"
    ], ORANGE_MAIN, tinted=True)

    # Slide 4: Literature Foundations
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "3. Core Literature Foundations (IEEE & Peer-Reviewed)", "Grounded Directly in 10 Foundational Studies Across TW, Wavelets, ML & OPGW ETM", 4)
    add_bullets(s4, 0.55, 1.42, 12.23, 5.45, [
        ("Magnago & Abur (1998) [1] & Elhaffar (2008) [2]", "Clarke modal decoupling (Iα), current traveling waves over CVT-limited voltage waves, and DWT Detail-1 squared coefficients (WTC²) for Type-D double-ended fault location."),
        ("Schweitzer et al. (2014) [3] & Shrestha & Mutha (2022) [4]", "Two-end law x = [L + v(t1 - t2)] / 2, aerial wave velocity v = 1/sqrt(L1*C1), zero-crossing sensitivity, timing jitter physics, and 300 m single-tower-span accuracy benchmark."),
        ("Takagi et al. (1982) [5]", "Superimposed pure-fault current (ΔIS) single-ended impedance estimator and analytical proof of fault current diversion into overhead ground wires (OPGW)."),
        ("Dash et al. (2007) [6], Silva et al. (2006) [7] & Turanlı & Yakut (2024) [8]", "DWT sub-band energy features for 10-class SVM/RF fault classification, short post-fault windows, stratified CV, and AWGN noise robustness testing."),
        ("Jurado-Pérez et al. (2026) [9] & Ashfaq et al. (2025) [10]", "6-layer Ø20 mm OPGW coupled ETM modeling in COMSOL 6.x, Lorentz pinch forces, yield-strength failure criteria, FBG sensitivity, and 0.2 dB/km optical attenuation limit.")
    ], font_size=13.5)

    # Slide 5: 230 kV Simulink EMT Model & 720-Case Dataset
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "4. Simulink 230 kV EMT Model & 720-Case Dataset", "High-Resolution Distributed-Parameter Modeling (01_simulink_data/ & dataset_out/)", 5)
    add_card(s5, 0.55, 1.45, 5.9, 5.3, "Base Case System Telemetry", [
        "Nominal Voltage & Frequency: 230 kV RMS, 50 Hz",
        "Line Length & Model: 100 km distributed-parameter Bergeron line",
        "Power Flow Condition: Sending 0° vs. Receiving -10° active load flow",
        "Sampling Rate: fs = 500 kHz (Ts = 2.0 μs, 50,001 samples / 0.1 s)",
        "Theoretical Wave Velocity: v = 289,942.32 m/s (0.9665 c)",
        "Prototype Verification: 77.0 m location error (vs. 300 m target)"
    ], ORANGE_MAIN)
    add_card(s5, 6.78, 1.45, 6.0, 5.3, "Full Factorial 720-Case Dataset Matrix", [
        "10 Fault Classes: AG, BG, CG, AB, BC, CA, ABG, BCG, CAG, ABC",
        "6 Fault Distances: 10, 25, 40, 55, 70, and 85 km from Sending Bus",
        "4 Fault Resistances (Rf): 0.1 Ω, 10 Ω, 50 Ω, and 100 Ω",
        "3 Inception Angles (θf): 0° (zero-crossing), 45°, and 90° (peak)",
        "Total Cases: 10 × 6 × 4 × 3 = 720 .mat files (1.6 GB archive)",
        "Tracked Prototype: data_sample/ (10 cases) + metadata.csv"
    ], ORANGE_BRIGHT, tinted=True)

    # Slide 6: Classical Single-End Impedance Benchmark (Rf Degradation)
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "5. Classical Impedance Baseline: Resistance Degradation", "720-Case Single-End Simple Reactance vs. Takagi Error Across Rf (05_baseline_benchmark/)", 6)
    add_image_card(
        s6,
        repo_root / "05_baseline_benchmark" / "baseline_rf_degradation.png",
        0.55, 1.42, 7.35, 5.35,
        "Fig. 1: Single-End Reactance & Takagi Location Error vs. Fault Resistance Rf (720 Cases)"
    )
    add_card(s6, 8.12, 1.42, 4.66, 5.35, "Key Findings (720 Cases)", [
        "Rf = 0.1 Ω: Reactance 2.84 km | Takagi 2.73 km mean error",
        "Rf = 10 Ω: Reactance 5.70 km | Takagi 2.31 km mean error",
        "Rf = 50 Ω: Reactance 19.84 km | Takagi 10.23 km mean error",
        "Rf = 100 Ω: Reactance 31.37 km (71.1 km max) | Takagi 16.35 km (64.3 km max)",
        "Physics: Remote-end active load infeed injects out-of-phase current into Rf, creating a large fictitious reactance."
    ], ORANGE_MAIN, tinted=True)

    # Slide 7: Baseline Breakdown by Fault Type & Distance
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "6. Baseline Breakdown by Fault Type & Distance", "Why Single-End Estimators Fail on SLG Faults and Far-End Faults", 7)
    add_image_card(
        s7,
        repo_root / "05_baseline_benchmark" / "figures" / "fig1_baseline_by_fault_type.png",
        0.55, 1.42, 6.0, 4.35,
        "Fig. 2a: Mean Error Across All 10 Fault Classes"
    )
    add_image_card(
        s7,
        repo_root / "05_baseline_benchmark" / "figures" / "fig2_baseline_by_distance.png",
        6.78, 1.42, 6.0, 4.35,
        "Fig. 2b: Takagi Error Profile Across Fault Distance (10–85 km)"
    )
    add_card(s7, 0.55, 5.92, 12.23, 0.98, "Diagnostic Takeaway", [
        "Takagi reduces phase-fault error (LL/DLG/3-Ph: ~3.3–3.5 km) but jumps to 18.33 km mean error on SLG faults due to zero-sequence source impedance mismatch, and climbs from 4.54 km (10 km) to 16.13 km (85 km) as remote infeed increases."
    ], ORANGE_BRIGHT, tinted=True)

    # Slide 8: Two-End OPGW Traveling-Wave Fault Location
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "7. Proposed Two-End OPGW Traveling-Wave Locator", "64.17 m Mean Error Across All 720 Cases — 255x More Accurate Than Takagi at 100 Ω", 8)
    add_card(s8, 0.55, 1.42, 5.55, 5.35, "720-Case Two-End TW Telemetry", [
        "Overall MAE (720 Cases): 64.17 m (0.064 km) — P95 = 147.98 m",
        "1-Span Accuracy (< 300 m): 100.0% (720 / 720 cases located)",
        "Method: Clarke aerial mode Iα + 4-level db4 DWT + parabolic sub-sample arrival refinement (t1, t2).",
        "Complete Immunity: Error stays ~64 m across Rf = 0.1–100 Ω, 0°–90° inception angles, and 10–85 km distances."
    ], TEAL_KPI, tinted=True)
    add_image_card(
        s8,
        repo_root / "05_baseline_benchmark" / "figures" / "fig3_tw_vs_impedance_rf.png",
        6.32, 1.42, 6.46, 5.35,
        "Fig. 3: OPGW Two-End Traveling-Wave vs. Classical Single-End Benchmarks (720 Cases)"
    )

    # Slide 9: 10-Class Machine Learning Fault Classification & Robustness
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "8. 10-Class Wavelet-ML Classifier & Robustness Sweeps", "Random Forest (97.08%) & RBF-SVM (81.81%) Under AWGN Noise & Timing Jitter", 9)
    add_image_card(
        s9,
        repo_root / "04_ml_robustness" / "noise_performance.png",
        0.55, 1.42, 6.0, 4.35,
        "Fig. 4a: Classification & Location Robustness vs. AWGN SNR (40 -> 15 dB)"
    )
    add_image_card(
        s9,
        repo_root / "04_ml_robustness" / "timing_jitter.png",
        6.78, 1.42, 6.0, 4.35,
        "Fig. 4b: Synchronization Jitter Sensitivity (0.0 -> 5.0 μs)"
    )
    add_card(s9, 0.55, 5.92, 12.23, 0.98, "Key Robustness Findings", [
        "Clean 5-Fold Stratified CV: RF = 97.08% accuracy (Macro-F1 = 0.9705) | SVM = 81.81%. Timing Jitter: OPGW optical sync (≤ 0.2 μs) keeps MAE ≤ 73.15 m (100% < 300 m), whereas 5.0 μs GPS jitter degrades MAE to 818.52 m (22.97% < 300 m)."
    ], ORANGE_MAIN, tinted=True)

    # Slide 10: COMSOL 6.4 Coupled ETM OPGW Model Setup
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "9. COMSOL 6.4 6-Layer Coupled OPGW Model", "Electro-Thermo-Mechanical Physics & Geometry (02_comsol_opgw/)", 10)
    add_card(s10, 0.55, 1.45, 5.9, 5.3, "6-Layer Ø20 mm OPGW Cross-Section", [
        "Layer 1 (r = 0–0.5 mm): Silica Optical Fiber Core (SiO2)",
        "Layer 2 (r = 0.5–0.8 mm): Acrylate / PBT Optical Buffer",
        "Layer 3 (r = 0.8–1.2 mm): Thixotropic Filling Gel (thermal barrier)",
        "Layer 4 (r = 1.2–4.5 mm): AISI 304 Stainless Steel Central Tube",
        "Layer 5 (r = 4.5–7.5 mm): Aluminum-Clad Steel (ACS) Inner Armor",
        "Layer 6 (r = 7.5–10.0 mm): AA 1350-H19 Outer Aluminum Strands"
    ], ORANGE_MAIN)
    add_card(s10, 6.78, 1.45, 6.0, 5.3, "Bidirectional Multiphysics Coupling", [
        "Magnetic Fields (mf): 50 Hz axial fault surges (5, 15, 25 kA) with skin effect (μr,ACS = 150) and conductance sharing.",
        "Heat Transfer (ht): Joule heating Q = J·E with temperature-dependent σe(T), k(T), cp(T) and convection h = 15 W/(m²·K).",
        "Solid Mechanics (solid): Generalized plane strain driven by thermal expansion + Lorentz pinch force (F = J × B).",
        "Transient Horizon: 0–500 ms (captures 100 ms primary & 500 ms backup clearing)."
    ], ORANGE_BRIGHT, tinted=True)

    # Slide 11: COMSOL Results — Thermal, Mechanical & Optical Telemetry
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "10. COMSOL ETM Results: Mechanical Yield Governs OPGW Safety", "25 kA Short-Circuit Surge Analysis (02_comsol_opgw/fig5_opgw_thermal_strain.png)", 11)
    add_image_card(
        s11,
        repo_root / "02_comsol_opgw" / "fig5_opgw_thermal_strain.png",
        0.55, 1.42, 7.35, 5.35,
        "Fig. 5: OPGW Conductor Heating, Von Mises Stress vs. Yield & Optical Fiber Strain (5–25 kA)"
    )
    add_card(s11, 8.12, 1.42, 4.66, 5.35, "Critical Findings (25 kA Surge)", [
        "100 ms Primary Clearing: Peak stress = 97.62 MPa -> SAFE (below AA 1350-H19 yield strength).",
        "500 ms Backup Clearing: Peak temp = 149.42 °C (< 200 °C IEC limit), BUT von Mises stress reaches 393.66 MPa > 115.2 MPa yield -> MECHANICAL FAILURE.",
        "Optical Core Isolation: Silica core stays at 20 °C (0.145 dB/km < 0.2 dB/km limit), guaranteeing uninterrupted TW telemetry.",
        "FBG Strain Signature: 260.2 με axial strain (0.312 nm shift at 1550 nm)."
    ], ORANGE_MAIN, tinted=True)

    # Slide 12: Integrated System Synthesis
    s12 = prs.slides.add_slide(blank)
    add_header(s12, "11. Integrated Engineering Synthesis", "How High-Speed OPGW TW Protection Directly Protects OPGW Physical Integrity", 12)
    add_bullets(s12, 0.55, 1.45, 12.23, 5.35, [
        ("Closed-Loop Protection & Asset Health Synergy", "COMSOL proves that a 25 kA fault cleared in 500 ms causes permanent mechanical yielding (393.66 MPa), whereas sub-100 ms clearing keeps stress at 97.62 MPa (SAFE)."),
        ("Sub-Cycle Wavefront Speed Enables Sub-100 ms Tripping", "Because the central silica fiber remains thermally insulated at 20 °C during the surge (attenuation 0.145 dB/km), OPGW carries undisturbed traveling-wave timing pulses for ultra-fast breaker tripping."),
        ("255x–489x Location Accuracy Gain Over Impedance Relays", "Pinpointing faults to 64.17 m mean error (100% within one 300 m tower span vs. 16.35–31.37 km classical errors at 100 Ω) accelerates patrol crew dispatch and minimizes outage duration.")
    ], font_size=14.5)

    # Slide 13: Team Contributions & Repository Governance
    s13 = prs.slides.add_slide(blank)
    add_header(s13, "12. Team Contributions & Repository Architecture", "Modular CODEOWNERS Structure on GitHub (Rajubahardar/opgw-fault-detection)", 13)
    add_card(s13, 0.55, 1.45, 5.95, 2.55, "Raju Bahardar (@Rajubahardar)", [
        "01_simulink_data/ & data_sample/: 230 kV EMT model & 720-case dataset",
        "02_comsol_opgw/: 6-layer coupled COMSOL 6.4 ETM model & Figure 5",
        "05_baseline_benchmark/ & docs/: 720-case baselines & thesis chapters"
    ], ORANGE_MAIN)
    add_card(s13, 6.83, 1.45, 5.95, 2.55, "Rabi Jayswal (@RabiJayswal)", [
        "03_tw_signal_processing/: Clarke modal transform, db4 DWT arrival detection",
        "Two-end traveling-wave fault locator across all 720 cases (64.17 m MAE)",
        "100.0% sub-tower-span (< 300 m) accuracy verification"
    ], TEAL_KPI)
    add_card(s13, 0.55, 4.25, 5.95, 2.55, "Rajesh (@Rajesh1318)", [
        "04_ml_robustness/: DWT energy/entropy feature extraction",
        "10-class Random Forest (97.08%) & RBF-SVM (81.81%) classification",
        "AWGN SNR noise & OPGW/GPS timing jitter sweeps"
    ], TEAL_KPI)
    add_card(s13, 6.83, 4.25, 5.95, 2.55, "Sumit Karki (@karkisumit2580legend-code)", [
        "06_presentation_and_refs/: IEEE bibliography & literature mapping",
        "Thesis preliminary nomenclature & abbreviations tables",
        "Final defense presentation deck & visual integration"
    ], ORANGE_BRIGHT, tinted=True)

    # Slide 14: Conclusions & Future Scope
    s14 = prs.slides.add_slide(blank)
    add_header(s14, "13. Conclusions & Future Scope", "Summary of Contributions & Extensions for Nepal's 230/400 kV Grid", 14)
    add_card(s14, 0.55, 1.45, 5.95, 5.3, "Key Conclusions", [
        "Built a reproducible 720-case 230 kV, 50 Hz, 100 km EMT dataset at 500 kHz.",
        "Demonstrated severe high-resistance degradation in single-end Reactance (31.37 km) and Takagi (16.35 km) methods at Rf = 100 Ω.",
        "Validated two-end Clarke + db4 DWT traveling-wave location with 64.17 m MAE (100% < 300 m) and 97.08% RF fault classification.",
        "Proved via 6-layer COMSOL ETM modeling that mechanical yield stress (393.66 MPa at 500 ms) governs OPGW survival, validating < 100 ms primary clearing."
    ], ORANGE_MAIN)
    add_card(s14, 6.83, 1.45, 6.0, 5.3, "Future Scope", [
        "Multi-terminal teed-line traveling-wave protection for Nepal's interconnected hydro corridors.",
        "Real-time Hardware-in-the-Loop (HIL) validation using OPAL-RT / RTDS and commercial TW relays.",
        "Distributed Acoustic / Temperature Sensing (DAS/DTS) integration along live OPGW spans for simultaneous lightning-strike & sag monitoring."
    ], ORANGE_BRIGHT, tinted=True)

    # Slide 15: Q&A
    s15 = prs.slides.add_slide(blank)
    apply_cream_canvas(s15)

    top15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.22))
    top15.fill.solid()
    top15.fill.fore_color.rgb = ORANGE_MAIN
    top15.line.fill.background()

    card15 = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.75), Inches(10.333), Inches(4.0))
    card15.fill.solid()
    card15.fill.fore_color.rgb = CARD_WHITE
    card15.line.color.rgb = ORANGE_BRIGHT

    tb15 = s15.shapes.add_textbox(Inches(1.8), Inches(2.25), Inches(9.733), Inches(3.0))
    tf15 = tb15.text_frame
    p15_1 = tf15.paragraphs[0]
    p15_1.alignment = PP_ALIGN.CENTER
    p15_1.text = "Thank You"
    p15_1.font.size = Pt(44)
    p15_1.font.bold = True
    p15_1.font.color.rgb = ORANGE_MAIN
    p15_1.space_after = Pt(14)

    p15_2 = tf15.add_paragraph()
    p15_2.alignment = PP_ALIGN.CENTER
    p15_2.text = "Questions & Committee Discussion"
    p15_2.font.size = Pt(21)
    p15_2.font.bold = True
    p15_2.font.color.rgb = CHARCOAL
    p15_2.space_after = Pt(22)

    p15_3 = tf15.add_paragraph()
    p15_3.alignment = PP_ALIGN.CENTER
    p15_3.text = "Full Code, 720-Case Dataset & COMSOL Model:  github.com/Rajubahardar/opgw-fault-detection"
    p15_3.font.size = Pt(13)
    p15_3.font.color.rgb = SLATE

    prs.save(str(out_pptx))


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    repo_root = out_dir.parent
    build_deck(repo_root, out_dir / "OPGW_Defense_Slides.pptx")
    print("Generated warm-orange defense deck in 06_presentation_and_refs/OPGW_Defense_Slides.pptx!")


if __name__ == "__main__":
    main()
