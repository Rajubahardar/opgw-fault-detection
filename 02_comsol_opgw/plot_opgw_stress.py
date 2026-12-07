from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def load_comsol_parametric(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path, comment="%", header=None)
    # Remove any non-numeric header rows if present
    df = df.apply(pd.to_numeric, errors="coerce").dropna(how="all").reset_index(drop=True)
    if df.shape[1] == 3:
        # Long format: [I_fault (kA), Time (s), Value]
        df.columns = ["I_kA", "time_s", "val"]
        piv = df.pivot(index="time_s", columns="I_kA", values="val").sort_index()
        piv.columns = [f"{int(round(c))}kA" for c in piv.columns]
        return piv.reset_index()
    # Wide format: [Time (s), 5kA, 15kA, 25kA]
    df.columns = ["time_s", "5kA", "15kA", "25kA"][: df.shape[1]]
    return df


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    df_t = load_comsol_parametric(out_dir / "opgw_temp.csv")
    df_s = load_comsol_parametric(out_dir / "opgw_strain.csv")

    merged = pd.DataFrame({"time_s": df_t["time_s"]})
    for col in ["5kA", "15kA", "25kA"]:
        if col in df_t.columns:
            merged[f"T_max_{col}_C"] = df_t[col].round(3)
        if col in df_s.columns:
            merged[f"strain_{col}_ue"] = df_s[col].round(2)

    merged.to_csv(out_dir / "opgw_stress.csv", index=False)

    print("\n=== COMSOL OPGW 100 ms Fault Surge Summary ===")
    for col in ["5kA", "15kA", "25kA"]:
        t_peak = merged[f"T_max_{col}_C"].max()
        s_peak = merged[f"strain_{col}_ue"].max()
        print(f"  {col:>4s} -> Peak OPGW Temp: {t_peak:6.2f} °C | Peak Axial Fiber Strain: {s_peak:7.2f} ue")

    t_ms = merged["time_s"].values * 1000.0
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.5, 6.6), sharex=True)
    styles = [("5kA", "--", "5 kA Fault Surge"), ("15kA", "-.", "15 kA Fault Surge"), ("25kA", "-", "25 kA Fault Surge")]

    for col, st, lbl in styles:
        ax1.plot(t_ms, merged[f"T_max_{col}_C"], linestyle=st, linewidth=2.1, label=lbl)
        ax2.plot(t_ms, merged[f"strain_{col}_ue"], linestyle=st, linewidth=2.1, label=lbl)

    ax1.axhline(200.0, color="red", linestyle=":", linewidth=1.7, label="IEC 60794-4-1 Thermal Limit (200 °C)")
    ax1.set_ylabel("Peak OPGW Temperature (°C)")
    ax1.set_title("COMSOL OPGW Electro-Thermo-Mechanical Response (100 ms Fault Surges)")
    ax1.grid(True, alpha=0.35)
    ax1.legend(loc="upper left")

    ax2.set_xlabel("Fault Surge Duration (ms)")
    ax2.set_ylabel("Axial Optical-Fiber Strain ($\\mu\\varepsilon$)")
    ax2.grid(True, alpha=0.35)
    ax2.legend(loc="upper left")

    fig.tight_layout()
    fig_path = out_dir / "fig5_opgw_thermal_strain.png"
    fig.savefig(fig_path, dpi=300)
    print(f"Saved COMSOL defense figure to: {fig_path}")


if __name__ == "__main__":
    main()
