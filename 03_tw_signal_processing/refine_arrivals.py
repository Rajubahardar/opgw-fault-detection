"""Compare D1 peak timing with a current-onset refinement on the prototype records."""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat

from detect_arrivals import calibrate, detect


def refined_time(t, modes, peak, trigger):
    if peak is None:
        return None
    dt = np.median(np.diff(t))
    # A sampled 50 Hz sinusoid satisfies this second-order recurrence.
    predicted = 2 * np.cos(2 * np.pi * 50 * dt) * modes[:, 1:-1] - modes[:, :-2]
    residual = np.linalg.norm(modes[:, 2:] - predicted, axis=0)
    times = t[2:]
    local = ((times >= max(trigger + 20e-6, peak - 20e-6))
             & (times <= peak + 10e-6))
    baseline = (times >= trigger - 0.003) & (times < trigger - 0.0001)
    if not local.any() or not baseline.any():
        return None
    threshold = max(5 * residual[baseline].max(), 0.01 * residual[local].max())
    hits = np.flatnonzero(local & (residual > threshold))
    return times[hits[0]] if hits.size else None


def main():
    folder = Path(__file__).resolve().parent
    sample = folder.parent / "data_sample"
    metadata = pd.read_csv(sample / "metadata.csv")
    offset, _ = calibrate()
    rows = []
    for case in metadata.itertuples(index=False):
        record = loadmat(sample / "cases" / f"case_{case.case_id:04d}.mat")
        t = record["t"].ravel()
        length = 1000 * case.line_length_km
        velocity = case.wave_vel_m_s
        lag = length / velocity + 20e-6
        row = {"case_id": case.case_id, "fault_type": case.fault_type}
        for end, key in (("send", "Is"), ("recv", "Ir")):
            modes, _, _, _, peak = detect(t, record[key], case.t0_sec, lag, offset)
            row[f"peak_{end}_s"] = peak
            row[f"refined_{end}_s"] = refined_time(t, modes, peak, case.t0_sec)
        row["true_km"] = case.fault_dist_km
        for method in ("peak", "refined"):
            ts, tr = row[f"{method}_send_s"], row[f"{method}_recv_s"]
            x = np.nan if ts is None or tr is None else (length + velocity * (ts-tr)) / 2000
            row[f"{method}_km"] = x
            row[f"{method}_error_m"] = abs(x - case.fault_dist_km) * 1000
        rows.append(row)
    results = pd.DataFrame(rows)
    output = folder / "tw_refinement_sample.csv"
    results.to_csv(output, index=False)
    print(results[["case_id", "true_km", "refined_km", "peak_error_m",
                   "refined_error_m"]].round(3).to_string(index=False))
    for method in ("peak", "refined"):
        passed = (results[f"{method}_error_m"] <= 300).sum()
        print(f"{method}: {passed}/{len(results)} within 300 m")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
