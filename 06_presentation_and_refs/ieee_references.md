# IEEE Bibliography & Literature Mapping (`06_presentation_and_refs/`)

**Track Owner:** Sumit Karki (`@karkisumit2580legend-code`)  
**Citation Standard:** IEEE Reference Style (for IOE Pulchowk BE Major Project Thesis & Defense)

---

## 1. Complete IEEE Reference List

1. **[1]** F. H. Magnago and A. Abur, "Fault location using wavelets," *IEEE Trans. Power Del.*, vol. 13, no. 4, pp. 1475–1480, Oct. 1998.  
   * **Key Takeaway:** Establishes Clarke modal decoupling ($I_\alpha$) and `db4` Discrete Wavelet Transform (DWT) Detail Level-1 ($d_1$) coefficient peaks for pinpointing initial wavefront arrival times ($t_1, t_2$).

2. **[2]** A. Elhaffar, "Power transmission line fault location based on current traveling waves," Ph.D. dissertation, Dept. Elect. Eng., Helsinki Univ. Technol. (Aalto Univ.), Espoo, Finland, 2008.  
   * **Key Takeaway:** Proves current traveling waves ($I_S, I_R$) outperform voltage waves due to capacitive voltage transformer (CVT) bandwidth limits, validates distributed-parameter Bergeron line modeling, and formulates squared detail-coefficient ($WTC^2$) detection for Type-D double-ended fault location.

3. **[3]** E. O. Schweitzer, III, A. Guzmán, M. V. Mynam, V. Skendzic, B. Kasztenny, and S. Marx, "Locating faults by the traveling waves they launch," in *Proc. 67th Annu. Conf. Protective Relay Engineers (CPRE)*, College Station, TX, USA, Mar./Apr. 2014, pp. 95–110.  
   * **Key Takeaway:** Provides the double-ended traveling-wave location law $x = \frac{L + v(t_1 - t_2)}{2}$, aerial wave speed $v = 1/\sqrt{L_1 C_1}$, zero-crossing ($0^\circ$) weak-wavefront analysis, and timing jitter sensitivity ($\approx 150\text{–}300\text{ m}$ location shift per $1\,\mu\text{s}$ synchronization error).

4. **[4]** B. Shrestha and S. Mutha, "Transmission line parameter estimation using traveling-wave fault location data," Schweitzer Engineering Laboratories (SEL), Pullman, WA, USA, Tech. Paper, 2022.  
   * **Key Takeaway:** Benchmarks practical two-end traveling-wave fault location accuracy within one tower span ($\approx 300\text{ m}$) and relates sequence impedance ($Z_1, Z_0$) to propagation velocity.

5. **[5]** T. Takagi, Y. Yamakoshi, M. Yamaura, R. Kondow, and T. Matsushima, "Development of a new type fault locator using the one-terminal voltage and current data," *IEEE Trans. Power App. Syst.*, vol. PAS-101, no. 8, pp. 2892–2898, Aug. 1982.  
   * **Key Takeaway:** Formulates the classical single-ended impedance fault locator $x = \frac{\text{Im}(V_S \cdot \Delta I_S^*)}{\text{Im}(Z_1 I_S \cdot \Delta I_S^*)}$ using superimposed pure-fault current $\Delta I_S$, and demonstrates how ground fault current diverts into overhead ground wires (OPGW) before draining through tower-footing resistances.

6. **[6]** P. K. Dash, S. R. Samantaray, and G. Panda, "Fault classification and section identification of an advanced series-compensated transmission line using support vector machine," *IEEE Trans. Power Del.*, vol. 22, no. 1, pp. 67–73, Jan. 2007.  
   * **Key Takeaway:** Demonstrates multi-resolution DWT sub-band energy feature extraction across modal and phase currents for 10-class fault classification (`AG` through `ABC`) using Radial Basis Function Support Vector Machines (RBF-SVM).

