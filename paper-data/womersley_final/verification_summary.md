# womersleyTube verification summary

Errors are relative to the exact linear solution unless stated.

| Case | profile | flow_amp | flow_phase | wallMid_amp | wallMid_phase | speed | attenuation | wallQuarter_amp | wallThreeQuarter_amp | axialMid_amp | periodicity | Iter./step | Time (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| iqnils_m2_n100 | 4.98e-03 | 5.04e-04 | 1.08e-03 | -7.54e-04 | -2.33e-03 | -7.69e-05 | -4.19e-03 | -9.71e-04 | 2.61e-04 | 2.53e-03 | 1.70e-05 | 5.34 | 872 |
| robin_m1_n200 | 1.79e-02 | 6.10e-03 | 6.07e-03 | -1.04e-02 | -2.18e-03 | -2.33e-03 | -2.02e-03 | -6.88e-03 | -6.19e-03 | 1.13e-02 | 2.77e-05 | 17.70 | 930 |
| robin_m2_n50 | 6.19e-03 | -1.24e-03 | 1.48e-04 | 5.18e-03 | -6.11e-03 | 1.40e-03 | -1.30e-02 | 1.67e-03 | 5.72e-03 | 3.17e-03 | 6.68e-05 | 13.26 | 806 |
| robin_m2_n100 | 4.98e-03 | 5.03e-04 | 1.08e-03 | -7.60e-04 | -2.33e-03 | -7.91e-05 | -4.19e-03 | -9.75e-04 | 2.57e-04 | 2.53e-03 | 1.36e-05 | 11.71 | 1210 |
| robin_m2_n200 | 4.96e-03 | 9.28e-04 | 1.33e-03 | -2.29e-03 | -1.47e-03 | -4.63e-04 | -2.14e-03 | -1.69e-03 | -1.11e-03 | 2.35e-03 | 6.22e-06 | 15.04 | 2254 |
| robin_m2_n400 | 4.95e-03 | 1.03e-03 | 1.40e-03 | -2.68e-03 | -1.27e-03 | -5.61e-04 | -1.64e-03 | -1.87e-03 | -1.45e-03 | 2.31e-03 | 8.19e-06 | 13.93 | 3229 |
| robin_m4_n200 | 1.20e-03 | -3.18e-04 | 7.59e-05 | -2.48e-04 | -1.21e-03 | 1.59e-06 | -2.00e-03 | -3.41e-04 | 1.42e-04 | 1.20e-04 | 7.16e-06 | 12.70 | 9708 |

## Checks

- PASS: iqnils_m2_n100: last two periods differ by 1.70e-05 (within 0.0005)
- PASS: robin_m1_n200: last two periods differ by 2.77e-05 (within 0.0005)
- PASS: robin_m2_n50: last two periods differ by 6.68e-05 (within 0.0005)
- PASS: robin_m2_n100: last two periods differ by 1.36e-05 (within 0.0005)
- PASS: robin_m2_n200: last two periods differ by 6.22e-06 (within 0.0005)
- PASS: robin_m2_n400: last two periods differ by 8.19e-06 (within 0.0005)
- PASS: robin_m4_n200: last two periods differ by 7.16e-06 (within 0.0005)
- PASS: finest mesh (robin_m4_n200): velocity profile at L/2, max |error| / max |u| 1.20e-03 within 0.003
- PASS: finest mesh (robin_m4_n200): flow rate amplitude at L/2 -3.18e-04 within 0.003
- PASS: finest mesh (robin_m4_n200): flow rate phase at L/2 (rad) 7.59e-05 within 0.003
- PASS: finest mesh (robin_m4_n200): wall radial displacement amplitude at L/2 -2.48e-04 within 0.003
- PASS: finest mesh (robin_m4_n200): wall radial displacement phase at L/2 (rad) -1.21e-03 within 0.005
- PASS: finest mesh (robin_m4_n200): wave speed from the pressure along the tube 1.59e-06 within 0.003
- PASS: finest mesh (robin_m4_n200): attenuation rate, Im(k) -2.00e-03 within 0.01
- PASS: mesh: observed order 2.05 of the profile error at least 1.5
- PASS: mesh: observed order 2.05 of the flow_amp error at least 1.5
- PASS: mesh: observed order 1.99 of the wallMid_amp error at least 1.5
- PASS: mesh: observed order 2.01 of the speed error at least 1.5
- PASS: time step: observed order 2.05 of the flow_amp (finest three steps) at least 1.7
- PASS: time step: observed order 1.92 of the flow_phase (finest three steps) at least 1.7
- PASS: time step: observed order 1.97 of the wallMid_amp (finest three steps) at least 1.7
- PASS: time step: observed order 2.07 of the wallMid_phase (finest three steps) at least 1.7
- PASS: time step: observed order 1.97 of the speed (finest three steps) at least 1.7
- PASS: time step: observed order 2.04 of the attenuation (finest three steps) at least 1.7
  - time error at 200 steps per period: wall amplitude 3.89e-04, wave speed 9.81e-05
- PASS: IQN-ILS (iqnils_m2_n100): velocity profile at L/2, max |error| / max |u| 4.98e-03 within 0.006
- PASS: IQN-ILS (iqnils_m2_n100): wall radial displacement amplitude at L/2 -7.54e-04 within 0.003
- PASS: IQN-ILS (iqnils_m2_n100): wave speed from the pressure along the tube -7.69e-05 within 0.003
- PASS: Robin (robin_m2_n100): velocity profile at L/2, max |error| / max |u| 4.98e-03 within 0.006
- PASS: Robin (robin_m2_n100): wall radial displacement amplitude at L/2 -7.60e-04 within 0.003
- PASS: Robin (robin_m2_n100): wave speed from the pressure along the tube -7.91e-05 within 0.003
- PASS: Robin and IQN-ILS agree on the velocity profile at L/2, max |difference| / max |u| to 1.05e-06 (within 0.001)
- PASS: Robin and IQN-ILS agree on the flow rate amplitude at L/2 to 7.37e-07 (within 0.001)
- PASS: Robin and IQN-ILS agree on the flow rate phase at L/2 (rad) to 1.04e-06 (within 0.001)
- PASS: Robin and IQN-ILS agree on the wall radial displacement amplitude at L/2 to 5.90e-06 (within 0.001)
- PASS: Robin and IQN-ILS agree on the wall radial displacement phase at L/2 (rad) to 2.17e-07 (within 0.001)
- PASS: Robin and IQN-ILS agree on the wave speed from the pressure along the tube to 2.19e-06 (within 0.001)
- PASS: Robin and IQN-ILS agree on the attenuation rate, Im(k) to 1.63e-07 (within 0.001)
  - mean coupling iterations per step: 5.34 (IQN-ILS), 11.71 (Robin); run time 872 s and 1210 s

## Observed orders

Unsigned errors (profile): from the errors of the two finest runs. Signed errors: from the differences between the three runs, which cancel the error shared by the series, such as the time error of the mesh study. Time-step series of more than three runs give one order per three successive steps.

| Series | Quantity | Errors | Order |
|---|---|---|---:|
| mesh | profile | 1.79e-02, 4.96e-03, 1.20e-03 | 2.05 |
| mesh | flow_amp | 6.10e-03, 9.28e-04, -3.18e-04 | 2.05 |
| mesh | flow_phase | 6.07e-03, 1.33e-03, 7.59e-05 | 1.91 |
| mesh | wallMid_amp | -1.04e-02, -2.29e-03, -2.48e-04 | 1.99 |
| mesh | wallMid_phase | -2.18e-03, -1.47e-03, -1.21e-03 | 1.42 |
| mesh | speed | -2.33e-03, -4.63e-04, 1.59e-06 | 2.01 |
| mesh | attenuation | -2.02e-03, -2.14e-03, -2.00e-03 | – |
| time step | flow_amp | -1.24e-03, 5.03e-04, 9.28e-04, 1.03e-03 | 2.04, 2.05 |
| time step | flow_phase | 1.48e-04, 1.08e-03, 1.33e-03, 1.40e-03 | 1.85, 1.92 |
| time step | wallMid_amp | 5.18e-03, -7.60e-04, -2.29e-03, -2.68e-03 | 1.96, 1.97 |
| time step | wallMid_phase | -6.11e-03, -2.33e-03, -1.47e-03, -1.27e-03 | 2.14, 2.07 |
| time step | speed | 1.40e-03, -7.91e-05, -4.63e-04, -5.61e-04 | 1.94, 1.97 |
| time step | attenuation | -1.30e-02, -4.19e-03, -2.14e-03, -1.64e-03 | 2.11, 2.04 |

PASSED
