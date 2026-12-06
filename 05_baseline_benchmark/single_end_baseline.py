"""
Classical Single-End Impedance Fault Location Baseline (WBS 4.1)
Evaluates Simple Reactance and Takagi methods across all 720 OPGW Simulink cases
using 1-cycle (20 ms) 50 Hz DFT phasors from Sending-end V_S and I_S.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import scipy.io as sio
import matplotlib.pyplot as plt

# -------------------------------------------------------------------------
# 1. Exact Transmission Line Constants Matching OPGW_TW_Model.slx (50 Hz)
# -------------------------------------------------------------------------
F_SYS = 50.0
OMEGA = 2.0 * np.pi * F_SYS

R1, L1 = 0.01273, 0.9337e-3   # Positive-sequence Ohm/km, H/km
R0, L0 = 0.38640, 4.1264e-3   # Zero-sequence Ohm/km, H/km

Z1 = R1 + 1j * OMEGA * L1     # Ohm/km
Z0 = R0 + 1j * OMEGA * L0     # Ohm/km
K0 = (Z0 - Z1) / (3.0 * Z1)   # Residual current compensation factor


def extract_50hz_phasor(t: np.ndarray, sig: np.ndarray) -> np.ndarray:
    """Phase-coherent 1-cycle (50 Hz) DFT phasor referenced to t = 0."""
    basis = np.exp(-1j * OMEGA * t)[:, None]
    return (2.0 / len(t)) * np.sum(sig * basis, axis=0)


def select_fault_loop(
    ftype: str,
    V_post: np.ndarray,
    I_post: np.ndarray,
    dI: np.ndarray,
) -> tuple[complex, complex, complex]:
    """Selects ANSI/IEEE fault-loop voltage, current, and pure-fault current."""
    Va, Vb, Vc = V_post
    Ia, Ib, Ic = I_post
    dIa, dIb, dIc = dI

    I0 = (Ia + Ib + Ic) / 3.0
    dI0 = (dIa + dIb + dIc) / 3.0

    if ftype == "AG":
        return Va, Ia + 3.0 * K0 * I0, dIa + 3.0 * K0 * dI0
    if ftype == "BG":
        return Vb, Ib + 3.0 * K0 * I0, dIb + 3.0 * K0 * dI0
    if ftype == "CG":
        return Vc, Ic + 3.0 * K0 * I0, dIc + 3.0 * K0 * dI0
    if ftype in ("AB", "ABG", "ABC"):
        return Va - Vb, Ia - Ib, dIa - dIb
    if ftype in ("BC", "BCG"):
        return Vb - Vc, Ib - Ic, dIb - dIc
    if ftype in ("CA", "CAG"):
        return Vc - Va, Ic - Ia, dIc - dIa
    raise ValueError(f"Unknown fault_type: {ftype}")


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    data_dir = repo_root / "dataset_out"
    if not (data_dir / "metadata.csv").exists():
        data_dir = repo_root / "data_sample"

    meta = pd.read_csv(data_dir / "metadata.csv")
    print(f"Loaded {len(meta)} fault cases from: {data_dir}")

    records = []
    for row in meta.itertuples(index=False):
        mat_path = data_dir / "cases" / f"case_{int(row.case_id):04d}.mat"
        mat = sio.loadmat(mat_path)

        t = mat["t"].ravel()
        Vs = mat["Vs"]
        Is = mat["Is"]

        fs = float(row.fs_hz)
        n_cyc = int(round(fs / F_SYS))  # 10,000 samples for 20 ms at 500 kHz
        t0 = float(row.t0_sec)

        # Pre-fault 1-cycle window: [t0 - 20 ms, t0)
        pre_mask = (t >= t0 - (1.0 / F_SYS)) & (t < t0)
        # Post-fault 1-cycle window after initial 4 ms traveling-wave transient
        post_start = int(np.searchsorted(t, t0 + 0.004))
        post_slice = slice(post_start, post_start + n_cyc)

        V_pre = extract_50hz_phasor(t[pre_mask], Vs[pre_mask])
        I_pre = extract_50hz_phasor(t[pre_mask], Is[pre_mask])
        V_post = extract_50hz_phasor(t[post_slice], Vs[post_slice])
        I_post = extract_50hz_phasor(t[post_slice], Is[post_slice])
        dI = I_post - I_pre

        V_loop, I_loop, dI_loop = select_fault_loop(row.fault_type, V_post, I_post, dI)

        # Method 1: Simple Reactance Estimator
        Z_app = V_loop / I_loop
        x_react_km = float(np.imag(Z_app) / np.imag(Z1))

        # Method 2: Takagi Superimposed-Current Estimator
        denom = np.imag(Z1 * I_loop * np.conj(dI_loop))
        if abs(denom) > 1e-9:
            x_takagi_km = float(np.imag(V_loop * np.conj(dI_loop)) / denom)
        else:
            x_takagi_km = x_react_km

        true_x = float(row.fault_dist_km)
        err_react_km = abs(true_x - x_react_km)
        err_takagi_km = abs(true_x - x_takagi_km)

        records.append(
            {
                "case_id": int(row.case_id),
                "fault_type": row.fault_type,
                "fault_dist_km": true_x,
                "fault_res_ohm": float(row.fault_res_ohm),
                "inception_deg": int(row.inception_deg),
                "x_react_km": round(x_react_km, 4),
                "x_takagi_km": round(x_takagi_km, 4),
                "err_react_km": round(err_react_km, 4),
                "err_takagi_km": round(err_takagi_km, 4),
                "err_react_m": round(err_react_km * 1000.0, 1),
                "err_takagi_m": round(err_takagi_km * 1000.0, 1),
            }
        )

    df_res = pd.DataFrame(records)
    out_dir = Path(__file__).resolve().parent
    csv_out = out_dir / "baseline_results_720.csv"
    df_res.to_csv(csv_out, index=False)

    # Print summary grouped by Fault Resistance (Rf)
    summary = (
        df_res.groupby("fault_res_ohm")[["err_react_km", "err_takagi_km"]]
        .agg(["mean", "median", "max"])
        .round(3)
    )
    print("\n=== Single-End Impedance Location Error (km) vs. Fault Resistance ===")
    print(summary.to_string())
    print(f"\nSaved full 720-case baseline table to: {csv_out}")

    # Plot Error Growth vs. Fault Resistance
    rf_vals = sorted(df_res["fault_res_ohm"].unique())
    mean_react = [df_res[df_res["fault_res_ohm"] == r]["err_react_km"].mean() for r in rf_vals]
    mean_takagi = [df_res[df_res["fault_res_ohm"] == r]["err_takagi_km"].mean() for r in rf_vals]

    plt.figure(figsize=(8, 4.8))
    plt.plot(rf_vals, mean_react, "o--", linewidth=2, label="Single-End Reactance (Mean Error)")
    plt.plot(rf_vals, mean_takagi, "s-", linewidth=2, label="Single-End Takagi (Mean Error)")
    plt.axhline(0.300, color="green", linestyle=":", linewidth=1.8, label="1-Tower-Span Target (0.30 km)")
    plt.xlabel("Fault Resistance $R_f$ ($\\Omega$)")
    plt.ylabel("Mean Fault Location Error (km)")
    plt.title("Single-End Impedance Degradation vs. Fault Resistance (720 Cases)")
    plt.grid(True, alpha=0.35)
    plt.legend()
    plt.tight_layout()

    fig_out = out_dir / "baseline_rf_degradation.png"
    plt.savefig(fig_out, dpi=300)
    print(f"Saved degradation benchmark figure to: {fig_out}")


if __name__ == "__main__":
    main()