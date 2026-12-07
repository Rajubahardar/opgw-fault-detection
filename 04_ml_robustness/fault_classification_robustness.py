"""Fault classification and robustness studies. Run from any directory."""
import argparse
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.io import loadmat
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay, accuracy_score, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
TW = ROOT / "03_tw_signal_processing"
sys.path.insert(0, str(TW))
from detect_arrivals import calibrate, detect, aerial_modes, detail_score
from refine_arrivals import refined_time
from extract_features import extract

SEED = 712
LABELS = ["AG", "BG", "CG", "AB", "BC", "CA", "ABG", "BCG", "CAG", "ABC"]
SNR = [40, 30, 25, 20, 15]
SIGMAS = [0.2, 0.5, 1, 2, 5]
FEATURES = [name for p in "abc" for name in
            [*(f"i{p}_d{level}_energy" for level in range(1, 5)), f"i{p}_entropy_bits"]] + ["ground_energy_fraction"]


def save(table, name):
    path = OUT / name
    temp = path.with_suffix(".tmp")
    table.to_csv(temp, index=False)
    temp.replace(path)


def complete(table, count):
    if len(table) != count or set(table.case_id) != set(range(1, count + 1)):
        raise ValueError(f"Expected one row per case ID 1..{count}")
    return table.sort_values("case_id").reset_index(drop=True)


def graph(table, x, ys, xlabel, ylabel, filename):
    fig, ax = plt.subplots(figsize=(6, 4))
    for name in ys:
        ax.plot(table[x], table[name], "o-", label=name)
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.legend()
    ax.grid(alpha=.2)
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=160)
    plt.close(fig)


def clean_models():
    feats = complete(pd.read_csv(TW / "features_720.csv"), 720)
    base = complete(pd.read_csv(ROOT / "05_baseline_benchmark/baseline_results_720.csv"), 720)
    if not feats.fault_type.equals(base.fault_type) or not np.isfinite(feats[FEATURES]).all().all():
        raise ValueError("Invalid feature values or mismatched labels")
    groups = base.groupby(["fault_dist_km", "fault_res_ohm", "inception_deg"]).ngroup()
    y = feats.fault_type
    X = feats[FEATURES]
    preds = feats[["case_id", "fault_type"]].copy()
    models = {}
    cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    for fold, (train, test) in enumerate(cv.split(X, y, groups)):
        preds.loc[test, "fold"] = fold
        models[fold] = {
            "RF": make_pipeline(StandardScaler(), RandomForestClassifier(
                n_estimators=300, random_state=SEED, n_jobs=-1)),
            "SVM": make_pipeline(StandardScaler(), SVC(C=1, kernel="rbf", gamma="scale"))}
        for name, model in models[fold].items():
            model.fit(X.iloc[train], y.iloc[train])
            preds.loc[test, name] = model.predict(X.iloc[test])
    summaries = []
    for name in ("RF", "SVM"):
        yhat = preds[name]
        summaries.append(dict(model=name, accuracy=accuracy_score(y, yhat),
                              macro_f1=f1_score(y, yhat, average="macro")))
        report = classification_report(y, yhat, labels=LABELS, output_dict=True, zero_division=0)
        save(pd.DataFrame([dict(fault_type=k, **report[k]) for k in LABELS]), f"{name}_per_class.csv")
        cm = confusion_matrix(y, yhat, labels=LABELS)
        save(pd.DataFrame(cm, columns=LABELS).set_axis(LABELS).rename_axis("actual").reset_index(), f"{name}_confusion.csv")
        fig, ax = plt.subplots(figsize=(7, 6))
        ConfusionMatrixDisplay(cm, display_labels=LABELS).plot(ax=ax, colorbar=False, cmap="Blues")
        ax.set_title(f"{name} | held-out clean cases")
        fig.tight_layout()
        fig.savefig(OUT / f"{name}_confusion.png", dpi=160)
        plt.close(fig)
    save(preds, "clean_predictions.csv")
    summary = pd.DataFrame(summaries)
    save(summary, "clean_metrics.csv")
    print(summary.to_string(index=False))
    return preds.set_index("case_id"), models


def jitter():
    tw = complete(pd.read_csv(TW / "tw_results_720.csv"), 720)
    # The repository models one 100 km line with a common aerial-mode speed.
    params = pd.read_csv(ROOT / "data_sample/metadata.csv")
    length, speed = params[["line_length_km", "wave_vel_m_s"]].drop_duplicates().to_numpy().reshape(2)
    valid = tw.tw_status.eq("located")
    ts = tw.loc[valid, "tw_send_s"].to_numpy()[:, None]
    tr = tw.loc[valid, "tw_recv_s"].to_numpy()[:, None]
    truth = tw.loc[valid, "tw_true_km"].to_numpy()[:, None] * 1000
    clean = (length * 1000 + speed * (ts - tr)) / 2
    if not np.allclose(clean.ravel(), tw.loc[valid, "x_tw_km"] * 1000, atol=.1):
        raise ValueError("Line constants disagree with verified clean locations")
    rng = np.random.default_rng(SEED)
    repeats = 200
    variation = rng.normal(size=(len(ts), repeats)) - rng.normal(size=(len(ts), repeats))
    rows = []
    for sigma in [0, *SIGMAS]:
        x = clean + speed / 2 * variation * sigma * 1e-6
        err = np.abs(x - truth)
        inside = (x >= 0) & (x <= length * 1000)
        rows.append(dict(study="jitter", sigma_us=sigma, cases=len(tw), repeats=repeats,
                         mae_m=err.mean(), p95_m=np.percentile(err, 95),
                         within_300_pct=100*((err <= 300) & inside).sum()/(len(tw)*repeats)))
    table = pd.DataFrame(rows)
    save(table, "jitter_results.csv")
    graph(table,"sigma_us",["mae_m","p95_m"],"Per-terminal jitter standard deviation (µs)","Absolute error (m)","timing_jitter.png")
    return table


