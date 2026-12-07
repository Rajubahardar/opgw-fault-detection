"""Evaluate the frozen peak and refined detectors on the sample or full sweep."""
import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import pandas as pd
from scipy.io import loadmat

from detect_arrivals import calibrate, detect
from refine_arrivals import refined_time


def evaluate(case, data_dir, offset):
    data = loadmat(data_dir / "cases" / f"case_{case.case_id:04d}.mat")
    t = data["t"].ravel()
    length = case.line_length_km * 1000
    velocity = case.wave_vel_m_s
    window = length / velocity + 20e-6
    if not np.all(np.isfinite(t)) or not np.all(np.diff(t) > 0):
        raise ValueError("Invalid time axis")
    row = {"case_id": case.case_id}
    for end, key in (("send", "Is"), ("recv", "Ir")):
        currents = data[key]
        if currents.shape != (len(t), 3) or not np.isfinite(currents).all():
            raise ValueError(f"Invalid {key} waveform")
        modes, _, _, _, peak = detect(t, currents, case.t0_sec, window, offset)
        row[f"peak_{end}_s"] = peak
        row[f"tw_{end}_s"] = refined_time(t, modes, peak, case.t0_sec)
    for method in ("peak", "tw"):
        ts, tr = row[f"{method}_send_s"], row[f"{method}_recv_s"]
        km = np.nan if ts is None or tr is None else (length + velocity * (ts-tr)) / 2000
        row[f"x_{method}_km"] = km
        row[f"err_{method}_m"] = abs(km - case.fault_dist_km) * 1000
        if pd.isna(km):
            status = "missing arrival"
        elif 0 <= km <= case.line_length_km:
            status = "located"
        else:
            status = "outside line"
        row[f"{method}_status"] = status
    row["tw_true_km"] = case.fault_dist_km
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true", help="Run the 10-case prototype")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    data_dir = folder.parent / ("data_sample" if args.sample else "dataset_out")
    metadata = data_dir / "metadata.csv"
    if not metadata.is_file():
        parser.error(f"Expected {metadata}. Extract the dataset with metadata.csv at this path.")
    cases = pd.read_csv(metadata)
    count = 10 if args.sample else 720
    if len(cases) != count or set(cases.case_id) != set(range(1, count+1)):
        parser.error(f"Expected exactly one row per case ID from 1 to {count}")
    offset, _ = calibrate()
    rows = []
    for case in cases.itertuples(index=False):
        try:
            rows.append(evaluate(case, data_dir, offset))
        except (KeyError, OSError, ValueError) as error:
            raise RuntimeError(f"Cannot evaluate case {case.case_id}: {error}") from error
        if len(rows) % 50 == 0:
            print(f"Processed {len(rows)}/{count}", flush=True)
    table = pd.DataFrame(rows)
    output = folder / ("tw_batch_sample.csv" if args.sample else "tw_results_720.csv")
    with NamedTemporaryFile(mode="w", newline="", dir=folder, delete=False) as temp:
        table.to_csv(temp, index=False)
    Path(temp.name).replace(output)
    for method in ("peak", "tw"):
        valid = table[f"{method}_status"] == "located"
        errors = table.loc[valid, f"err_{method}_m"]
        print(f"{method}: located {valid.sum()}/{count}, within 300 m: {(errors <= 300).sum()}/{count}")
        if len(errors):
            print(f"Absolute error (m): mean {errors.mean():.1f}, median {errors.median():.1f}, "
                  f"95th percentile {errors.quantile(.95):.1f}, max {errors.max():.1f}")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
