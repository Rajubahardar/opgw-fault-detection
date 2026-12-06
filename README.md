# OPGW-Based Transmission Line Fault Detection & Location

A hybrid protection and diagnostics framework utilizing **Optical Ground Wire (OPGW)** telecommunication infrastructure for ultra-high-speed, two-end traveling-wave fault location, wavelet-based machine learning fault classification, and electro-thermo-mechanical cable stress analysis on a **230 kV, 50 Hz, 100 km** transmission line.

---

## 1. Repository Architecture & Ownership (`CODEOWNERS`)

| Directory | Owner | WBS Scope | Core Deliverables |
| :--- | :--- | :--- | :--- |
| `01_simulink_data/` | `@Rajubahardar` | WBS 2.1, 2.2 | `OPGW_TW_Model.slx` (500 kHz discrete EMT model), `verify_and_sample.m`, `generate_dataset_parsim.m` |
| `02_comsol_opgw/` | `@karkisumit2580legend-code` | WBS 2.3 | Coupled COMSOL Multiphysics (`mf` -> `ht` -> `solid`) OPGW core temperature & fiber strain profiles |
| `03_tw_signal_processing/` | `@RabiJayswal` | WBS 3.1, 3.2 | Clarke modal transform, `db4` DWT wavefront arrival detection ($t_1, t_2$), two-end fault locator |
| `04_ml_robustness/` | `@Rajesh1318` | WBS 3.3, 4.2 | Random Forest & RBF-SVM 10-class fault classifiers, AWGN SNR sweep, OPGW/GPS timing jitter sweep |
| `05_baseline_benchmark/` | `@Rajubahardar` | WBS 4.1, 4.3 | 720-case Single-End Reactance & Takagi impedance benchmarks and defense comparison plots |
| `data_sample/` | `@Rajubahardar` | WBS 2.1 | Tracked 10-case prototype `.mat` dataset + `metadata.csv` for immediate pipeline testing |
| `docs/` | `@Rajubahardar` | WBS 1.2 | Verification figures and final report drafts |

---

## 2. Quick Setup & Full 720-Case Dataset

1. **Install Python Dependencies:**

       pip install -r requirements.txt

2. **Download the Full 720-Case Simulink Dataset (`dataset_out/`):**
   * Download **`OPGW_720_Dataset.zip`** (1.6 GB): [Google Drive Link](https://drive.google.com/file/d/17GiDjm6oHi0hy5-v87r6iFeI0iCvW-Mt/view?usp=sharing)
   * Extract the archive directly into the repository root so `dataset_out/` sits alongside `data_sample/` (`dataset_out/` is ignored in `.gitignore`).

3. **Run the Classical Impedance Baseline Benchmark:**

       python 05_baseline_benchmark/single_end_baseline.py
       python 05_baseline_benchmark/build_defense_figures.py

---

## 3. Key Benchmark Highlights (720 Fault Scenarios)

* **Theoretical Aerial-Mode Wave Velocity:** $v = 1/\sqrt{L_1 C_1} = 289{,}942{,}317.97\text{ m/s}$ ($0.9665c$).
* **Single-Case Two-End Traveling-Wave Verification ($35.00\text{ km}$, $R_f = 10\,\Omega$):** Estimated $34.923\text{ km}$ (**$77.0\text{ m}$ error**, well within one $\approx 300\text{ m}$ transmission tower span).
* **Classical Single-End Impedance Degradation ($R_f = 0.1\,\Omega \to 100\,\Omega$):**
  * **Simple Reactance:** Mean error grows from **$2.835\text{ km}$** to **$31.369\text{ km}$** ($71.102\text{ km}$ max).
  * **Takagi Method:** Mean error grows from **$2.729\text{ km}$** to **$16.352\text{ km}$** ($64.301\text{ km}$ max).
