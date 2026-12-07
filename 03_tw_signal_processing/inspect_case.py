from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.io import loadmat

root = Path(__file__).resolve().parents[1]
sample_dir = root / "data_sample"

metadata = pd.read_csv(sample_dir / "metadata.csv")
case = metadata.loc[metadata["case_id"] == 1].iloc[0]
data = loadmat(sample_dir / "cases" / "case_0001.mat")

t = data["t"].ravel()
sending = data["Is"]
receiving = data["Ir"]

print(case.to_string())
print("Sending and receiving current shapes:", sending.shape, receiving.shape)
print("Sample interval in microseconds:", np.median(np.diff(t)) * 1e6)

fig, axes = plt.subplots(2, 1, sharex=True, figsize=(9, 6))

for ax, currents, title in zip(
    axes, [sending, receiving], ["Sending end", "Receiving end"]
):
    ax.plot(t * 1000, currents)
    ax.set_title(title)
    ax.set_ylabel("Current (A)")
    ax.legend(["Phase A", "Phase B", "Phase C"])
    ax.grid(True)

# Zoom around the known simulation event for this inspection plot.
start_ms = case["t0_sec"] * 1000
axes[1].set_xlim(start_ms - 0.2, start_ms + 0.6)
axes[1].set_xlabel("Time (ms)")
plt.tight_layout()
def clarke(currents):
    ia, ib, ic = currents.T

    alpha = (2 * ia - ib - ic) / 3
    beta = (ib - ic) / np.sqrt(3)
    zero = (ia + ib + ic) / 3

    return alpha, beta, zero


sending_modes = clarke(sending)
receiving_modes = clarke(receiving)

# Use the known inception time to inspect this simulation case.
time_us = (t - case["t0_sec"]) * 1e6
window = (time_us >= -100) & (time_us <= 500)

fig_modes, axes_modes = plt.subplots(3, 1, sharex=True, figsize=(9, 7))

for ax, name, send_mode, recv_mode in zip(
    axes_modes,
    ["Alpha", "Beta", "Zero"],
    sending_modes,
    receiving_modes,
):
    ax.plot(time_us[window], send_mode[window], label="Sending end")
    ax.plot(time_us[window], recv_mode[window], label="Receiving end")
    ax.axvline(0, color="gray", linestyle=":", label="Fault inception")
    ax.set_ylabel(f"{name} (A)")
    ax.grid(True)

axes_modes[0].legend()
axes_modes[0].set_title("Case 0001 — Clarke currents at both terminals")
axes_modes[-1].set_xlabel("Time relative to fault inception (µs)")
fig_modes.tight_layout()
plt.show()