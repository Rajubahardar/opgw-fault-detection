"""
Master Defense Benchmark & Auto-Merge Figure Generator (WBS 4.3)
1. Analyzes 720-case single-end impedance errors by fault type & distance.
2. Generates publication-ready PNG figures in 05_baseline_benchmark/figures/.
3. Automatically merges Rabi's (03_tw_signal_processing) and Rajesh's
   (04_ml_robustness) CSV outputs once their PRs are merged into main.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


FAULT_ORDER = ["AG", "BG", "CG", "AB", "BC", "CA", "ABG", "BCG", "CAG", "ABC"]
CATEGORY_MAP = {
    "AG": "SLG",
    "BG": "SLG",
    "CG": "SLG",
    "AB": "LL",
    "BC": "LL",
    "CA": "LL",
    "ABG": "DLG",
    "BCG": "DLG",
    "CAG": "DLG",
    "ABC": "3-Phase",
}


def generate_baseline_breakdowns(df_base: pd.DataFrame, fig_dir: Path) -> None:
    """Prints fault-type & distance tables and saves baseline defense figures."""
    df = df_base.copy()
    df["fault_category"] = df["fault_type"].map(CATEGORY_MAP)

    # 1. Summary by Fault Category (SLG, LL, DLG, 3-Phase)
    cat_summary = (
        df.groupby("fault_category")[["err_react_km", "err_takagi_km"]]
        .agg(["mean", "median", "max"])
        .round(3)
    )
    print("\n=== Baseline Location Error (km) by Fault Category ===")
    print(cat_summary.to_string())

    # 2. Summary by Fault Distance (10 km to 85 km)
    dist_summary = (
        df.groupby("fault_dist_km")[["err_react_km", "err_takagi_km"]]
        .agg(["mean", "median", "max"])
        .round(3)
    )
    print("\n=== Baseline Location Error (km) by True Fault Distance ===")
    print(dist_summary.to_string())

    # 3. Figure 1: Error by Fault Type (AG through ABC)
    by_type = (
        df.groupby("fault_type")[["err_react_km", "err_takagi_km"]]
        .mean()
        .reindex(FAULT_ORDER)
    )
    x = np.arange(len(FAULT_ORDER))
    width = 0.36

    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    ax.bar(x - width / 2, by_type["err_react_km"], width, label="Simple Reactance (Mean)")
    ax.bar(x + width / 2, by_type["err_takagi_km"], width, label="Takagi Method (Mean)")
    ax.axhline(0.30, color="green", linestyle=":", linewidth=1.8, label="1-Span Target (0.30 km)")
    ax.set_xticks(x)
    ax.set_xticklabels(FAULT_ORDER)
    ax.set_xlabel("Fault Type")
    ax.set_ylabel("Mean Fault Location Error (km)")
    ax.set_title("Single-End Impedance Error Across All 10 Fault Types (720 Cases)")
    ax.grid(True, axis="y", alpha=0.35)
    ax.legend()
    fig.tight_layout()
    fig.savefig(fig_dir / "fig1_baseline_by_fault_type.png", dpi=300)
    plt.close(fig)

    # 4. Figure 2: Distance Profile for Low Rf (0.1 Ohm) vs High Rf (100 Ohm)
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    for rf_val, style in [(0.1, "o--"), (10.0, "^-."), (100.0, "s-")]:
        sub = (
            df[df["fault_res_ohm"] == rf_val]
            .groupby("fault_dist_km")["err_takagi_km"]
            .mean()
        )
        ax.plot(sub.index, sub.values, style, linewidth=2, label=f"Takagi ($R_f = {rf_val}\\,\\Omega$)")

    ax.axhline(0.30, color="green", linestyle=":", linewidth=1.8, label="1-Span Target (0.30 km)")
    ax.set_xlabel("True Fault Distance from Sending End (km)")
    ax.set_ylabel("Mean Fault Location Error (km)")
    ax.set_title("Takagi Single-End Error vs. Fault Distance & Resistance")
    ax.grid(True, alpha=0.35)
    ax.legend()
    fig.tight_layout()
    fig.savefig(fig_dir / "fig2_baseline_by_distance.png", dpi=300)
    plt.close(fig)


def merge_teammate_results(repo_root: Path, df_base: pd.DataFrame, fig_dir: Path) -> None:
    """Auto-generates final comparison plots once Rabi & Rajesh merge their CSVs."""
    tw_csv = repo_root / "03_tw_signal_processing" / "tw_results_720.csv"
    rob_csv = repo_root / "04_ml_robustness" / "jitter_snr_results.csv"

    if tw_csv.exists():
        df_tw = pd.read_csv(tw_csv)
        merged = pd.merge(df_base, df_tw, on="case_id", how="inner")
        if "err_tw_km" not in merged.columns and "err_tw_m" in merged.columns:
            merged["err_tw_km"] = merged["err_tw_m"] / 1000.0

        if "err_tw_km" in merged.columns:
            rf_vals = sorted(merged["fault_res_ohm"].unique())
            react_m = [merged[merged["fault_res_ohm"] == r]["err_react_km"].mean() for r in rf_vals]
            takagi_m = [merged[merged["fault_res_ohm"] == r]["err_takagi_km"].mean() for r in rf_vals]
            tw_m = [merged[merged["fault_res_ohm"] == r]["err_tw_km"].mean() for r in rf_vals]

            fig, ax = plt.subplots(figsize=(8.5, 4.8))
            ax.plot(rf_vals, react_m, "o--", linewidth=2, label="Single-End Reactance")
            ax.plot(rf_vals, takagi_m, "s-.", linewidth=2, label="Single-End Takagi")
            ax.plot(rf_vals, tw_m, "D-", linewidth=2.4, color="darkgreen", label="Proposed OPGW Traveling-Wave")
            ax.set_xlabel("Fault Resistance $R_f$ ($\\Omega$)")
            ax.set_ylabel("Mean Fault Location Error (km)")
            ax.set_title("OPGW Traveling-Wave vs. Classical Impedance Benchmarks (720 Cases)")
            ax.grid(True, alpha=0.35)
            ax.legend()
            fig.tight_layout()
            fig.savefig(fig_dir / "fig3_tw_vs_impedance_rf.png", dpi=300)
            plt.close(fig)
            print("[Merged] Generated fig3_tw_vs_impedance_rf.png from Rabi's tw_results_720.csv!")
    else:
        print("[Pending PR] 03_tw_signal_processing/tw_results_720.csv not yet on main.")

    if rob_csv.exists():
        print("[Merged] Found 04_ml_robustness/jitter_snr_results.csv — ready for robustness plots.")
    else:
        print("[Pending PR] 04_ml_robustness/jitter_snr_results.csv not yet on main.")


def main() -> None:
    bench_dir = Path(__file__).resolve().parent
    repo_root = bench_dir.parent
    fig_dir = bench_dir / "figures"
    fig_dir.mkdir(exist_ok=True)

    base_csv = bench_dir / "baseline_results_720.csv"
    df_base = pd.read_csv(base_csv)
    print(f"Loaded {len(df_base)} baseline records from {base_csv.name}")

    generate_baseline_breakdowns(df_base, fig_dir)
    merge_teammate_results(repo_root, df_base, fig_dir)
    print(f"\nSaved defense figures to: {fig_dir}")


if __name__ == "__main__":
    main()