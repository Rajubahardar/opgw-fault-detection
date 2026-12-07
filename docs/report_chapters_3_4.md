**Project Team:** Raju Bahardar, Rabi Jayswal, Rajesh, Sumit Karki

# Final Project Report Draft — Chapters 3 & 4

## Chapter 3: System Architecture & Simulation Methodology

### 3.1 230 kV Distributed-Parameter Transmission Line Model
To accurately capture high-frequency electromagnetic traveling waves launched by transmission line faults, a three-phase **230 kV, 50 Hz, 100 km** overhead transmission system was modeled in MATLAB/Simulink (`01_simulink_data/OPGW_TW_Model.slx`) using Simscape Electrical Specialized Power Systems.

* **Grid Equivalents:** Two Yg-grounded three-phase sources represent the Sending Bus ($230\text{ kV}_{\text{LL,rms}}$, $\delta_S = 0^\circ$) and Receiving Bus ($230\text{ kV}_{\text{LL,rms}}$, $\delta_R = -10^\circ$), establishing realistic pre-fault active power transfer across the line.
* **Split Distributed-Parameter Line:** Because standard distributed-parameter line blocks do not provide a mid-span tap, the $100\text{ km}$ line is partitioned into two frequency-dependent Bergeron traveling-wave sections: `Line_Sec1` of variable length $x_{\text{km}}$ and `Line_Sec2` of length $(100 - x_{\text{km}})$, joined at a configurable `Three-Phase Fault` bus.
* **Sequence Line Constants ($50\text{ Hz}$):**
  * Positive-sequence: $R_1 = 0.01273\,\Omega/\text{km}$, $L_1 = 0.9337\text{ mH/km}$, $C_1 = 12.74\text{ nF/km}$
  * Zero-sequence: $R_0 = 0.38640\,\Omega/\text{km}$, $L_0 = 4.1264\text{ mH/km}$, $C_0 = 7.751\text{ nF/km}$
* **Discrete EMT Sampling:** Solved using `FixedStepDiscrete` at $T_s = 2\,\mu\text{s}$ ($f_s = 500\text{ kHz}$) over a $50\text{ ms}$ window ($25{,}001$ samples per channel), yielding a single-sample spatial quantization bound of $\Delta x = \frac{v T_s}{2} = 289.9\text{ m}$.

### 3.2 Two-End Traveling-Wave Fault Location Formulation
Using Clarke's modal transformation on three-phase sending- and receiving-end currents ($I_S, I_R$), the aerial $\alpha$-mode current is isolated to eliminate ground-return dispersion:

$$I_\alpha = \frac{2I_a - I_b - I_c}{3}$$

The theoretical aerial-mode propagation velocity is determined strictly by the line's positive-sequence inductance and capacitance:

$$v = \frac{1}{\sqrt{L_1 C_1}} = 289{,}942{,}317.97\text{ m/s} \quad (0.9665c)$$

When a fault occurs at distance $x$ from the sending end at inception time $t_0$, initial current surges arrive at the sending and receiving terminals at $t_1$ and $t_2$. Utilizing deterministic, low-jitter time synchronization over the OPGW optical fiber link, the fault distance is calculated as:

$$x = \frac{L + v(t_1 - t_2)}{2}$$

### 3.3 Automated 720-Case Parametric Fault Sweep
Using MATLAB's Parallel Computing Toolbox (`parsim` in `generate_dataset_parsim.m`), a comprehensive 720-scenario fault dataset was generated across four operating dimensions:
* **10 Fault Types:** Single-line-to-ground (`AG`, `BG`, `CG`), line-to-line (`AB`, `BC`, `CA`), double-line-to-ground (`ABG`, `BCG`, `CAG`), and three-phase (`ABC`).
* **6 Fault Distances:** $x \in \{10, 25, 40, 55, 70, 85\}\text{ km}$.
* **4 Fault Resistances:** $R_f \in \{0.1, 10, 50, 100\}\,\Omega$.
* **3 Fault Inception Angles:** $\theta \in \{0^\circ, 45^\circ, 90^\circ\}$ ($t_0 = 0.020 + \frac{\theta}{360 f_{\text{sys}}}\text{ s}$).