7. **[7]** K. M. Silva, B. A. Souza, and N. S. D. Brito, "Fault detection and classification in transmission lines based on wavelet transform and ANN," *IEEE Trans. Power Del.*, vol. 21, no. 4, pp. 2058–2063, Oct. 2006.  
   * **Key Takeaway:** Establishes short post-fault sampling windows ($2\text{–}5\text{ ms}$) and ground-to-aerial modal energy ratios ($E_0 / E_\alpha$) to reliably separate grounded (`AG`, `ABG`) from ungrounded (`AB`, `ABC`) faults across varying inception angles.

8. **[8]** M. Turanlı and M. Yakut, "Classification of faults in power system transmission lines using deep learning methods with real, synthetic, and public datasets," *Appl. Sci.*, vol. 14, 2024.  
   * **Key Takeaway:** Defines rigorous synthetic Simulink dataset design across all 10 fault classes, stratified cross-validation without data leakage, and Additive White Gaussian Noise (AWGN) robustness benchmarking ($15\text{–}40\text{ dB}$ SNR).

9. **[9]** I. Jurado-Pérez *et al.*, "Coupled electro-thermo-mechanical model for damage prediction in OPGW cables under short-circuit and lightning stresses," *Eng*, vol. 7, no. 8, Art. no. 372, 2026.  
   * **Key Takeaway:** Models a 6-layer $\varnothing 20\text{ mm}$ OPGW cross-section in COMSOL Multiphysics (`mf` $\to$ `ht` $\to$ `solid`) with temperature-dependent $\sigma_e(T), k(T), c_p(T)$, Lorentz pinch forces ($\mathbf{J}\times\mathbf{B}$), combined thermal/yield-stress failure criteria ($T > T_{\text{crit}}$ or $\sigma_{\text{eq}} > \sigma_y(T)$), and $1550\text{ nm}$ FBG strain/temperature sensitivity.

10. **[10]** M. Ashfaq *et al.*, "Comprehensive analysis of temperature distribution in OPGW cable considering ramifications of short-circuit current," *Sci. Rep.*, vol. 15, Art. no. 21949, 2025.  
    * **Key Takeaway:** Proves outer-Aluminum / inner-ACS hybrid armor reduces skin-effect heating, models non-adiabatic natural convection ($h \approx 10\text{–}15\text{ W/(m}^2\cdot\text{K)}$) and delayed thermal diffusion into the central silica fiber, and verifies optical attenuation remains below the $0.2\text{ dB/km}$ high-speed telemetry limit.

---

## 2. Literature-to-Implementation Matrix

| Ref | Project Module | Exact Equation / Parameter Adopted in Our Project |
| :--- | :--- | :--- |
| **[1], [2]** | `03_tw_signal_processing/` | Clarke aerial current $I_\alpha = \frac{1}{3}(2I_a - I_b - I_c)$; 4-level `db4` DWT; $WTC^2$ arrival picking |
| **[3], [4]** | `01_simulink_data/`, `03_tw_signal_processing/` | $x = \frac{L + v(t_1 - t_2)}{2}$; $v = 1/\sqrt{L_1 C_1} = 289{,}942.32\text{ m/s}$; $300\text{ m}$ tower-span target |
| **[5]** | `05_baseline_benchmark/` | Single-end Takagi benchmark across 720 cases ($R_f = 0.1\text{–}100\,\Omega$) & OPGW fault-current diversion |
| **[6], [7], [8]** | `04_ml_robustness/` | 720-case synthetic matrix (10 classes); DWT sub-band energy/entropy + RF & RBF-SVM; AWGN & jitter sweeps |
| **[9], [10]** | `02_comsol_opgw/` | 6-layer $\varnothing 20\text{ mm}$ COMSOL 6.4 ETM model ($5\text{–}25\text{ kA}$, $500\text{ ms}$); $\sigma_{\text{eq}}$ vs. $\sigma_y(T)$; IEC $200^\circ\text{C}$ & $0.2\text{ dB/km}$ checks |
