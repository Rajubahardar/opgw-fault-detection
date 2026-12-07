"""
Generates all deliverables for Sumit Karki's track (06_presentation_and_refs/):
  1. ieee_references.md             - IEEE-formatted bibliography & WBS mapping (10 core papers)
  2. abbreviations_nomenclature.md  - Thesis preliminary tables (Acronyms & Symbols/Units)
  3. OPGW_Defense_Slides.pptx       - 15-slide 16:9 defense deck embedding project PNG plots
"""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


IEEE_REFERENCES_MD = """# IEEE Bibliography & Literature Mapping (`06_presentation_and_refs/`)

**Track Owner:** Sumit Karki (`@karkisumit2580legend-code`)  
**Citation Standard:** IEEE Reference Style (for IOE Pulchowk BE Major Project Thesis & Defense)

---

## 1. Complete IEEE Reference List

1. **[1]** F. H. Magnago and A. Abur, "Fault location using wavelets," *IEEE Trans. Power Del.*, vol. 13, no. 4, pp. 1475–1480, Oct. 1998.  
   * **Key Takeaway:** Establishes Clarke modal decoupling ($I_\\alpha$) and `db4` Discrete Wavelet Transform (DWT) Detail Level-1 ($d_1$) coefficient peaks for pinpointing initial wavefront arrival times ($t_1, t_2$).

2. **[2]** A. Elhaffar, "Power transmission line fault location based on current traveling waves," Ph.D. dissertation, Dept. Elect. Eng., Helsinki Univ. Technol. (Aalto Univ.), Espoo, Finland, 2008.  
   * **Key Takeaway:** Proves current traveling waves ($I_S, I_R$) outperform voltage waves due to capacitive voltage transformer (CVT) bandwidth limits, validates distributed-parameter Bergeron line modeling, and formulates squared detail-coefficient ($WTC^2$) detection for Type-D double-ended fault location.

3. **[3]** E. O. Schweitzer, III, A. Guzmán, M. V. Mynam, V. Skendzic, B. Kasztenny, and S. Marx, "Locating faults by the traveling waves they launch," in *Proc. 67th Annu. Conf. Protective Relay Engineers (CPRE)*, College Station, TX, USA, Mar./Apr. 2014, pp. 95–110.  
   * **Key Takeaway:** Provides the double-ended traveling-wave location law $x = \\frac{L + v(t_1 - t_2)}{2}$, aerial wave speed $v = 1/\\sqrt{L_1 C_1}$, zero-crossing ($0^\\circ$) weak-wavefront analysis, and timing jitter sensitivity ($\\approx 150\\text{–}300\\text{ m}$ location shift per $1\\,\\mu\\text{s}$ synchronization error).

4. **[4]** B. Shrestha and S. Mutha, "Transmission line parameter estimation using traveling-wave fault location data," Schweitzer Engineering Laboratories (SEL), Pullman, WA, USA, Tech. Paper, 2022.  
   * **Key Takeaway:** Benchmarks practical two-end traveling-wave fault location accuracy within one tower span ($\\approx 300\\text{ m}$) and relates sequence impedance ($Z_1, Z_0$) to propagation velocity.

5. **[5]** T. Takagi, Y. Yamakoshi, M. Yamaura, R. Kondow, and T. Matsushima, "Development of a new type fault locator using the one-terminal voltage and current data," *IEEE Trans. Power App. Syst.*, vol. PAS-101, no. 8, pp. 2892–2898, Aug. 1982.  
   * **Key Takeaway:** Formulates the classical single-ended impedance fault locator $x = \\frac{\\text{Im}(V_S \\cdot \\Delta I_S^*)}{\\text{Im}(Z_1 I_S \\cdot \\Delta I_S^*)}$ using superimposed pure-fault current $\\Delta I_S$, and demonstrates how ground fault current diverts into overhead ground wires (OPGW) before draining through tower-footing resistances.

6. **[6]** P. K. Dash, S. R. Samantaray, and G. Panda, "Fault classification and section identification of an advanced series-compensated transmission line using support vector machine," *IEEE Trans. Power Del.*, vol. 22, no. 1, pp. 67–73, Jan. 2007.  
   * **Key Takeaway:** Demonstrates multi-resolution DWT sub-band energy feature extraction across modal and phase currents for 10-class fault classification (`AG` through `ABC`) using Radial Basis Function Support Vector Machines (RBF-SVM).

7. **[7]** K. M. Silva, B. A. Souza, and N. S. D. Brito, "Fault detection and classification in transmission lines based on wavelet transform and ANN," *IEEE Trans. Power Del.*, vol. 21, no. 4, pp. 2058–2063, Oct. 2006.  
   * **Key Takeaway:** Establishes short post-fault sampling windows ($2\\text{–}5\\text{ ms}$) and ground-to-aerial modal energy ratios ($E_0 / E_\\alpha$) to reliably separate grounded (`AG`, `ABG`) from ungrounded (`AB`, `ABC`) faults across varying inception angles.

8. **[8]** M. Turanlı and M. Yakut, "Classification of faults in power system transmission lines using deep learning methods with real, synthetic, and public datasets," *Appl. Sci.*, vol. 14, 2024.  
   * **Key Takeaway:** Defines rigorous synthetic Simulink dataset design across all 10 fault classes, stratified cross-validation without data leakage, and Additive White Gaussian Noise (AWGN) robustness benchmarking ($15\\text{–}40\\text{ dB}$ SNR).

9. **[9]** I. Jurado-Pérez *et al.*, "Coupled electro-thermo-mechanical model for damage prediction in OPGW cables under short-circuit and lightning stresses," *Eng*, vol. 7, no. 8, Art. no. 372, 2026.  
   * **Key Takeaway:** Models a 6-layer $\\varnothing 20\\text{ mm}$ OPGW cross-section in COMSOL Multiphysics (`mf` $\\to$ `ht` $\\to$ `solid`) with temperature-dependent $\\sigma_e(T), k(T), c_p(T)$, Lorentz pinch forces ($\\mathbf{J}\\times\\mathbf{B}$), combined thermal/yield-stress failure criteria ($T > T_{\\text{crit}}$ or $\\sigma_{\\text{eq}} > \\sigma_y(T)$), and $1550\\text{ nm}$ FBG strain/temperature sensitivity.

10. **[10]** M. Ashfaq *et al.*, "Comprehensive analysis of temperature distribution in OPGW cable considering ramifications of short-circuit current," *Sci. Rep.*, vol. 15, Art. no. 21949, 2025.  
    * **Key Takeaway:** Proves outer-Aluminum / inner-ACS hybrid armor reduces skin-effect heating, models non-adiabatic natural convection ($h \\approx 10\\text{–}15\\text{ W/(m}^2\\cdot\\text{K)}$) and delayed thermal diffusion into the central silica fiber, and verifies optical attenuation remains below the $0.2\\text{ dB/km}$ high-speed telemetry limit.

---

## 2. Literature-to-Implementation Matrix

| Ref | Project Module | Exact Equation / Parameter Adopted in Our Project |
| :--- | :--- | :--- |
| **[1], [2]** | `03_tw_signal_processing/` | Clarke aerial current $I_\\alpha = \\frac{1}{3}(2I_a - I_b - I_c)$; 4-level `db4` DWT; $WTC^2$ arrival picking |
| **[3], [4]** | `01_simulink_data/`, `03_tw_signal_processing/` | $x = \\frac{L + v(t_1 - t_2)}{2}$; $v = 1/\\sqrt{L_1 C_1} = 289{,}942.32\\text{ m/s}$; $300\\text{ m}$ tower-span target |
| **[5]** | `05_baseline_benchmark/` | Single-end Takagi benchmark across 720 cases ($R_f = 0.1\\text{–}100\\,\\Omega$) & OPGW fault-current diversion |
| **[6], [7], [8]** | `04_ml_robustness/` | 720-case synthetic matrix (10 classes); DWT sub-band energy/entropy + RF & RBF-SVM; AWGN & jitter sweeps |
| **[9], [10]** | `02_comsol_opgw/` | 6-layer $\\varnothing 20\\text{ mm}$ COMSOL 6.4 ETM model ($5\\text{–}25\\text{ kA}$, $500\\text{ ms}$); $\\sigma_{\\text{eq}}$ vs. $\\sigma_y(T)$; IEC $200^\\circ\\text{C}$ & $0.2\\text{ dB/km}$ checks |
"""


