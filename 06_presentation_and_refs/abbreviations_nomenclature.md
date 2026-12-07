# List of Abbreviations & Nomenclature (`06_presentation_and_refs/`)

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
| **FBG** | Fiber Bragg Grating ($1550\text{ nm}$ optical sensing wavelength) |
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
| **SNR** | Signal-to-Noise Ratio ($\text{dB}$) |
| **SS304** | AISI 304 Stainless Steel Central Optical Tube |
| **TW / TWFL** | Traveling Wave / Traveling-Wave Fault Location |
| **WBS** | Work Breakdown Structure |
| **WTC** | Wavelet Transform Coefficient |

---

## 2. Nomenclature (Symbols & SI Units)

| Symbol | Physical Quantity | Unit |
| :--- | :--- | :--- |
| $L$ | Total transmission line length ($100\text{ km}$) | $\text{km}$ (or $\text{m}$) |
| $x$ | Estimated fault distance from sending-end bus | $\text{km}$ (or $\text{m}$) |
| $v$ | Aerial-mode traveling-wave propagation velocity ($289{,}942.32\text{ m/s}$) | $\text{m/s}$ |
| $L_1, C_1$ | Positive-sequence line inductance and capacitance per unit length | $\text{H/m},\; \text{F/m}$ |
| $Z_1, Z_0$ | Positive-sequence and zero-sequence line impedances | $\Omega/\text{km}$ |
| $f_0$ | Nominal power system frequency ($50\text{ Hz}$) | $\text{Hz}$ |
| $f_s, T_s$ | Sampling frequency ($500\text{ kHz}$) and sampling interval ($2\,\mu\text{s}$) | $\text{Hz},\; \mu\text{s}$ |
| $t_1, t_2$ | Initial wavefront arrival timestamps at Sending and Receiving ends | $\text{s}$ (or $\mu\text{s}$) |
| $I_a, I_b, I_c$ | Three-phase instantaneous line currents | $\text{A}$ (or $\text{kA}$) |
| $I_\alpha, I_\beta, I_0$ | Clarke modal current components (aerial $\alpha, \beta$ and ground $0$) | $\text{A}$ |
| $V_S, I_S$ | Sending-end fundamental voltage and current phasors | $\text{V},\; \text{A}$ |
| $\Delta I_S$ | Superimposed (pure-fault) sending-end current phasor ($I_{S,\text{fault}} - I_{S,\text{pre}}$) | $\text{A}$ |
| $R_f$ | Fault path resistance ($0.1, 10, 50, 100\,\Omega$) | $\Omega$ |
| $\theta_f$ | Fault inception angle ($0^\circ, 45^\circ, 90^\circ$) | $\text{deg}$ ($^\circ$) |
| $\sigma_t$ | Synchronization timing jitter standard deviation | $\mu\text{s}$ (or $\text{ns}$) |
| $I_{\text{fault}}$ | RMS short-circuit surge current in OPGW ($5, 15, 25\text{ kA}$) | $\text{kA}$ |
| $\sigma_e(T)$ | Temperature-dependent electrical conductivity | $\text{S/m}$ |
| $k(T), c_p(T)$ | Temperature-dependent thermal conductivity and specific heat capacity | $\text{W/(m}\cdot\text{K)},\; \text{J/(kg}\cdot\text{K)}$ |
| $h_{\text{conv}}$ | Convective heat transfer coefficient ($15\text{ W/(m}^2\cdot\text{K)}$) | $\text{W/(m}^2\cdot\text{K)}$ |
| $T_{\max}, T_{\text{core}}$ | Peak outer conductor temperature and central optical fiber temperature | $^\circ\text{C}$ |
| $\sigma_{\text{eq}}, \sigma_y(T)$ | Von Mises equivalent stress and temperature-dependent yield strength | $\text{MPa}$ |
| $\varepsilon_z$ | Axial optical-fiber mechanical microstrain | $\mu\varepsilon$ |
| $\Delta\lambda_B$ | Reflected $1550\text{ nm}$ Fiber Bragg Grating wavelength shift | $\text{nm}$ (or $\text{pm}$) |
| $\alpha_{\text{opt}}$ | Optical fiber attenuation coefficient ($< 0.2\text{ dB/km}$ threshold) | $\text{dB/km}$ |
