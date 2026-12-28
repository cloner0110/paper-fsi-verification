# Collapsible channel: results of Section 5.2.1

Robin-Neumann, full interface pressure condition, all-measure test, dt = 0.00625 s, solid 160x8 cubic, mesh motion with
`quadratic inverseFaceDistance`; solids4foam `dd2c53ae3`, OpenFOAM v2512, GCC 11.5, UCD Sonic, serial. Every run starts from
the Poiseuille flow (checked from the first Courant number). The oomph-lib references are in `../collapsible_mesh_study/`.

| File | Content |
|---|---|
| `F1.dat` to `F4.dat` | wall-midpoint histories on L1-L4, tolerance 1e-4 (Figure fig:collapsible_mesh, Table tab:refvals_collapsible) |
| `F1_dt40.dat`, `F1_dt80.dat`, `F1_dt320.dat` | L1 at dt = 1/40, 1/80 and 1/320 s |
| `F3_all3.dat`, `F3_all5.dat`, `F3_all5tight.dat`, `F3_all6tight.dat` | L3 at tolerances 1e-3, 1e-5, and 1e-5 and 1e-6 with the solid and fluid solvers tightened |
| `mesh_table.csv`, `time_table.csv`, `tolerance_table.csv` | differences, orders, extrema and iterations; the series used in the paper is `ifd_all4` (`paper`: the either-measure series of `../collapsible_mesh_study/`; no `ifd_` prefix: `inverseDistance` mesh motion) |
| `iqn_vs_rn.csv` | IQN-ILS against Robin-Neumann, L1-L4, three wall densities. IQN-ILS: solids4foam `0f36ec601`, secants of three steps reused |
| `viscous_term.csv` | effect of the interface pressure condition, 3 200 cells, dt = 0.025 s. Rows named `stored` include runs that started from a fluid at rest and are not used |
| `density_shift.csv`, `oomph_density/` | shift of the oomph-lib solution with the wall density, and its histories at dt = 0.003125 and 0.0015625 s |

Percentages are of the peak of the extrapolated oomph-lib solution, 0.216 m.

Limits: the temporal error is measured on L1 only; each IQN-ILS case was run once.
