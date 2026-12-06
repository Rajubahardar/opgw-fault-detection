%% Full 720-Case Parallel Dataset Generator (WBS 2.2)
clear; clc;

% Ensure working directory is 01_simulink_data/ so ../dataset_out lands in repo root
scriptDir = fileparts(mfilename('fullpath'));
if ~isempty(scriptDir)
    cd(scriptDir);
end

mdl = 'OPGW_TW_Model';
load_system(mdl);

L_total  = 100;
f_sys    = 50;
Ts       = 2e-6;
fs       = 1 / Ts;
L1       = 0.9337e-3;
C1       = 12.74e-9;
v_theory = (1 / sqrt(L1 * C1)) * 1000;

fault_defs = {
    'AG',  {'on','off','off','on'};
    'BG',  {'off','on','off','on'};
    'CG',  {'off','off','on','on'};
    'AB',  {'on','on','off','off'};
    'BC',  {'off','on','on','off'};
    'CA',  {'on','off','on','off'};
    'ABG', {'on','on','off','on'};
    'BCG', {'off','on','on','on'};
    'CAG', {'on','off','on','on'};
    'ABC', {'on','on','on','off'}
};

distances_km = [10, 25, 40, 55, 70, 85];
resistances  = [0.1, 10, 50, 100];
angles_deg   = [0, 45, 90];

simIn    = Simulink.SimulationInput.empty;
meta     = cell(720, 9);
case_id  = 0;
faultBlk = [mdl '/Three-Phase Fault'];

for f = 1:size(fault_defs, 1)
    for d = distances_km
        for r = resistances
            for ang = angles_deg
                case_id = case_id + 1;
                t0_case = 0.020 + (ang / 360) * (1 / f_sys);
                states  = fault_defs{f, 2};

                in = Simulink.SimulationInput(mdl);
                in = in.setModelParameter('StopTime', '0.05', ...
                    'ReturnWorkspaceOutputs', 'on');
                in = in.setVariable('x_km', d);
                in = in.setVariable('Rf',   r);
                in = in.setVariable('t0',   t0_case);
                in = in.setBlockParameter( ...
                    faultBlk, 'FaultA',      states{1}, ...
                    faultBlk, 'FaultB',      states{2}, ...
                    faultBlk, 'FaultC',      states{3}, ...
                    faultBlk, 'GroundFault', states{4});

                simIn(case_id) = in;
                meta(case_id, :) = {case_id, fault_defs{f,1}, d, r, ang, ...
                                    t0_case, fs, L_total, v_theory};
            end
        end
    end
end

out_dir = fullfile('..', 'dataset_out', 'cases');
if ~exist(out_dir, 'dir'), mkdir(out_dir); end

% Keep UseFastRestart 'off' so Distributed Parameters Line delay buffers update for each x_km
fprintf('Running parsim for %d cases across CPU workers...\n', case_id);
out = parsim(simIn, 'ShowProgress', 'on', 'UseFastRestart', 'off');

for k = 1:case_id
    t  = out(k).tout;
    Vs = out(k).Vs; Is = out(k).Is;
    Vr = out(k).Vr; Ir = out(k).Ir;
    save(fullfile(out_dir, sprintf('case_%04d.mat', k)), ...
        't', 'Vs', 'Is', 'Vr', 'Ir', '-v7');
end

T_meta = cell2table(meta, 'VariableNames', ...
    {'case_id','fault_type','fault_dist_km','fault_res_ohm','inception_deg', ...
     't0_sec','fs_hz','line_length_km','wave_vel_m_s'});
writetable(T_meta, fullfile('..', 'dataset_out', 'metadata.csv'));
fprintf('Complete: %d cases saved to ../dataset_out/\n', case_id);