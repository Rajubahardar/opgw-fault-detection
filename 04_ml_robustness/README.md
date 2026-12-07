# WBS 3.3 and 4.2 — classification and robustness

Place this folder within the existing project. From the repository root with the Python environment active, run:

    python .\04_ml_robustness\fault_classification_robustness.py --mode all

Use --mode clean for the 720-case classification and jitter experiments only. Use --mode sample for those experiments plus the ten prototype waveform noise checks. The default full run requires dataset_out/metadata.csv and dataset_out/cases/. All outputs are written next to the script. The prototype has its own case IDs; its waveforms are never paired with full-sweep folds or labels.

## Experimental design

The committed clean features provide 720 rows, 16 inputs and ten classes. Each grid point (distance, fault resistance, inception angle) stays in a single stratified group fold across fault types. The five folds hold out cases from training and scaling. The models use fixed settings: 300-tree random forest and an RBF SVM with C=1 and gamma=scale. No hyperparameter search was performed. Read the confusion matrices by row (actual class), column (prediction). Macro-F1 weights each class equally. These simulations share a line model; generalization to other lines or field records is untested.

Jitter perturbs clean refined timestamps. Each clock receives independent zero-mean Gaussian error with the named per-clock standard deviation. The study uses 200 paired draws per case and reuses the standardized draws across levels. Seed 712 makes experiments repeatable. A differential offset of 1 microsecond shifts distance by about 145 m; independent clocks with 1 microsecond standard deviation each give about 205 m standard deviation in distance from jitter alone. No GPS or optical clock performance is measured.

The waveform noise experiment adds AWGN independently to the phase currents at each end, using RMS over the whole phase record as the reference. Only currents enter the detector and feature extractor. It uses one deterministic noise realization per case per SNR. It reruns the unchanged wavelet peak, refined onset and 2 ms feature extraction. The models are trained on clean waveforms' features and evaluate each noisy case using its held-out fold model. A missing sending arrival counts as an end-to-end classification failure. A missing receiving arrival precludes location but still allows classification when the sending arrival exists. Percent within 300 m uses all cases. Distance MAE and p95 use located cases only; empty values mean no valid locations. No ground-truth timing is substituted for missing arrivals.

## Files to use in the report

- clean_metrics.csv, clean_predictions.csv: pooled out-of-fold scores, true labels, fold and predictions.
- RF/SVM per-class CSVs and confusion CSVs/PNGs: precision, recall, F1 and error patterns.
- jitter_results.csv and timing_jitter.png: simulated sensitivity for six levels including zero.
- noise_cases_sample.csv and noise_results_sample.csv: 10-case developmental noise test; there is no cross-validated classification estimate for that separate sample.
- Full run: noise_cases.csv, noise_results.csv, noise_performance.png and jitter_snr_results.csv. The last file is the integration filename expected by the benchmark script.

## Evidence shipped

The clean and jitter outputs use the 720-case CSVs from repository revision 40a67c4. The included waveform noise outputs are from the ten sample records. The full noise sweep must be run with the waveform archive. The clean models are evaluated with scikit-learn 1.8.0 in the packaged run; minor version differences can affect results.

## Reference verification

1. Dash, Samantaray and Panda (2007), "Fault Classification and Section Identification of an Advanced Series-Compensated Transmission Line Using Support Vector Machine", IEEE Transactions on Power Delivery, 22(1), starting p. 67 (abstract and proposed method). The common element is current-based classification with a Gaussian/RBF SVM. The paper uses ten postfault samples over half a cycle and a TCSC firing-angle input, and trains separate SVMs for fault class, ground detection and line section. This implementation uses 16 wavelet features from a 2 ms window, a ten-class label, and a separate Random Forest comparator. Its SVM uses fixed C=1 and gamma=scale. Fault inception angle is a grouping variable; it is distinct from a TCSC firing angle.

2. Turanlı and Benteşen Yakut (2024), "Classification of Faults in Power System Transmission Lines Using Deep Learning Methods with Real, Synthetic, and Public Datasets", Applied Sciences 14, 9590 (abstract, training/test split discussion, conclusions). Shared elements include simulated faults, confusion matrices, precision, recall and F1. The authors evaluate a 1D CNN separately on three datasets with an 80/20 train/test split and a validation subset of training. This project uses grouped five-fold testing on one simulated line. The article discusses 20/30 dB white noise with a citation; it does not establish the five-level end-to-end AWGN procedure used here.

3. Shrestha and Mutha (2022), "Transmission Line Parameter Estimation Using Traveling-Wave Fault Location Data" (abstract and discussion of double-ended TW fault location). Common principle: synchronized terminal arrival differences support double-ended location. The authors use TW location and voltage/current measurements to estimate sequence impedances and discuss tower-span accuracy. Our jitter simulation instead holds line parameters fixed and perturbs already detected terminal times. The 300 m threshold is an engineering comparison; the modeled clock jitter and measured project success rates are project-specific.

## Full sweep reported by the project user

One independent noise realization per case per level, 720 cases at each of 40, 30, 25, 20 and 15 dB: zero accepted peaks at both terminals at every level, zero features, zero located cases. Thus end-to-end correct fraction was zero. Conditional accuracy and mean location error are undefined. Those terminal results were reported by Rabi; the full noisy-case output CSVs remain in his working folder. This package includes only the prototype noise CSVs. A classifier-only noise experiment would require an independently specified feature window; report that separately from triggered end-to-end performance.