NOMENCLATURE_MD = """# List of Abbreviations & Nomenclature (`06_presentation_and_refs/`)

**Track Owner:** Sumit Karki (`@karkisumit2580legend-code`)  
**Purpose:** Preliminary pages for BE Major Project Thesis Report (IOE Pulchowk Campus)

---

## 1. List of Abbreviations

| Acronym | Full Form |
| :--- | :--- |
| **AA** | All-Aluminum Alloy (`AA 1350-H19` outer conductor strands) |
| **ACS** | Aluminum-Clad Steel (inner armor strands) |
| **ANN** | Artificial Neural Network |
| **AWGN** | Additive White Gaussian Noise |
| **CT** | Current Transformer |
| **CV** | Cross-Validation |
| **CVT** | Capacitive Voltage Transformer |
| **DLG** | Double-Line-to-Ground Fault (`ABG`, `BCG`, `CAG`) |
| **DWT** | Discrete Wavelet Transform (`db4` Daubechies-4 mother wavelet) |
| **EMT** | Electromagnetic Transients |
| **ETM** | Electro-Thermo-Mechanical (coupled multiphysics) |
| **FBG** | Fiber Bragg Grating ($1550\\text{ nm}$ optical sensing wavelength) |
| **GPS** | Global Positioning System |
| **IEC** | International Electrotechnical Commission (`IEC 60794-4-1`, `IEC 60949`) |
| **LL** | Line-to-Line Fault (`AB`, `BC`, `CA`) |
| **ML** | Machine Learning |
| **OPGW** | Optical Ground Wire |
| **PBT** | Polybutylene Terephthalate (optical buffer tube) |
| **RBF-SVM** | Radial Basis Function Support Vector Machine |
| **RF** | Random Forest Classifier |
| **RMS** | Root Mean Square |
| **SLG** | Single-Line-to-Ground Fault (`AG`, `BG`, `CG`) |
| **SNR** | Signal-to-Noise Ratio ($\\text{dB}$) |
| **SS304** | AISI 304 Stainless Steel Central Optical Tube |
| **TW / TWFL** | Traveling Wave / Traveling-Wave Fault Location |
| **WBS** | Work Breakdown Structure |
| **WTC** | Wavelet Transform Coefficient |

---

## 2. Nomenclature (Symbols & SI Units)

| Symbol | Physical Quantity | Unit |
| :--- | :--- | :--- |
| $L$ | Total transmission line length ($100\\text{ km}$) | $\\text{km}$ (or $\\text{m}$) |
| $x$ | Estimated fault distance from sending-end bus | $\\text{km}$ (or $\\text{m}$) |
| $v$ | Aerial-mode traveling-wave propagation velocity ($289{,}942.32\\text{ m/s}$) | $\\text{m/s}$ |
| $L_1, C_1$ | Positive-sequence line inductance and capacitance per unit length | $\\text{H/m},\\; \\text{F/m}$ |
| $Z_1, Z_0$ | Positive-sequence and zero-sequence line impedances | $\\Omega/\\text{km}$ |
| $f_0$ | Nominal power system frequency ($50\\text{ Hz}$) | $\\text{Hz}$ |
| $f_s, T_s$ | Sampling frequency ($500\\text{ kHz}$) and sampling interval ($2\\,\\mu\\text{s}$) | $\\text{Hz},\\; \\mu\\text{s}$ |
| $t_1, t_2$ | Initial wavefront arrival timestamps at Sending and Receiving ends | $\\text{s}$ (or $\\mu\\text{s}$) |
| $I_a, I_b, I_c$ | Three-phase instantaneous line currents | $\\text{A}$ (or $\\text{kA}$) |
| $I_\\alpha, I_\\beta, I_0$ | Clarke modal current components (aerial $\\alpha, \\beta$ and ground $0$) | $\\text{A}$ |
| $V_S, I_S$ | Sending-end fundamental voltage and current phasors | $\\text{V},\\; \\text{A}$ |
| $\\Delta I_S$ | Superimposed (pure-fault) sending-end current phasor ($I_{S,\\text{fault}} - I_{S,\\text{pre}}$) | $\\text{A}$ |
| $R_f$ | Fault path resistance ($0.1, 10, 50, 100\\,\\Omega$) | $\\Omega$ |
| $\\theta_f$ | Fault inception angle ($0^\\circ, 45^\\circ, 90^\\circ$) | $\\text{deg}$ ($^\\circ$) |
| $\\sigma_t$ | Synchronization timing jitter standard deviation | $\\mu\\text{s}$ (or $\\text{ns}$) |
| $I_{\\text{fault}}$ | RMS short-circuit surge current in OPGW ($5, 15, 25\\text{ kA}$) | $\\text{kA}$ |
| $\\sigma_e(T)$ | Temperature-dependent electrical conductivity | $\\text{S/m}$ |
| $k(T), c_p(T)$ | Temperature-dependent thermal conductivity and specific heat capacity | $\\text{W/(m}\\cdot\\text{K)},\\; \\text{J/(kg}\\cdot\\text{K)}$ |
| $h_{\\text{conv}}$ | Convective heat transfer coefficient ($15\\text{ W/(m}^2\\cdot\\text{K)}$) | $\\text{W/(m}^2\\cdot\\text{K)}$ |
| $T_{\\max}, T_{\\text{core}}$ | Peak outer conductor temperature and central optical fiber temperature | $^\\circ\\text{C}$ |
| $\\sigma_{\\text{eq}}, \\sigma_y(T)$ | Von Mises equivalent stress and temperature-dependent yield strength | $\\text{MPa}$ |
| $\\varepsilon_z$ | Axial optical-fiber mechanical microstrain | $\\mu\\varepsilon$ |
| $\\Delta\\lambda_B$ | Reflected $1550\\text{ nm}$ Fiber Bragg Grating wavelength shift | $\\text{nm}$ (or $\\text{pm}$) |
| $\\alpha_{\\text{opt}}$ | Optical fiber attenuation coefficient ($< 0.2\\text{ dB/km}$ threshold) | $\\text{dB/km}$ |
"""


