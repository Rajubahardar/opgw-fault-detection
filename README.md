# OPGW-Based Transmission Line Fault Detection, Location & Multiphysics Integrity

A reproducible MATLAB/Simulink, Python, and COMSOL Multiphysics framework utilizing **Optical Ground Wire (OPGW)** telecommunication infrastructure for sub-tower-span two-end traveling-wave fault location, wavelet-based machine learning fault classification, classical impedance benchmarking, and coupled electro-thermo-mechanical cable survival analysis on a **230 kV, 50 Hz, 100 km** transmission line.

[![MATLAB](https://img.shields.io/badge/MATLAB-R2024b-0076A8?logo=mathworks&logoColor=white)](https://www.mathworks.com/products/matlab.html)
[![Simulink](https://img.shields.io/badge/Simulink-Specialized_Power_Systems-D95319?logo=mathworks&logoColor=white)](https://www.mathworks.com/products/simulink.html)
[![COMSOL](https://img.shields.io/badge/COMSOL_Multiphysics-6.4_ETM-1B4F72)](https://www.comsol.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Dataset](https://img.shields.io/badge/EMT_Dataset-720_Cases_(500_kHz)-2E7D32)](https://drive.google.com/file/d/17GiDjm6oHi0hy5-v87r6iFeI0iCvW-Mt/view?usp=sharing)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Open in MATLAB Online](https://img.shields.io/badge/Open_in-MATLAB_Online-orange?logo=mathworks)](https://matlab.mathworks.com/open/github/v1?repo=Rajubahardar/opgw-fault-detection)

---

## Executive Conclusion (In Plain English)

When a high-voltage transmission line suffers a short-circuit (such as a tree contact or insulator flashover), conventional single-end relays can miscalculate the fault location by **16 to 31 km**, forcing maintenance crews to patrol miles of rugged terrain while blackouts continue.

By utilizing the **Optical Ground Wire (OPGW)** fiber-optic cable already installed on 230 kV transmission towers, this project demonstrates three practical breakthroughs across **720 simulated fault scenarios**:
1. **Sub-Tower-Span Fault Location (`64.17 m` MAE):** Pinpoints **100%** of faults within a single `300 m` tower span?**>250? more accurate** than classical Takagi impedance relays under high-resistance (`100 ?`) faults?while AI classifies the exact fault type with **97.08% accuracy**.
2. **Elimination of GPS Clock Vulnerability:** Deterministic optical timing over OPGW fiber (`0.2 ?s` jitter) maintains `73.15 m` accuracy, whereas degraded GPS synchronization (`5.0 ?s` jitter) causes `818.52 m` multi-tower errors.
3. **Physical Cable Protection (`100 ms` vs. `500 ms` Clearing):** 3D coupled multiphysics simulation proves that clearing a severe `25 kA` fault within `100 ms` keeps the OPGW mechanically safe (`97.62 MPa < 155.6 MPa` yield limit) and the optical core cool (`20.0 ?C`), whereas a `500 ms` backup delay causes permanent aluminum yielding (`393.66 MPa`) before thermal alarms even trigger.

---

## Key Visual Results (3 Main Graphs)

### Graph 1 ? Pinpoint Accuracy: OPGW Traveling-Wave vs. Traditional Relays
> **What this shows:** As fault resistance increases (`0.1 ? ? 100 ?`), traditional single-end relays miss the fault by **16.35 km to 31.37 km**. Our two-end OPGW traveling-wave method (green line) stays completely flat at **64.17 m**?**>250? more accurate**.

![OPGW Traveling-Wave vs Classical Impedance](05_baseline_benchmark/figures/fig3_tw_vs_impedance_rf.png)

### Graph 2 ? Why the Fiber-Optic Cable Matters: Eliminating GPS Clock Drift
> **What this shows:** Degraded GPS timing (`1?5 ?s` jitter) pushes location error past **818 m** (missing multiple power towers), whereas deterministic timing over the OPGW optical fiber (`0.2 ?s` jitter) keeps **100% of faults inside a single 300 m tower span**.

![OPGW Optical Sync vs GPS Timing Jitter](04_ml_robustness/timing_jitter.png)

### Graph 3 ? Saving the Physical Cable: 100 ms vs. 500 ms Multiphysics Survival
> **What this shows:** During a severe `25 kA` short-circuit, clearing the fault within **100 ms (`0.1 s`)** keeps mechanical stress safely below the aluminum yield limit (`97.62 MPa < 155.6 MPa`). A **500 ms (`0.5 s`)** backup delay permanently yields the outer armor (`393.66 MPa`), while the inner glass fiber stays cool (`20.0 ?C`) throughout.

![COMSOL 6.4 OPGW Electro-Thermo-Mechanical Response](02_comsol_opgw/fig5_opgw_thermal_strain.png)

---

## System & Pipeline Architecture

```mermaid
flowchart TD
    SIM["? 230 kV, 50 Hz, 100 km Line<br/>OPGW_TW_Model.slx (500 kHz)"]
    SWEEP["?? 720-Case Parametric Sweep<br/>10 Faults ? 6 Dist ? 4 Rf ? 3 Angles"]
    PROC["?? Modal & Wavelet Extraction<br/>Clarke I? ? db4 DWT ? 1-Cycle DFT"]
    DB[("??? 720-Case EMT Dataset<br/>case_0001..0720.mat + metadata.csv")]
    HUB["?? OPGW Optical Fiber Link<br/>0.2 ?s Sync ? 6-Layer Cable"]

    B1["?? Two-End TW Locator<br/>64.17 m MAE ? 100% < 300 m"]
    B2["?? Impedance Baseline<br/>Takagi: 16.35 km @ 100 ?"]
    B3["?? AI Fault Classifier<br/>Random Forest: 97.08% Acc"]
    B4["?? COMSOL 6.4 ETM<br/>100 ms SAFE vs 500 ms Yield"]

    SIM --> SWEEP
    SWEEP --> PROC
    PROC --> DB
    DB --> HUB
    HUB --> B1
    HUB --> B2
    HUB --> B3
    HUB --> B4

    style SIM fill:#2b1a08,stroke:#f59e0b,stroke-width:2px,color:#fef3c7
    style SWEEP fill:#2b1a08,stroke:#f59e0b,stroke-width:2px,color:#fef3c7
    style PROC fill:#2b1a08,stroke:#f59e0b,stroke-width:2px,color:#fef3c7
    style DB fill:#1e1633,stroke:#8b5cf6,stroke-width:2px,color:#ede9fe
    style HUB fill:#082f36,stroke:#06b6d4,stroke-width:2px,color:#cffafe
    style B1 fill:#082f36,stroke:#06b6d4,stroke-width:2px,color:#cffafe
    style B2 fill:#082f36,stroke:#06b6d4,stroke-width:2px,color:#cffafe
    style B3 fill:#082f36,stroke:#06b6d4,stroke-width:2px,color:#cffafe
    style B4 fill:#082f36,stroke:#06b6d4,stroke-width:2px,color:#cffafe
    linkStyle default stroke:#9ca3af,stroke-width:1.5px
```

---

## Key Features

- **High-Frequency EMT Simulink Model (`01_simulink_data/OPGW_TW_Model.slx`):** Three-phase 230 kV, 50 Hz, 100 km split distributed-parameter Bergeron line sampled at **500 kHz** (`Ts = 2 ?s`), verified at **289,942,317.97 m/s** (`0.9665c`) aerial-mode wave velocity and automated via `parsim` across **720 fault cases** (`10 fault types ? 6 distances ? 4 fault resistances ? 3 inception angles`).
- **Two-End Traveling-Wave Fault Location (`03_tw_signal_processing/`):** Clarke modal decoupling (`I_alpha`) paired with `db4` Discrete Wavelet Transform (DWT) wavefront arrival detection, achieving **64.17 m Mean Absolute Error** across all 720 cases (**100.0%** located within a single 300 m transmission tower span).
- **Classical Single-End Impedance Benchmark (`05_baseline_benchmark/`):** Full 720-case evaluation of Simple Reactance and Takagi phasor algorithms across `Rf = 0.1, 10, 50, 100 ?`, proving **>250? accuracy improvement** by OPGW traveling-wave protection at `Rf = 100 ?`.
- **AI Fault Classification & Sync Robustness (`04_ml_robustness/`):** 10-class Random Forest (**97.08% accuracy**, Macro-F1 = 0.9705) and RBF-SVM (**81.81% accuracy**) classifiers benchmarked across AWGN noise (`40?15 dB` SNR) and OPGW optical vs. degraded GPS timing jitter (`0.0?5.0 ?s`).
- **6-Layer OPGW Multiphysics Integrity (`02_comsol_opgw/`):** Bidirectional COMSOL 6.4 Electro-Thermo-Mechanical (`mf -> ht -> solid`) transient analysis under `5?25 kA` fault surges (`100 ms` primary vs. `500 ms` backup clearing), quantifying temperature-dependent aluminum yield failure (`393.66 MPa > 115.2 MPa`) and 1550 nm FBG fiber strain response.
- **Complete Thesis & Defense Suite (`06_presentation_and_refs/` & `docs/`):** Strict IEEE bibliography, nomenclature, 15-slide defense presentation (`OPGW_Defense_Slides.pptx`), and technical study report (`OPGW_Technical_Study_Report.docx`).

---

## Engineering Benchmark Results

### 1. System & Pipeline Summary (720 Fault Scenarios)

| Metric | Value |
| :--- | :--- |
| **Transmission Line Base** | 230 kV, 50 Hz, 100 km (`R1 = 0.01273 ?/km`, `L1 = 0.9337 mH/km`, `C1 = 12.74 nF/km`) |
| **EMT Sampling & Velocity** | `fs = 500 kHz` (`Ts = 2 ?s`) \| `v = 289,942,317.97 m/s` (`0.9665c`) |
| **Dataset Coverage** | 720 cases: 10 fault types (`AG?ABC`) ? 6 distances (`10?85 km`) ? 4 `Rf` (`0.1?100 ?`) ? 3 angles (`0?, 45?, 90?`) |
| **Two-End OPGW TW Error** | **64.17 m MAE** \| **147.98 m P95** \| **100.0%** within 300 m tower span (`?_t = 0 ?s`) |
| **10-Class Fault Classification** | **Random Forest: 97.08%** (Macro-F1: 0.9705) \| **RBF-SVM: 81.81%** (Macro-F1: 0.8169) |

### 2. Fault Location Error vs. Fault Resistance (`Rf = 0.1 ? ? 100 ?`, All 720 Cases)

| Fault Resistance (`Rf`) | Simple Reactance Mean Error | Takagi Method Mean Error | Two-End OPGW TW MAE | Gain vs. Takagi |
| :--- | :---: | :---: | :---: | :---: |
| **0.1 ?** | 2.835 km | 2.729 km | **0.064 km (64.2 m)** | **42.5?** |
| **10 ?** | 5.914 km | 4.182 km | **0.064 km (64.2 m)** | **65.1?** |
| **50 ?** | 17.428 km | 9.841 km | **0.064 km (64.2 m)** | **153.3?** |
| **100 ?** | 31.369 km (Max: 71.10 km) | 16.352 km (Max: 64.30 km) | **0.064 km (64.2 m)** | **254.8?** |

### 3. Synchronization Timing Jitter Sweep (OPGW Optical Sync vs. Degraded GPS, 720 ? 200 Runs)

| Sync Jitter (`?_t`) | Sync Regime | Location MAE | P95 Error | Within 300 m Span | Protection Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **0.0 ?s** | Ideal Reference | 64.17 m | 147.98 m | **100.00%** | OPTIMAL |
| **0.2 ?s** | **OPGW Optical Fiber Sync** | **73.15 m** | **172.79 m** | **100.00%** | **SUB-SPAN LOCK** |
| **0.5 ?s** | Precision IEEE 1588 PTP | 104.21 m | 253.36 m | 98.03% | WITHIN 1 SPAN |
| **1.0 ?s** | Standard GPS Clock | 175.51 m | 431.18 m | 82.79% | DEGRADED |
| **2.0 ?s** | Drifting GPS Receiver | 332.77 m | 819.82 m | 52.82% | MULTI-SPAN ERROR |
| **5.0 ?s** | Loss of GPS Lock | 818.52 m | 2,011.67 m | 22.97% | UNRELIABLE |

### 4. COMSOL 6.4 Coupled OPGW Electro-Thermo-Mechanical Fault Surge Summary

| Clearing Window | Fault Current (`I_rms`) | Outer Al Peak Temp | Fiber Core Temp | Peak von Mises Stress | Al Yield Limit `Sy(T)` | Axial Fiber Strain | 1550 nm FBG Shift | Integrity Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **100 ms (Primary)** | 5 kA | 21.09 ?C | 20.00 ?C | 3.74 MPa | 165.0 MPa | 9.9 ?? | 0.012 nm | **SAFE** |
| **100 ms (Primary)** | 15 kA | 30.02 ?C | 20.00 ?C | 34.27 MPa | 163.0 MPa | 91.1 ?? | 0.109 nm | **SAFE** |
| **100 ms (Primary)** | 25 kA | 48.57 ?C | 20.00 ?C | 97.62 MPa | 155.6 MPa | 260.2 ?? | 0.312 nm | **SAFE** |
| **500 ms (Backup)** | 5 kA | 24.24 ?C | 20.00 ?C | 13.05 MPa | 165.0 MPa | 51.8 ?? | 0.062 nm | **SAFE** |
| **500 ms (Backup)** | 15 kA | 60.82 ?C | 19.98 ?C | 125.15 MPa | 150.7 MPa | 497.9 ?? | 0.597 nm | **SAFE** |
| **500 ms (Backup)** | 25 kA | 149.42 ?C | 19.95 ?C | **393.66 MPa** | **115.2 MPa** | 1,572.2 ?? | 1.886 nm | **FAILURE (YIELD)** |


---

## Supporting Robustness & Diagnostic Plots

### Supporting Plot A ? Classical Impedance Error Degradation Breakdown
![Classical Impedance Degradation](05_baseline_benchmark/baseline_rf_degradation.png)

### Supporting Plot B ? AI Fault Classification Robustness Across AWGN Noise (40?15 dB SNR)
![AWGN Noise Performance](04_ml_robustness/noise_performance.png)

---

## Repository Structure & Team Ownership (`CODEOWNERS`)

```text
opgw-fault-detection/
??? 01_simulink_data/          # @Rajubahardar  ? 230 kV Simulink EMT model & 720-case parsim sweep
?   ??? OPGW_TW_Model.slx
?   ??? verify_and_sample.m
?   ??? generate_dataset_parsim.m
??? 02_comsol_opgw/            # @Rajubahardar  ? COMSOL 6.4 6-layer OPGW ETM scripts, CSVs & Fig. 5
??? 03_tw_signal_processing/   # @RabiJayswal   ? Clarke modal transform, db4 DWT & two-end TW locator
??? 04_ml_robustness/          # @Rajesh1318    ? RF/SVM 10-class fault classifier, AWGN & jitter sweeps
??? 05_baseline_benchmark/     # @Rajubahardar  ? 720-case Reactance & Takagi impedance benchmarks
??? 06_presentation_and_refs/  # @sumitkarki-ee ? IEEE references, nomenclature, report & defense deck
??? data_sample/               # @Rajubahardar  ? Tracked 10-case prototype .mat dataset & metadata.csv
??? docs/                      # @Rajubahardar  ? Execution plan & verification documentation
??? .github/CODEOWNERS         # Automated module code ownership rules
??? LICENSE                    # MIT License
??? README.md                  # Project overview, benchmarks & quick start
??? requirements.txt           # Python scientific & ML dependencies
```

### Team Contributions

| Module | Lead Contributor | GitHub | Scope |
| :--- | :--- | :--- | :--- |
| **EMT Simulation, Dataset, Impedance Baseline & COMSOL ETM** | Raju Bahardar | [@Rajubahardar](https://github.com/Rajubahardar) | `01_simulink_data/`, `02_comsol_opgw/`, `05_baseline_benchmark/`, `data_sample/`, `docs/` |
| **Traveling-Wave Signal Processing** | Rabi Jayswal | [@RabiJayswal](https://github.com/RabiJayswal) | `03_tw_signal_processing/` |
| **ML Classification & Sync Robustness** | Rajesh | [@Rajesh1318](https://github.com/Rajesh1318) | `04_ml_robustness/` |
| **IEEE Bibliography, Nomenclature & Defense Slides** | Sumit Karki | [@sumitkarki-ee](https://github.com/sumitkarki-ee) | `06_presentation_and_refs/` |

---

## Requirements

- **MATLAB R2024b** (or compatible release) with **Simulink**, **Simscape Electrical (Specialized Power Systems)**, and **Parallel Computing Toolbox**
- **COMSOL Multiphysics 6.4** (AC/DC, Heat Transfer, and Structural Mechanics modules)
- **Python 3.10+** (`numpy`, `scipy`, `pandas`, `PyWavelets`, `scikit-learn`, `matplotlib`, `python-pptx`)

---

## Quick Start

```bash
git clone https://github.com/Rajubahardar/opgw-fault-detection.git
cd opgw-fault-detection
pip install -r requirements.txt
```

1. **Download the Full 720-Case Simulink Dataset (`1.6 GB`):**
   - Download **[OPGW_720_Dataset.zip](https://drive.google.com/file/d/17GiDjm6oHi0hy5-v87r6iFeI0iCvW-Mt/view?usp=sharing)** and extract it into the repository root so `dataset_out/` sits alongside `data_sample/` (already ignored in `.gitignore`).
2. **Run MATLAB EMT Verification or Full Sweep:**
   - Open `01_simulink_data/verify_and_sample.m` in MATLAB to verify the `35 km` traveling-wave arrival physics (`77.0 m` error), or run `generate_dataset_parsim.m` to regenerate all 720 cases.
3. **Reproduce Python Benchmarks, Figures & Defense Deck:**
   ```bash
   python 05_baseline_benchmark/single_end_baseline.py
   python 05_baseline_benchmark/build_defense_figures.py
   python 02_comsol_opgw/plot_opgw_stress.py
   python 06_presentation_and_refs/build_sumit_deliverables.py
   ```

---

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Raju Bahardar, Rabi Jayswal, Rajesh, and Sumit Karki.
