"""Calculate two-end fault distances for Raju's prototype dataset."""
from pathlib import Path

import pandas as pd
from scipy.io import loadmat

from detect_arrivals import calibrate, detect


def main():
    folder = Path(__file__).resolve().parent
    sample = folder.parent / "data_sample"
    cases = pd.read_csv(sample / "metadata.csv")
    offset, _ = calibrate()
    results = []

    for case in cases.itertuples(index=False):
        data = loadmat(sample / "cases" / f"case_{case.case_id:04d}.mat")
        t = data["t"].ravel()
        length_m = case.line_length_km * 1000
        velocity = case.wave_vel_m_s
        window_s = length_m / velocity + 20e-6
        ts = detect(t, data["Is"], case.t0_sec, window_s, offset)[-1]
        tr = detect(t, data["Ir"], case.t0_sec, window_s, offset)[-1]

        estimated_km = error_m = None
        status = "missing arrival"
        if ts is not None and tr is not None:
            estimated_km = (length_m + velocity * (ts - tr)) / 2000
            error_m = abs(estimated_km - case.fault_dist_km) * 1000
            status = "located" if 0 <= estimated_km <= case.line_length_km else "outside line"

        results.append(dict(case_id=case.case_id, fault_type=case.fault_type,
                            t_send_s=ts, t_recv_s=tr, true_km=case.fault_dist_km,
                            estimated_km=estimated_km, error_m=error_m, status=status))

    table = pd.DataFrame(results)
    output = folder / "tw_results_sample.csv"
    table.to_csv(output, index=False)
    print(table[["case_id", "fault_type", "true_km", "estimated_km", "error_m", "status"]]
          .round(3).to_string(index=False))
    passed = (table["status"] == "located") & (table["error_m"] <= 300)
    print(f"Within 300 m: {passed.sum()} of {len(table)} cases")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
