"""Detect two terminal arrivals in one triggered Simulink sample record."""
import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pywt
from scipy.io import loadmat
from scipy.signal import find_peaks


def aerial_modes(currents):
    a, b, c = currents.T
    return np.stack(((2*a - b - c)/3, (b - c)/np.sqrt(3)))


def detail_score(modes):
    details = pywt.wavedec(modes, "db4", level=4, mode="symmetric", axis=-1)[-1]
    return np.hypot(details[0], details[1])


def calibrate():
    offsets = []
    for onset in (200, 201):
        step = np.zeros((2, 512))
        step[0, onset:] = 1
        score = detail_score(step)
        peaks, _ = find_peaks(score, height=1e-10)
        # Use the strongest point of the first wavelet response.
        peak = peaks[np.argmax(score[peaks])]
        offsets.append(int(onset - 2*peak))
    return float(np.mean(offsets)), offsets


def detect(t, currents, trigger, lag, offset):
    modes = aerial_modes(currents)
    score = detail_score(modes)
    dt = np.median(np.diff(t))
    times = t[0] + (2*np.arange(score.size) + offset)*dt
    baseline = score[(times >= trigger - 0.003) & (times < trigger - 0.0001)]
    if baseline.size < 20:
        raise ValueError("Insufficient pre-trigger baseline")
    threshold = max(5*baseline.max(), 1e-12*np.max(np.abs(modes)), 1e-14)
    # Sample records have a small synchronous transient at the trigger.
    # This 20-us blanking interval excludes near-terminal faults.
    above = np.flatnonzero((times >= trigger + 20e-6) & (times <= trigger + lag)
                           & (score > threshold))
    arrival = None
    if above.size:
        # An 8-tap db4 filter spreads a step over adjacent D1 coefficients.
        first = above[0]
        peak = first + np.argmax(score[first:first + 4])
        arrival = times[peak]
    return modes, times, score, threshold, arrival


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", type=int, default=1)
    parser.add_argument("--save", type=Path, help="Save the figure instead of opening a window")
    args = parser.parse_args()
    sample = Path(__file__).resolve().parents[1] / "data_sample"
    with (sample / "metadata.csv").open(newline="", encoding="utf-8-sig") as stream:
        cases = {int(row["case_id"]): row for row in csv.DictReader(stream)}
    if args.case not in cases:
        parser.error("Choose a case_id from data_sample/metadata.csv")
    row = cases[args.case]
    data = loadmat(sample / "cases" / f"case_{args.case:04d}.mat")
    t = data["t"].ravel()
    trigger = float(row["t0_sec"])
    lag = 1000*float(row["line_length_km"])/float(row["wave_vel_m_s"]) + 20e-6
    offset, offsets = calibrate()
    print(f"Known-step sample offsets (even, odd): {offsets}; using {offset:g}")
    fig, axes = plt.subplots(2, 2, sharex=True, figsize=(11, 6))
    for column, (key, label) in enumerate((("Is", "Sending"), ("Ir", "Receiving"))):
        modes, times, score, threshold, arrival = detect(t, data[key], trigger, lag, offset)
        raw, detail = axes[:, column]
        visible = (t >= trigger - 50e-6) & (t <= trigger + lag + 20e-6)
        d_visible = (times >= trigger - 50e-6) & (times <= trigger + lag + 20e-6)
        for mode, name in zip(modes, ("Alpha", "Beta")):
            raw.plot((t[visible]-trigger)*1e6, mode[visible], label=name)
        detail.plot((times[d_visible]-trigger)*1e6, score[d_visible], label="D1 magnitude")
        detail.axhline(threshold, color="gray", ls=":", label="Threshold")
        if arrival is None:
            print(f"{label}: no arrival above threshold")
        else:
            delay = (arrival-trigger)*1e6
            print(f"{label}: {arrival:.9f} s ({delay:.1f} us after trigger)")
            for ax in (raw, detail):
                ax.axvline(delay, color="red", ls="--", label="Detected arrival")
        raw.set_title(label + " end")
        raw.set_ylabel("Modal current (A)")
        detail.set_ylabel("Wavelet magnitude")
        detail.set_xlabel("Time after simulation trigger (µs)")
        for ax in (raw, detail):
            ax.set_xlim(-50, lag*1e6 + 20)
            ax.legend(fontsize=8)
    fig.suptitle(f"Case {args.case:04d} — {row['fault_type']}")
    fig.tight_layout()
    if args.save:
        fig.savefig(args.save, dpi=160)
    else:
        plt.show()


if __name__ == "__main__":
    main()