### 3.4 Classical Single-End Impedance Benchmark Methodology
To establish a quantitative baseline (`05_baseline_benchmark/single_end_baseline.py`), 1-cycle ($20\text{ ms}$) $50\text{ Hz}$ DFT phasors were extracted from sending-end voltages and currents before fault inception and $4\text{ ms}$ post-fault. Standard ANSI/IEEE fault-loop selection (with zero-sequence compensation $k_0 = \frac{Z_0 - Z_1}{3Z_1}$) was applied to evaluate:
1. **Simple Reactance Method:** $x_{\text{react}} = \frac{\text{Im}(V_{\text{loop}} / I_{\text{loop}})}{X'_1}$
2. **Takagi Superimposed-Current Method:** $x_{\text{takagi}} = \frac{\text{Im}(V_{\text{loop}} \cdot \Delta I_{\text{loop}}^*)}{\text{Im}(Z'_1 \cdot I_{\text{loop}} \cdot \Delta I_{\text{loop}}^*)}$

---

## Chapter 4: Simulation Results & Comparative Validation

### 4.1 Single-Case Traveling-Wave Physics Verification
For a benchmark Phase-A-to-ground (`AG`) fault at $x = 35.00\text{ km}$ ($R_f = 10\,\Omega$, $t_0 = 0.025000\text{ s}$ at $90^\circ$ voltage peak), wavefront arrivals were captured at $t_1 = 0.025120\text{ s}$ and $t_2 = 0.025224\text{ s}$, yielding an estimated location of **$34.923\text{ km}$**—an absolute error of **$77.0\text{ m}$** ($0.077\%$ of the $100\text{ km}$ line), well below a single $\approx 300\text{ m}$ tower span. *(See `docs/wavefront_verification_35km.png`.)*

### 4.2 720-Case Classical Single-End Impedance Degradation
Across all 720 fault cases, single-end phasor estimators suffer severe distance errors due to the **reactance effect** caused by remote-end load infeed through fault resistance $R_f$:

| Fault Resistance $R_f$ ($\Omega$) | Reactance Mean Error (km) | Reactance Median (km) | Reactance Max (km) | Takagi Mean Error (km) | Takagi Median (km) | Takagi Max (km) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0.1** | 2.835 | 1.857 | 11.890 | 2.729 | 1.646 | 11.464 |
| **10.0** | 5.702 | 4.293 | 15.770 | 2.306 | 1.659 | 11.951 |
| **50.0** | 19.842 | 13.366 | 48.072 | 10.233 | 4.265 | 42.602 |
| **100.0** | 31.369 | 26.095 | 71.102 | 16.352 | 6.266 | 64.301 |

#### Breakdown by Fault Category (720 Cases)

| Fault Category | Reactance Mean (km) | Reactance Max (km) | Takagi Mean (km) | Takagi Max (km) |
| :--- | :---: | :---: | :---: | :---: |
| **SLG (`AG`, `BG`, `CG`)** | 6.622 | 26.279 | 18.327 | 64.301 |
| **LL (`AB`, `BC`, `CA`)** | 18.533 | 71.102 | 3.467 | 20.109 |
| **DLG (`ABG`, `BCG`, `CAG`)** | 18.533 | 71.102 | 3.467 | 20.109 |
| **3-Phase (`ABC`)** | 18.308 | 71.102 | 3.268 | 20.099 |

#### Breakdown by True Fault Distance (720 Cases)

| True Distance (km) | Reactance Mean (km) | Reactance Max (km) | Takagi Mean (km) | Takagi Max (km) |
| :--- | :---: | :---: | :---: | :---: |
| **10.0** | 7.062 | 16.439 | 4.541 | 26.158 |
| **25.0** | 9.291 | 22.662 | 5.065 | 29.829 |
| **40.0** | 11.929 | 30.998 | 5.539 | 34.637 |
| **55.0** | 15.026 | 41.316 | 6.541 | 41.314 |
| **70.0** | 19.195 | 54.332 | 9.618 | 50.906 |
| **85.0** | 27.119 | 71.102 | 16.125 | 64.301 |

### 4.3 Integration Slots for Teammate Modules *(To Be Populated Upon PR Merge)*
* **Section 4.3.1 — Two-End DWT Traveling-Wave Accuracy (`03_tw_signal_processing/`):** Insert `fig3_tw_vs_impedance_rf.png` comparing sub-span traveling-wave accuracy against Takagi and Simple Reactance across $R_f = 0.1\text{–}100\,\Omega$.
* **Section 4.3.2 — ML Fault Classification & OPGW Timing Jitter (`04_ml_robustness/`):** Insert 10-class confusion matrix, SNR accuracy curve ($40\text{ dB} \to 15\text{ dB}$), and timing-jitter sensitivity ($\sigma_t = 0.2\text{–}5.0\,\mu\text{s}$).
* **Section 4.3.3 — OPGW Electro-Thermo-Mechanical Integrity (`02_comsol_opgw/`):** Insert peak core temperature $T_{\max}(t)$ and axial optical-fiber strain $\varepsilon(t)$ curves from COMSOL Multiphysics.
