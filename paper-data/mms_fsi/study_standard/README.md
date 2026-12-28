# Manufactured FSI solution: standard settings (Section 5.1.3)

Settings: default (limited) face-flux time-derivative correction; fluid outer loop under residual control (1e-5) with 2 pressure
correctors; full interface pressure condition; deformed traction area at the face; flux-consistent outlet; mesh motion with
`quadratic inverseFaceDistance`; solid predictor; all-measure test at 1e-6. solids4foam `dd2c53ae3` (IQN-ILS: `0f36ec601`),
OpenFOAM v2512, GCC 11.5, UCD Sonic. The case generator is in `../case/` and `../study_2026-12/scripts/`.

| File in `results/` | Content |
|---|---|
| `coupled_runs.txt` | L2 errors, iterations and cost of every coupled run. Series: `V` standard settings; `G` the same with the full time-derivative correction (`backward 1`); `S` `V` with the `inverseDistance` mesh motion; `U` no residual control; `C1`-`C3` one change at a time from the earlier set-up `B`; `P`, `O1`, `O2` outer-corrector and tolerance studies. `-A` Aitken, `-R` Robin-Neumann. Rows marked `running` were stopped and are not used |
| `iqnils_runs.txt` | IQN-ILS, standard settings, without (`V-I`) and with (`V-I5`) reuse of the secants of five steps |
| `sextrap.csv`, `tdiff.csv`, `orders.txt` | spatial errors extrapolated in time, temporal differences, and orders (Table tab:mms_fsi) |
| `fluid_only.csv`, `size.txt`, `prediction.txt`, `truncation.txt` | time-step dependence of the momentum interpolation: fluid-only runs, stock pimpleFoam, its size, the frozen-coefficient test, and the residual of the exact fields |
| `pressure_layer.txt`, `interface_pressure.txt` | pressure error in the interface cell row, in the interior and on the interface faces |
| `alternation.txt` | step-to-step noise with and without the limiter |

`figure_standard.py results OUT.pdf` draws Figure fig:mms_fsi_convergence. `../study_2026-12/` holds the earlier study without
the time-derivative correction.

Limits: IQN-ILS was run in the combined refinement only; the origin of the first-order pressure error next to the interface is
not fully identified.