def perturb(signal, snr, rng, pre_mask=None):
    # Pre-fault nominal load RMS (standard per-unit noise reference); independent Gaussian draws.
    ref = signal[pre_mask] if pre_mask is not None and np.any(pre_mask) else signal
    rms = np.sqrt(np.mean(ref**2, axis=0))
    return signal + rng.standard_normal(signal.shape) * rms * 10**(-snr/20)


def detect_noisy(t, currents, trigger, lag, offset):
    modes = aerial_modes(currents)
    score = detail_score(modes)
    dt = np.median(np.diff(t))
    times = t[0] + (2 * np.arange(score.size) + offset) * dt
    baseline = score[(times >= trigger - 0.003) & (times < trigger - 0.0001)]
    med = np.median(baseline)
    mad = 1.4826 * np.median(np.abs(baseline - med))
    threshold = max(med + 6.0 * mad, 1e-12 * np.max(np.abs(modes)), 1e-14)
    in_win = (times >= trigger + 20e-6) & (times <= trigger + lag)
    above_bool = in_win & (score > threshold)
    # Require 2 adjacent D1 samples above threshold to reject isolated Gaussian spikes
    persistent = above_bool[:-1] & above_bool[1:]
    above = np.flatnonzero(persistent)
    arrival = None
    if above.size:
        first = above[0]
        peak = first + np.argmax(score[first:first + 4])
        arrival = times[peak]
    return modes, times, score, threshold, arrival


def noise(sample, folds, models):
    data = ROOT / ("data_sample" if sample else "dataset_out")
    count = 10 if sample else 720
    meta = complete(pd.read_csv(data / "metadata.csv"), count)
    offset, _ = calibrate()
    records = []
    for case in meta.itertuples(index=False):
        wave = loadmat(data / "cases" / f"case_{case.case_id:04d}.mat")
        t = wave["t"].ravel()
        window = case.line_length_km*1000/case.wave_vel_m_s + 20e-6
        for snr in SNR:
            rng = np.random.default_rng([SEED, case.case_id, snr])
            peaks = []
            arrivals = []
            features = None
            pre_mask = t < (case.t0_sec - 0.0002)
            for key in ("Is", "Ir"):
                currents = perturb(wave[key], snr, rng, pre_mask=pre_mask)
                modes, _, _, _, peak = detect_noisy(t, currents, case.t0_sec, window, offset)
                peaks.append(peak)
                arrival = refined_time(t, modes, peak, case.t0_sec)
                arrivals.append(arrival)
                if key == "Is" and arrival is not None:
                    features = extract(t, currents, arrival, case.fs_hz)
            ts, tr = arrivals
            km = np.nan if ts is None or tr is None else (
                case.line_length_km + case.wave_vel_m_s*(ts-tr)/1000)/2
            row = dict(case_id=case.case_id, fault_type=case.fault_type, snr_db=snr,
                       send_peak_s=peaks[0], recv_peak_s=peaks[1],
                       send_arrival_s=ts, recv_arrival_s=tr, x_km=km, located=0 <= km <= case.line_length_km,
                       error_m=abs(km-case.fault_dist_km)*1000, feature_ok=features is not None)
            if not sample and features is not None:
                fold = int(folds.at[case.case_id, "fold"])
                vector = pd.DataFrame([features])[FEATURES]
                for name, model in models[fold].items():
                    row[name] = model.predict(vector)[0]
            records.append(row)
        if case.case_id % 50 == 0:
            print(f"Noise: {case.case_id}/{count}", flush=True)
    records = pd.DataFrame(records)
    suffix = "_sample" if sample else ""
    save(records, f"noise_cases{suffix}.csv")
    rows = []
    for snr in SNR:
        g = records[records.snr_db == snr]
        good = g[g.located]
        row = dict(study="noise", snr_db=snr, cases=len(g), located=len(good),
                   sending_peaks=g.send_peak_s.notna().sum(), receiving_peaks=g.recv_peak_s.notna().sum(),
                   features_available=g.feature_ok.sum(), mae_m=good.error_m.mean(),
                   p95_m=good.error_m.quantile(.95),
                   within_300_pct=100*(g.located & (g.error_m <= 300)).mean())
        if not sample:
            for name in ("RF","SVM"):
                pred = g.get(name, pd.Series(index=g.index, dtype=object))
                row[f"{name}_correct_pct"] = 100*pred.eq(g.fault_type).mean()
        rows.append(row)
    table = pd.DataFrame(rows)
    save(table, f"noise_results{suffix}.csv")
    if not sample:
        graph(table, "snr_db", ["RF_correct_pct","SVM_correct_pct","within_300_pct"],
              "Current waveform SNR (dB)", "Percent of all cases", "noise_performance.png")
    print(table.to_string(index=False))
    return table


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["clean","sample","all"], default="all")
    mode = parser.parse_args().mode
    if mode == "all" and not (ROOT / "dataset_out/metadata.csv").is_file():
        parser.error("Full run requires dataset_out/metadata.csv and cases/*.mat. Use --mode clean or sample.")
    folds, models = clean_models()
    timing = jitter()
    if mode != "clean":
        noisy = noise(mode == "sample", folds, models)
        if mode == "all":
            save(pd.concat([timing, noisy], ignore_index=True), "jitter_snr_results.csv")
