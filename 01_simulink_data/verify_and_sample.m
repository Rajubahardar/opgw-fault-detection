%% Single-Case Physics Verification & 10-Case Prototype Dataset Export
clear; clc;

mdl = 'OPGW_TW_Model';
load_system(mdl);

% Line & Sampling Constants
L_total = 100;              % Total line length (km)
f_sys   = 50;               % Nominal frequency (Hz)
Ts      = 2e-6;             % 2 us sample time (500 kHz)
fs      = 1 / Ts;
L1      = 0.9337e-3;        % Positive-sequence inductance (H/km)
C1      = 12.74e-9;         % Positive-sequence capacitance (F/km)

v_theory = (1 / sqrt(L1 * C1)) * 1000;
fprintf('Theoretical aerial wave speed: %.2f m/s (%.4f c)\n', v_theory, v_theory/3e8);

%% 1. Single-Case Verification (AG Fault at 35 km, 90 deg Voltage Peak)
x_test  = 35;
Rf_test = 10;
t0_test = 0.025;            % 0.025 s = 90 deg (Phase A voltage peak)

assignin('base', 'x_km', x_test);
assignin('base', 'Rf',   Rf_test);
assignin('base', 't0',   t0_test);
set_param([mdl '/Three-Phase Fault'], ...
    'FaultA', 'on', 'FaultB', 'off', 'FaultC', 'off', 'GroundFault', 'on');

simOut = sim(mdl, 'StopTime', '0.05', 'ReturnWorkspaceOutputs', 'on');
t  = simOut.tout;
Is = simOut.Is;
Ir = simOut.Ir;

% Clarke Alpha-Mode Current
I_alpha_s = (2*Is(:,1) - Is(:,2) - Is(:,3)) / 3;
I_alpha_r = (2*Ir(:,1) - Ir(:,2) - Ir(:,3)) / 3;

% Adaptive Wavefront Arrival Detection using Pre-Fault Baseline
pre_idx  = find(t >= 0.005 & t < (t0_test - 1e-4));
post_idx = find(t >= t0_test);

dI_s = abs(diff(I_alpha_s));
dI_r = abs(diff(I_alpha_r));

thresh_s = max(1e-3, 10 * max(dI_s(pre_idx)));
thresh_r = max(1e-3, 10 * max(dI_r(pre_idx)));

idx1 = find(dI_s(post_idx(1:end-1)) > thresh_s, 1, 'first');
idx2 = find(dI_r(post_idx(1:end-1)) > thresh_r, 1, 'first');

if isempty(idx1) || isempty(idx2)
    error('No fault transient detected! Check Three-Phase Fault SwitchTimes=[t0 0.05] and VI_Send/VI_Recv SaveFormat=Array.');
end

t1_meas = t(post_idx(idx1));
t2_meas = t(post_idx(idx2));

x_est = (L_total*1000 + v_theory * (t1_meas - t2_meas)) / 2000;
err_m = abs(x_test - x_est) * 1000;

fprintf('t1_meas: %.6f s | t2_meas: %.6f s\n', t1_meas, t2_meas);
fprintf('True x: %.2f km | Estimated x: %.3f km | Location Error: %.1f m\n', ...
    x_test, x_est, err_m);

% Plot Wavefront Arrival Comparison
figure('Name', 'Traveling Wave Arrival Check');
plot(t*1000, I_alpha_s, 'b', 'LineWidth', 1.2); hold on;
plot(t*1000, I_alpha_r, 'r', 'LineWidth', 1.2);
xlim([(t0_test*1000 - 0.2) (t0_test*1000 + 1.0)]); grid on;
xlabel('Time (ms)'); ylabel('Clarke \alpha-Mode Current (A)');
title(sprintf('Wavefront Arrival Check (True: %.1f km | Est: %.2f km | Err: %.1f m)', ...
    x_test, x_est, err_m));
legend('Sending End I_\alpha', 'Receiving End I_\alpha');

%% 2. Generate 10-Case Sample Dataset for Team (../data_sample/)
sample_dir = fullfile('..', 'data_sample', 'cases');
if ~exist(sample_dir, 'dir'), mkdir(sample_dir); end

sample_cases = {
    'AG',  {'on','off','off','on'},  15,   0.1,  90;
    'BG',  {'off','on','off','on'},  30,  10.0,  45;
    'CG',  {'off','off','on','on'},  45,  50.0,   0;
    'AB',  {'on','on','off','off'},  60,   0.1,  90;
    'BC',  {'off','on','on','off'},  75,  10.0,  45;
    'CA',  {'on','off','on','off'},  85, 100.0,  90;
    'ABG', {'on','on','off','on'},   20,  10.0,  45;
    'BCG', {'off','on','on','on'},   50,  50.0,  90;
    'CAG', {'on','off','on','on'},   70,   0.1,   0;
    'ABC', {'on','on','on','off'},   40,  10.0,  90
};

meta = cell(size(sample_cases, 1), 9);

for k = 1:size(sample_cases, 1)
    ftype  = sample_cases{k, 1};
    states = sample_cases{k, 2};
    d_km   = sample_cases{k, 3};
    r_ohm  = sample_cases{k, 4};
    ang    = sample_cases{k, 5};
    t0_k   = 0.020 + (ang / 360) * (1 / f_sys);

    assignin('base', 'x_km', d_km);
    assignin('base', 'Rf',   r_ohm);
    assignin('base', 't0',   t0_k);
    set_param([mdl '/Three-Phase Fault'], ...
        'FaultA', states{1}, 'FaultB', states{2}, ...
        'FaultC', states{3}, 'GroundFault', states{4});

    out = sim(mdl, 'StopTime', '0.05', 'ReturnWorkspaceOutputs', 'on');
    t  = out.tout;
    Vs = out.Vs; Is = out.Is;
    Vr = out.Vr; Ir = out.Ir;

    save(fullfile(sample_dir, sprintf('case_%04d.mat', k)), ...
        't', 'Vs', 'Is', 'Vr', 'Ir', '-v7');

    meta(k, :) = {k, ftype, d_km, r_ohm, ang, t0_k, fs, L_total, v_theory};
end

T_meta = cell2table(meta, 'VariableNames', ...
    {'case_id','fault_type','fault_dist_km','fault_res_ohm','inception_deg', ...
     't0_sec','fs_hz','line_length_km','wave_vel_m_s'});
writetable(T_meta, fullfile('..', 'data_sample', 'metadata.csv'));
fprintf('Exported 10 prototype cases to ../data_sample/\n');