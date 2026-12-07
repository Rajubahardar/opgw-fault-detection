"""Extract sending-end wavelet features using the refined sending-end arrival."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import pywt
from scipy.io import loadmat


def band_energies(current):
    # wavedec returns approximation, D4, D3, D2, D1.
    details = pywt.wavedec(current, "db4", level=4, mode="symmetric")[1:]
    return np.array([np.sum(d ** 2) for d in reversed(details)])


def extract(t, currents, arrival, fs):
    start = np.searchsorted(t, arrival - 0.25 / fs)
    count = round(0.002 * fs)
    segment = currents[start:start + count]
    if len(segment) != count or not np.isfinite(segment).all():
        raise ValueError("Incomplete or invalid feature window")
    features = {}
    for phase, current in zip("abc", segment.T):
        energies = band_energies(current)
        for level, energy in enumerate(energies, 1):
            features[f"i{phase}_d{level}_energy"] = energy
        total = energies.sum()
        p = energies[energies > 0] / total if total > 0 else np.array([])
        features[f"i{phase}_entropy_bits"] = -np.sum(p * np.log2(p))
    a, b, c = segment.T
    ground = band_energies((a + b + c) / 3).sum()
    alpha = band_energies((2*a - b - c) / 3).sum()
    beta = band_energies((b - c) / np.sqrt(3)).sum()
    # Bounded ground-to-total energy fraction, including both aerial modes.
    total_modal = ground + alpha + beta
    features["ground_energy_fraction"] = ground / total_modal if total_modal > 0 else 0.0
    return features


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    dataset = folder.parent / ("data_sample" if args.sample else "dataset_out")
    batch = folder / ("tw_batch_sample.csv" if args.sample else "tw_results_720.csv")
    metadata = pd.read_csv(dataset / "metadata.csv")
    timings = pd.read_csv(batch)[["case_id", "tw_send_s", "tw_status"]]
    cases = metadata.merge(timings, on="case_id", how="outer", validate="one_to_one", indicator=True)
    count = 10 if args.sample else 720
    if len(cases) != count or not cases["_merge"].eq("both").all():
        raise ValueError("Metadata and arrival results must match case for case.")
    if not cases.tw_status.eq("located").all() or not np.isfinite(cases.tw_send_s).all():
        raise ValueError("Inspect missing or invalid arrivals before extracting features.")
    rows = []
    for case in cases.itertuples(index=False):
        data = loadmat(dataset / "cases" / f"case_{case.case_id:04d}.mat")
        values = extract(data["t"].ravel(), data["Is"], case.tw_send_s, case.fs_hz)
        rows.append(dict(case_id=case.case_id, fault_type=case.fault_type, **values))
    table = pd.DataFrame(rows)
    if not np.isfinite(table.iloc[:, 2:].to_numpy()).all():
        raise ValueError("Nonfinite features found")
    path = folder / ("features_sample.csv" if args.sample else "features_720.csv")
    table.to_csv(path, index=False)
    print(f"{len(table)} cases, {table.shape[1]-2} features, 0 missing values")
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