NAVY = RGBColor(15, 39, 71)
TEAL = RGBColor(0, 128, 128)
ACCENT = RGBColor(217, 119, 6)
DARK = RGBColor(30, 41, 59)
MUTED = RGBColor(100, 116, 139)
LIGHT_BG = RGBColor(248, 250, 252)
WHITE = RGBColor(255, 255, 255)
BORDER = RGBColor(203, 213, 225)


def add_header(slide, title: str, subtitle: str, slide_num: int) -> None:
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(11.5), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = NAVY

    sb = slide.shapes.add_textbox(Inches(0.6), Inches(0.82), Inches(11.8), Inches(0.35))
    stf = sb.text_frame
    sp = stf.paragraphs[0]
    sp.text = subtitle
    sp.font.size = Pt(13)
    sp.font.color.rgb = TEAL
    sp.font.bold = True

    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.22), Inches(12.133), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER
    line.line.fill.background()

    fb = slide.shapes.add_textbox(Inches(0.6), Inches(7.12), Inches(12.133), Inches(0.28))
    ftf = fb.text_frame
    fp = ftf.paragraphs[0]
    fp.text = f"IOE Pulchowk Campus | BE Major Project: OPGW-Based Transmission Line Fault Detection & Location     |     Slide {slide_num}"
    fp.font.size = Pt(10)
    fp.font.color.rgb = MUTED


