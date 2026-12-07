"""
OPGW Coupled Electro-Thermo-Mechanical (ETM) Post-Processor (WBS 2.3)
Aligned with:
  - Jurado-Perez et al. (2026), MDPI Eng 7, 372 (Combined Failure Criterion, FBG shift)
  - Ashfaq et al. (2025), Nature Sci. Rep. 15:21949 (Optical fiber attenuation Eq. 5)
  - IEC 60794-4-1 / IEEE 1138 OPGW thermal limits
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def load_comsol_parametric(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, comment="%", header=None)
    df = df.apply(pd.to_numeric, errors="coerce").dropna(how="all").reset_index(drop=True)
    if df.shape[1] == 3:
        df.columns = ["I_kA", "time_s", "val"]
        # COMSOL exports I_fault in SI (A) -> convert to kA if > 500
        if df["I_kA"].max() > 500:
            df["I_kA"] = df["I_kA"] / 1000.0
        piv = df.pivot(index="time_s", columns="I_kA", values="val").sort_index()
        piv.columns = [f"{int(round(c))}kA" for c in piv.columns]
        return piv.reset_index()
    df.columns = ["time_s", "5kA", "15kA", "25kA"][: df.shape[1]]
    return df


def al_yield_strength_mpa(T_C: np.ndarray) -> np.ndarray:
    """AA 1350-H19 temperature-dependent yield strength (Jurado-Perez et al. 2026 Fig. 22)."""
    # 165 MPa at 25 degC -> ~75 MPa at 250 degC -> ~50 MPa at 300 degC
    return np.clip(165.0 - 0.40 * np.maximum(0.0, T_C - 25.0), 40.0, 165.0)


def fbg_wavelength_shift_nm(strain_ue: np.ndarray, dT_C: np.ndarray) -> np.ndarray:
    """1550 nm FBG Bragg shift: 1.2 pm/ue (strain) + 14 pm/degC (thermal, Jurado-Perez 2026)."""
    return (1.2e-3 * strain_ue) + (14.0e-3 * dT_C)


def ashfaq_attenuation_db_km(T_C: np.ndarray) -> np.ndarray:
    """Temperature-dependent optical attenuation indicator (Ashfaq et al. 2025 Fig. 3, 20-100+ degC)."""
    # Baseline 0.145 dB/km at 20 degC, rising via OH-ion Boltzmann absorption (~0.0012 dB/km/degC)
    T_K = T_C + 273.15
    base = 0.145
    return base + 0.085 * (np.exp(-606.0 / T_K) - np.exp(-606.0 / 293.15)) / (
        np.exp(-606.0 / 373.15) - np.exp(-606.0 / 293.15)
    )


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    df_tal = load_comsol_parametric(out_dir / "opgw_temp_outer.csv")
    df_tcore = load_comsol_parametric(out_dir / "opgw_temp_core.csv")
    df_str = load_comsol_parametric(out_dir / "opgw_strain.csv")
    df_vm = load_comsol_parametric(out_dir / "opgw_stress_vm.csv")

    merged = pd.DataFrame({"time_s": df_tal["time_s"]})
    for col in ["5kA", "15kA", "25kA"]:
        merged[f"T_Al_{col}_C"] = df_tal[col].round(3)
        merged[f"T_Core_{col}_C"] = df_tcore[col].round(3)
        merged[f"strain_{col}_ue"] = df_str[col].round(2)
        merged[f"vm_{col}_MPa"] = df_vm[col].round(2)

    merged.to_csv(out_dir / "opgw_etm_timeseries.csv", index=False)

    # Summary table at Primary Clearing (100 ms) and Backup Clearing (500 ms)
    rows = []
    print("\n=== COMSOL 6-Layer ETM OPGW Summary (50 Hz, OD 20 mm Hybrid Al/ACS) ===")
    for t_target, label in [(0.10, "100 ms (Primary)"), (0.50, "500 ms (Backup)")]:
        idx = int((merged["time_s"] - t_target).abs().idxmin())
        print(f"\n--- {label} ---")
        for col in ["5kA", "15kA", "25kA"]:
            t_al = float(merged.loc[idx, f"T_Al_{col}_C"])
            t_core = float(merged.loc[idx, f"T_Core_{col}_C"])
            eps = float(merged.loc[idx, f"strain_{col}_ue"])
            vm = float(merged.loc[idx, f"vm_{col}_MPa"])
            sy = float(al_yield_strength_mpa(np.array([t_al]))[0])
            dlam = float(fbg_wavelength_shift_nm(np.array([eps]), np.array([t_core - 20.0]))[0])
            attn = float(ashfaq_attenuation_db_km(np.array([t_core]))[0])
            status = "FAILURE" if (t_al > 300.0 or vm > sy) else ("REVERSIBLE_WARN" if t_al > 200.0 else "SAFE")
            print(
                f"  {col:>4s} | T_Al: {t_al:6.2f} °C | T_Core: {t_core:5.2f} °C | "
                f"VM: {vm:6.2f} MPa (Sy={sy:5.1f}) | Strain: {eps:7.1f} ue | "
                f"FBG dLambda: {dlam:5.3f} nm | Attn: {attn:5.3f} dB/km | [{status}]"
            )
            rows.append({
                "duration_ms": int(t_target * 1000),
                "I_fault": col,
                "T_Al_C": round(t_al, 2),
                "T_Core_C": round(t_core, 2),
                "Delta_T_radial_C": round(t_al - t_core, 2),
                "vonMises_MPa": round(vm, 2),
                "Al_Yield_Sy_MPa": round(sy, 1),
                "Fiber_Strain_ue": round(eps, 1),
                "FBG_Shift_nm": round(dlam, 3),
                "Attenuation_dB_km": round(attn, 3),
                "Combined_Status": status,
            })

    pd.DataFrame(rows).to_csv(out_dir / "opgw_summary_metrics.csv", index=False)

    # 3-Panel Publication-Quality Defense Figure 5
    t_ms = merged["time_s"].values * 1000.0
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(9.0, 9.6), sharex=True)
    colors = {"5kA": "#1f77b4", "15kA": "#ff7f0e", "25kA": "#d62728"}
    styles = {"5kA": "--", "15kA": "-.", "25kA": "-"}

    for col in ["5kA", "15kA", "25kA"]:
        c, st = colors[col], styles[col]
        ax1.plot(t_ms, merged[f"T_Al_{col}_C"], color=c, linestyle=st, linewidth=2.1, label=f"{col} Outer Al (Layer 6)")
        ax2.plot(t_ms, merged[f"vm_{col}_MPa"], color=c, linestyle=st, linewidth=2.1, label=f"{col} Peak von Mises Stress")
        ax3.plot(t_ms, merged[f"strain_{col}_ue"], color=c, linestyle=st, linewidth=2.1, label=f"{col} Axial Fiber Strain")

    # Show 25 kA core temperature to highlight radial thermal gradient (Jurado-Perez 2026 & Ashfaq 2025)
    ax1.plot(t_ms, merged["T_Core_25kA_C"], color="#2ca02c", linestyle=":", linewidth=2.2, label="25 kA Optical Core (Layer 1)")
    ax1.axhline(200.0, color="darkorange", linestyle="--", linewidth=1.4, label="IEC 60794-4-1 Incipient Limit (200 °C)")
    ax1.axhline(300.0, color="crimson", linestyle=":", linewidth=1.5, label="AA 1350-H19 Softening Threshold (300 °C)")
    ax1.axvline(100.0, color="gray", linestyle="--", alpha=0.65, linewidth=1.2)
    ax1.text(104, ax1.get_ylim()[1] * 0.88 if ax1.get_ylim()[1] > 220 else 210, "Primary Relay Clearing\n(100 ms / 5 cycles)", fontsize=8.5, color="dimgray")
    ax1.set_ylabel("Temperature (°C)")
    ax1.set_title("COMSOL 6-Layer OPGW Coupled Electro-Thermo-Mechanical Response (50 Hz, 0–500 ms)")
    ax1.grid(True, alpha=0.35)
    ax1.legend(loc="upper left", fontsize=8.2, ncol=2)

    # Panel 2: Combined Mechanical Failure Criterion vs. AA 1350-H19 Yield Strength Sy(T)
    sy_25 = al_yield_strength_mpa(merged["T_Al_25kA_C"].values)
    ax2.plot(t_ms, sy_25, color="black", linestyle=":", linewidth=2.0, label="AA 1350-H19 Yield Strength $\\sigma_y(T)$ at 25 kA")
    ax2.axvline(100.0, color="gray", linestyle="--", alpha=0.65, linewidth=1.2)
    ax2.set_ylabel("von Mises Stress (MPa)")
    ax2.grid(True, alpha=0.35)
    ax2.legend(loc="upper left", fontsize=8.5)

    # Panel 3: Axial Fiber Microstrain + FBG Wavelength Shift Twin Axis
    ax3.axvline(100.0, color="gray", linestyle="--", alpha=0.65, linewidth=1.2)
    ax3.set_xlabel("Short-Circuit Fault Duration (ms)")
    ax3.set_ylabel("Axial Fiber Strain ($\\mu\\varepsilon$)")
    ax3.grid(True, alpha=0.35)
    ax3.legend(loc="upper left", fontsize=8.5)

    ax3_r = ax3.twinx()
    ymin, ymax = ax3.get_ylim()
    ax3_r.set_ylim(ymin * 1.2e-3, ymax * 1.2e-3)
    ax3_r.set_ylabel("Strain-Induced FBG Shift $\\Delta\\lambda_B$ (nm)")

    fig.tight_layout()
    fig_path = out_dir / "fig5_opgw_thermal_strain.png"
    fig.savefig(fig_path, dpi=300)
    print(f"\nSaved publication-grade Defense Figure 5 to: {fig_path}")


if __name__ == "__main__":
    main()