def add_bullets(slide, left, top, width, height, items, font_size=14) -> None:
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        r1 = p.add_run()
        r1.text = f"▪ {lead}: " if lead else "▪ "
        r1.font.bold = True
        r1.font.size = Pt(font_size)
        r1.font.color.rgb = NAVY

        r2 = p.add_run()
        r2.text = body
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = DARK


def add_card(slide, left, top, width, height, heading: str, lines: list[str], accent=NAVY) -> None:
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_BG
    card.line.color.rgb = BORDER

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.14), Inches(width - 0.36), Inches(height - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = heading
    p0.font.bold = True
    p0.font.size = Pt(15)
    p0.font.color.rgb = accent
    p0.space_after = Pt(8)

    for line in lines:
        p = tf.add_paragraph()
        p.text = f"• {line}"
        p.font.size = Pt(12.5)
        p.font.color.rgb = DARK
        p.space_after = Pt(5)


def add_image_or_placeholder(slide, img_path: Path, left, top, width, height, placeholder_title: str, placeholder_desc: str) -> None:
    if img_path.exists():
        slide.shapes.add_picture(str(img_path), Inches(left), Inches(top), width=Inches(width))
    else:
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        box.fill.solid()
        box.fill.fore_color.rgb = LIGHT_BG
        box.line.color.rgb = ACCENT
        tb = slide.shapes.add_textbox(Inches(left + 0.3), Inches(top + height / 2 - 0.55), Inches(width - 0.6), Inches(1.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.alignment = PP_ALIGN.CENTER
        p1.text = placeholder_title
        p1.font.bold = True
        p1.font.size = Pt(15)
        p1.font.color.rgb = ACCENT
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.text = placeholder_desc
        p2.font.size = Pt(12)
        p2.font.color.rgb = MUTED


def build_deck(repo_root: Path, out_pptx: Path) -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1: Title Slide
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    stripe = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(5.35), Inches(13.333), Inches(0.08))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = TEAL
    stripe.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.85), Inches(1.15), Inches(11.6), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p_univ = tf.paragraphs[0]
    p_univ.text = "TRIBHUVAN UNIVERSITY  |  INSTITUTE OF ENGINEERING  |  PULCHOWK CAMPUS"
    p_univ.font.size = Pt(14)
    p_univ.font.bold = True
    p_univ.font.color.rgb = RGBColor(148, 210, 189)
    p_univ.space_after = Pt(18)

    p_title = tf.add_paragraph()
    p_title.text = "OPGW-Based Transmission Line Fault Detection, Location & Electro-Thermo-Mechanical Diagnostics"
    p_title.font.size = Pt(31)
    p_title.font.bold = True
    p_title.font.color.rgb = WHITE
    p_title.space_after = Pt(16)

    p_sub = tf.add_paragraph()
    p_sub.text = "Hybrid Two-End Traveling-Wave Protection, Wavelet-ML Classification & 6-Layer COMSOL Multiphysics Analysis on a 230 kV, 50 Hz, 100 km Line"
    p_sub.font.size = Pt(16)
    p_sub.font.color.rgb = RGBColor(203, 213, 225)

    tb_team = s1.shapes.add_textbox(Inches(0.85), Inches(5.65), Inches(11.6), Inches(1.4))
    ttf = tb_team.text_frame
    tp1 = ttf.paragraphs[0]
    tp1.text = "Project Team:  Raju Bahardar (@Rajubahardar)  |  Rabi Jayswal (@RabiJayswal)  |  Rajesh (@Rajesh1318)  |  Sumit Karki (@karkisumit2580legend-code)"
    tp1.font.size = Pt(13.5)
    tp1.font.bold = True
    tp1.font.color.rgb = WHITE
    tp1.space_after = Pt(6)
    tp2 = ttf.add_paragraph()
    tp2.text = "Department of Electrical Engineering, Pulchowk Campus, Lalitpur, Nepal"
    tp2.font.size = Pt(12.5)
    tp2.font.color.rgb = RGBColor(148, 163, 184)

    # Slide 2: Context & Problem Statement
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "1. Context & Problem Statement", "Why Classical Impedance Relays Fail & How OPGW Solves Both Protection and Cable Safety", 2)
    add_bullets(s2, 0.6, 1.45, 12.0, 5.4, [
        ("High-Resistance & Remote-Infeed Blindness", "Single-end impedance relays (Simple Reactance & Takagi) suffer severe reactance-effect shifts when fault resistance Rf reaches 50–100 Ω under active load flow, producing 16–31 km mean errors."),
        ("GPS Vulnerability vs. Deterministic OPGW Telemetry", "Conventional double-ended traveling-wave relays rely on external GPS clocks susceptible to spoofing/outages; existing Optical Ground Wire (OPGW) fibers provide deterministic sub-microsecond sync."),
        ("Unmodeled Electro-Thermo-Mechanical (ETM) Cable Risk", "During ground faults, high short-circuit currents (5–25 kA) divert into OPGW strands, risking aluminum thermal softening, yield-stress failure, or optical fiber attenuation if clearing exceeds 100 ms."),
        ("Unified Research Goal", "Combine two-end db4 DWT traveling-wave fault location (< 300 m target), 10-class ML fault classification, and 6-layer COMSOL ETM verification in one end-to-end framework.")
    ], font_size=14.5)

    # Slide 3: Research Objectives & Architecture
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "2. System Architecture & Research Objectives", "Four Integrated Engineering Pillars Across Simulink, Python Signal/ML & COMSOL 6.4", 3)
    add_card(s3, 0.6, 1.5, 5.85, 2.5, "Pillar 1: 230 kV EMT Line & 720-Case Dataset", [
        "Distributed-parameter Bergeron line (230 kV, 50 Hz, 100 km)",
        "500 kHz sampling (Ts = 2 μs) capturing sharp current wavefronts",
        "720-case full factorial sweep (10 faults × 6 distances × 4 Rf × 3 angles)"
    ], NAVY)
    add_card(s3, 6.85, 1.5, 5.85, 2.5, "Pillar 2: Classical Impedance Benchmarking", [
        "720-case Single-End Simple Reactance & Takagi baselines",
        "Quantifies reactance-effect error across Rf (0.1–100 Ω) and distance",
        "Establishes rigorous benchmark against two-end OPGW TW locator"
    ], TEAL)
    add_card(s3, 0.6, 4.25, 5.85, 2.5, "Pillar 3: Two-End TW Locator & ML Classifier", [
        "Clarke aerial-mode transform + 4-level db4 DWT arrival detection",
        "Sub-tower-span accuracy (< 300 m) immune to Rf and load flow",
        "10-class RF & RBF-SVM classifier tested under AWGN & timing jitter"
    ], TEAL)
    add_card(s3, 6.85, 4.25, 5.85, 2.5, "Pillar 4: 6-Layer COMSOL OPGW Multiphysics", [
        "Coupled Electromagnetic -> Heat Transfer -> Solid Mechanics (Ø20 mm)",
        "Evaluates 5–25 kA surges up to 500 ms against IEC 200 °C & yield limits",
        "Verifies 1550 nm FBG strain sensing & < 0.2 dB/km optical integrity"
    ], ACCENT)

    # Slide 4: Literature Foundations
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "3. Core Literature Foundations (IEEE & Peer-Reviewed)", "Grounded Directly in 10 Foundational Studies Across TW, Wavelets, ML & OPGW ETM", 4)
    add_bullets(s4, 0.6, 1.45, 12.1, 5.4, [
        ("Magnago & Abur (1998) [1] & Elhaffar (2008) [2]", "Clarke modal decoupling (Iα), current traveling waves over CVT-limited voltage waves, and DWT Detail-1 squared coefficients (WTC²) for Type-D double-ended fault location."),
        ("Schweitzer et al. (2014) [3] & Shrestha & Mutha (2022) [4]", "Two-end law x = [L + v(t1 - t2)] / 2, aerial wave velocity v = 1/sqrt(L1*C1), zero-crossing sensitivity, timing jitter physics, and 300 m single-tower-span accuracy benchmark."),
        ("Takagi et al. (1982) [5]", "Superimposed pure-fault current (ΔIS) single-ended impedance estimator and analytical proof of fault current diversion into overhead ground wires (OPGW)."),
        ("Dash et al. (2007) [6], Silva et al. (2006) [7] & Turanlı & Yakut (2024) [8]", "DWT sub-band energy features for 10-class SVM/RF fault classification, short post-fault windows, stratified CV, and AWGN noise robustness testing."),
        ("Jurado-Pérez et al. (2026) [9] & Ashfaq et al. (2025) [10]", "6-layer Ø20 mm OPGW coupled ETM modeling in COMSOL 6.x, Lorentz pinch forces, yield-strength failure criteria, FBG sensitivity, and 0.2 dB/km optical attenuation limit.")
    ], font_size=13.5)

    # Slide 5: 230 kV Simulink EMT Model & 720-Case Dataset
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "4. Simulink 230 kV EMT Model & 720-Case Dataset", "High-Resolution Distributed-Parameter Modeling (01_simulink_data/ & dataset_out/)", 5)
    add_card(s5, 0.6, 1.5, 5.8, 5.2, "System & Simulation Parameters", [
        "Nominal Voltage & Frequency: 230 kV RMS, 50 Hz",
        "Line Length & Model: 100 km distributed-parameter Bergeron line",
        "Power Flow Condition: Sending 0° vs. Receiving -10° active load flow",
        "Sampling Rate: fs = 500 kHz (Ts = 2.0 μs, 50,001 samples / 0.1 s)",
        "Theoretical Wave Velocity: v = 289,942.32 m/s (0.9665 c)",
        "Prototype Verification: 77.0 m location error (vs. 300 m target)"
    ], NAVY)
    add_card(s5, 6.75, 1.5, 5.95, 5.2, "Full Factorial 720-Case Dataset Matrix", [
        "10 Fault Classes: AG, BG, CG, AB, BC, CA, ABG, BCG, CAG, ABC",
        "6 Fault Distances: 10, 25, 40, 55, 70, and 85 km from Sending Bus",
        "4 Fault Resistances (Rf): 0.1 Ω, 10 Ω, 50 Ω, and 100 Ω",
        "3 Inception Angles (θf): 0° (zero-crossing), 45°, and 90° (peak)",
        "Total Cases: 10 × 6 × 4 × 3 = 720 .mat files (1.6 GB archive)",
        "Tracked Prototype: data_sample/ (10 cases) + metadata.csv"
    ], TEAL)

    # Slide 6: Classical Single-End Impedance Benchmark (Rf Degradation)
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "5. Classical Impedance Baseline: Resistance Degradation", "720-Case Single-End Simple Reactance vs. Takagi Error Across Rf (05_baseline_benchmark/)", 6)
    add_image_or_placeholder(
        s6,
        repo_root / "05_baseline_benchmark" / "baseline_rf_degradation.png",
        0.6, 1.45, 7.3, 5.2,
        "Baseline Rf Degradation Plot",
        "05_baseline_benchmark/baseline_rf_degradation.png"
    )
    add_card(s6, 8.15, 1.5, 4.55, 5.15, "Key Findings (720 Cases)", [
        "Rf = 0.1 Ω: Reactance 2.84 km | Takagi 2.73 km mean error",
        "Rf = 10 Ω: Reactance 5.70 km | Takagi 2.31 km mean error",
        "Rf = 50 Ω: Reactance 19.84 km | Takagi 10.23 km mean error",
        "Rf = 100 Ω: Reactance 31.37 km (71.1 km max) | Takagi 16.35 km (64.3 km max)",
        "Physics: Remote-end active load infeed injects out-of-phase current into Rf, creating a large fictitious reactance."
    ], NAVY)

    # Slide 7: Baseline Breakdown by Fault Type & Distance
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "6. Baseline Breakdown by Fault Type & Distance", "Why Single-End Estimators Fail on SLG Faults and Far-End Faults", 7)
    add_image_or_placeholder(
        s7,
        repo_root / "05_baseline_benchmark" / "figures" / "fig1_baseline_by_fault_type.png",
        0.6, 1.5, 5.9, 4.3,
        "Error by Fault Type",
        "05_baseline_benchmark/figures/fig1_baseline_by_fault_type.png"
    )
    add_image_or_placeholder(
        s7,
        repo_root / "05_baseline_benchmark" / "figures" / "fig2_baseline_by_distance.png",
        6.8, 1.5, 5.9, 4.3,
        "Error by Fault Distance",
        "05_baseline_benchmark/figures/fig2_baseline_by_distance.png"
    )
    tb7 = s7.shapes.add_textbox(Inches(0.6), Inches(5.95), Inches(12.1), Inches(0.95))
    tf7 = tb7.text_frame
    tf7.word_wrap = True
    p7 = tf7.paragraphs[0]
    p7.text = "Takeaway: Takagi reduces phase-fault error (LL/DLG/3-Ph: ~3.3–3.5 km) but jumps to 18.33 km mean error on SLG faults due to zero-sequence source impedance angle mismatch, and climbs from 4.54 km (at 10 km) to 16.13 km (at 85 km) as remote infeed increases."
    p7.font.size = Pt(12.5)
    p7.font.bold = True
    p7.font.color.rgb = DARK

    # Slide 8: Two-End OPGW Traveling-Wave Fault Location
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "7. Proposed Two-End OPGW Traveling-Wave Locator", "Clarke Modal Decoupling + db4 DWT Arrival Picking (03_tw_signal_processing/)", 8)
    add_card(s8, 0.6, 1.5, 5.6, 5.2, "Signal Processing Pipeline", [
        "1. Clarke Modal Transform: Extracts aerial mode Iα = (2Ia - Ib - Ic)/3, eliminating ground-mode dispersion.",
        "2. 4-Level db4 DWT: Isolates high-frequency transient wavefronts (125–250 kHz Detail-1 band).",
        "3. Adaptive WTC² Peak Detection: Captures exact arrival timestamps t1 (Sending) & t2 (Receiving), even for weak 0° faults.",
        "4. Two-End Location Law: x = [L + v(t1 - t2)] / 2, completely independent of Rf, load flow, and source impedance."
    ], NAVY)
    add_image_or_placeholder(
        s8,
        repo_root / "05_baseline_benchmark" / "figures" / "fig3_tw_vs_impedance_rf.png",
        6.45, 1.5, 6.25, 5.1,
        "Pending Merge: TW vs. Impedance Comparison Plot",
        "Auto-generated from 03_tw_signal_processing/tw_results_720.csv via build_defense_figures.py"
    )

    # Slide 9: 10-Class Machine Learning Fault Classification & Robustness (NOW EMBEDS REAL PLOTS!)
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "8. 10-Class Wavelet-ML Classifier & Robustness Sweeps", "Random Forest & RBF-SVM Performance Under AWGN Noise & Timing Jitter (04_ml_robustness/)", 9)
    add_image_or_placeholder(
        s9,
        repo_root / "04_ml_robustness" / "noise_performance.png",
        0.6, 1.5, 5.9, 4.3,
        "AWGN Noise Robustness",
        "04_ml_robustness/noise_performance.png"
    )
    add_image_or_placeholder(
        s9,
        repo_root / "04_ml_robustness" / "timing_jitter.png",
        6.8, 1.5, 5.9, 4.3,
        "Synchronization Jitter Sweep",
        "04_ml_robustness/timing_jitter.png"
    )
    tb9 = s9.shapes.add_textbox(Inches(0.6), Inches(5.95), Inches(12.1), Inches(0.95))
    tf9 = tb9.text_frame
    tf9.word_wrap = True
    p9 = tf9.paragraphs[0]
    p9.text = "Takeaway: 10-class Random Forest & RBF-SVM classifiers (trained on DWT modal sub-band features across 720 cases) maintain high accuracy under AWGN noise, while deterministic OPGW fiber sync eliminates GPS timing jitter degradation."
    p9.font.size = Pt(12.5)
    p9.font.bold = True
    p9.font.color.rgb = DARK

    # Slide 10: COMSOL 6.4 Coupled ETM OPGW Model Setup
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "9. COMSOL 6.4 6-Layer Coupled OPGW Model", "Electro-Thermo-Mechanical Physics & Geometry (02_comsol_opgw/)", 10)
    add_card(s10, 0.6, 1.5, 5.9, 5.2, "6-Layer Ø20 mm OPGW Cross-Section", [
        "Layer 1 (r = 0–0.5 mm): Silica Optical Fiber Core (SiO2)",
        "Layer 2 (r = 0.5–0.8 mm): Acrylate / PBT Optical Buffer",
        "Layer 3 (r = 0.8–1.2 mm): Thixotropic Filling Gel (thermal barrier)",
        "Layer 4 (r = 1.2–4.5 mm): AISI 304 Stainless Steel Central Tube",
        "Layer 5 (r = 4.5–7.5 mm): Aluminum-Clad Steel (ACS) Inner Armor",
        "Layer 6 (r = 7.5–10.0 mm): AA 1350-H19 Outer Aluminum Strands"
    ], NAVY)
    add_card(s10, 6.8, 1.5, 5.9, 5.2, "Bidirectional Multiphysics Coupling", [
        "Magnetic Fields (mf): 50 Hz axial fault surges (5, 15, 25 kA) with skin effect (μr,ACS = 150) and conductance sharing.",
        "Heat Transfer (ht): Joule heating Q = J·E with temperature-dependent σe(T), k(T), cp(T) and convection h = 15 W/(m²·K).",
        "Solid Mechanics (solid): Generalized plane strain driven by thermal expansion + Lorentz pinch force (F = J × B).",
        "Transient Horizon: 0–500 ms (captures 100 ms primary & 500 ms backup clearing)."
    ], ACCENT)

    # Slide 11: COMSOL Results — Thermal, Mechanical & Optical Telemetry
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "10. COMSOL ETM Results: Mechanical Yield Governs OPGW Safety", "25 kA Short-Circuit Surge Analysis (fig5_opgw_thermal_strain.png)", 11)
    add_image_or_placeholder(
        s11,
        repo_root / "02_comsol_opgw" / "fig5_opgw_thermal_strain.png",
        0.55, 1.42, 7.35, 5.4,
        "COMSOL Figure 5",
        "02_comsol_opgw/fig5_opgw_thermal_strain.png"
    )
    add_card(s11, 8.1, 1.5, 4.65, 5.25, "Critical Findings (25 kA Surge)", [
        "100 ms Primary Clearing: Peak stress = 97.62 MPa -> SAFE (below AA 1350-H19 yield strength).",
        "500 ms Backup Clearing: Peak temp = 149.42 °C (< 200 °C IEC limit), BUT von Mises stress reaches 393.66 MPa > 115.2 MPa yield -> MECHANICAL FAILURE.",
        "Optical Core Isolation: Silica core stays at 20 °C (0.145 dB/km < 0.2 dB/km limit), guaranteeing uninterrupted TW telemetry.",
        "FBG Strain Signature: 260.2 με axial strain (0.312 nm shift at 1550 nm)."
    ], ACCENT)

    # Slide 12: Integrated System Synthesis
    s12 = prs.slides.add_slide(blank)
    add_header(s12, "11. Integrated Engineering Synthesis", "How High-Speed OPGW TW Protection Directly Protects OPGW Physical Integrity", 12)
    add_bullets(s12, 0.6, 1.55, 12.1, 5.1, [
        ("Closed-Loop Protection & Asset Health Synergy", "COMSOL proves that a 25 kA fault cleared in 500 ms causes permanent mechanical yielding (393.66 MPa), whereas sub-100 ms clearing keeps stress at 97.62 MPa (SAFE)."),
        ("Sub-Cycle Wavefront Speed Enables Sub-100 ms Tripping", "Because the central silica fiber remains thermally insulated at 20 °C during the surge (attenuation 0.145 dB/km), OPGW carries undisturbed traveling-wave timing pulses for ultra-fast breaker tripping."),
        ("200x–400x Location Accuracy Gain Over Impedance Relays", "Pinpointing the fault within a single tower span (< 300 m target vs. 16.35–31.37 km classical errors at 100 Ω) accelerates patrol crew dispatch and minimizes outage duration.")
    ], font_size=14.5)

    # Slide 13: Team Contributions & Repository Governance
    s13 = prs.slides.add_slide(blank)
    add_header(s13, "12. Team Contributions & Repository Architecture", "Modular CODEOWNERS Structure on GitHub (Rajubahardar/opgw-fault-detection)", 13)
    add_card(s13, 0.6, 1.5, 5.9, 2.5, "Raju Bahardar (@Rajubahardar)", [
        "01_simulink_data/ & data_sample/: 230 kV EMT model & 720-case dataset",
        "02_comsol_opgw/: 6-layer coupled COMSOL 6.4 ETM model & Figure 5",
        "05_baseline_benchmark/ & docs/: 720-case baselines & thesis chapters"
    ], NAVY)
    add_card(s13, 6.8, 1.5, 5.9, 2.5, "Rabi Jayswal (@RabiJayswal)", [
        "03_tw_signal_processing/: Clarke modal transform, db4 DWT arrival detection",
        "Two-end traveling-wave fault locator across all 720 cases",
        "Sub-tower-span (< 300 m) accuracy verification"
    ], TEAL)
    add_card(s13, 0.6, 4.25, 5.9, 2.5, "Rajesh (@Rajesh1318)", [
        "04_ml_robustness/: DWT energy/entropy feature extraction",
        "10-class Random Forest & RBF-SVM fault classification",
        "AWGN SNR noise & OPGW/GPS timing jitter sweeps"
    ], TEAL)
    add_card(s13, 6.8, 4.25, 5.9, 2.5, "Sumit Karki (@karkisumit2580legend-code)", [
        "06_presentation_and_refs/: IEEE bibliography & literature mapping",
        "Thesis preliminary nomenclature & abbreviations tables",
        "Final defense presentation deck & visual integration"
    ], ACCENT)

    # Slide 14: Conclusions & Future Scope
    s14 = prs.slides.add_slide(blank)
    add_header(s14, "13. Conclusions & Future Scope", "Summary of Contributions & Extensions for Nepal's 230/400 kV Grid", 14)
    add_card(s14, 0.6, 1.55, 5.9, 5.0, "Key Conclusions", [
        "Built a reproducible 720-case 230 kV, 50 Hz, 100 km EMT dataset at 500 kHz.",
        "Demonstrated severe high-resistance degradation in single-end Reactance (31.37 km) and Takagi (16.35 km) methods at Rf = 100 Ω.",
        "Validated two-end Clarke + db4 DWT traveling-wave location with 77.0 m prototype error, immune to Rf and remote infeed.",
        "Proved via 6-layer COMSOL ETM modeling that mechanical yield stress (393.66 MPa at 500 ms) governs OPGW survival, validating < 100 ms primary clearing."
    ], NAVY)
    add_card(s14, 6.8, 1.55, 5.9, 5.0, "Future Scope", [
        "Multi-terminal teed-line traveling-wave protection for Nepal's interconnected hydro corridors.",
        "Real-time Hardware-in-the-Loop (HIL) validation using OPAL-RT / RTDS and commercial TW relays.",
        "Distributed Acoustic / Temperature Sensing (DAS/DTS) integration along live OPGW spans for simultaneous lightning-strike & sag monitoring."
    ], TEAL)

    # Slide 15: Q&A
    s15 = prs.slides.add_slide(blank)
    bg15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg15.fill.solid()
    bg15.fill.fore_color.rgb = NAVY
    bg15.line.fill.background()

    tb15 = s15.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(11.333), Inches(2.8))
    tf15 = tb15.text_frame
    p15_1 = tf15.paragraphs[0]
    p15_1.alignment = PP_ALIGN.CENTER
    p15_1.text = "Thank You"
    p15_1.font.size = Pt(44)
    p15_1.font.bold = True
    p15_1.font.color.rgb = WHITE
    p15_1.space_after = Pt(16)

    p15_2 = tf15.add_paragraph()
    p15_2.alignment = PP_ALIGN.CENTER
    p15_2.text = "Questions & Discussion"
    p15_2.font.size = Pt(22)
    p15_2.font.color.rgb = RGBColor(148, 210, 189)
    p15_2.space_after = Pt(24)

    p15_3 = tf15.add_paragraph()
    p15_3.alignment = PP_ALIGN.CENTER
    p15_3.text = "Repository: github.com/Rajubahardar/opgw-fault-detection"
    p15_3.font.size = Pt(14)
    p15_3.font.color.rgb = RGBColor(203, 213, 225)

    prs.save(str(out_pptx))


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    repo_root = out_dir.parent

    (out_dir / "ieee_references.md").write_text(IEEE_REFERENCES_MD.strip() + "\n", encoding="utf-8")
    (out_dir / "abbreviations_nomenclature.md").write_text(NOMENCLATURE_MD.strip() + "\n", encoding="utf-8")
    build_deck(repo_root, out_dir / "OPGW_Defense_Slides.pptx")

    print("Generated Sumit's deliverables in 06_presentation_and_refs/:")
    print("  1. ieee_references.md")
    print("  2. abbreviations_nomenclature.md")
    print("  3. OPGW_Defense_Slides.pptx (15 slides with embedded baseline, COMSOL & ML figures)")


if __name__ == "__main__":
    main()