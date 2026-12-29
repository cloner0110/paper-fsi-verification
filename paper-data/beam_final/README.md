# Beam in cross-flow (Table `tab:beam_seq`)

solids4foam `5456df797`, OpenFOAM v2512, GCC 11.5 `-O3`, UCD Sonic. Full interface pressure condition, all-measure coupling test, `quadratic inverseFaceDistance` mesh-motion diffusivity, residual control of the fluid outer loop. Coupling tolerance 1e-5 with an absolute floor of 1e-12 m; each FSI run starts from the converged flow around a rigid plate.

- `seq.csv`: corrected inflow (0.2 m/s peak), L1-L4; `seq_printed.csv`: printed inflow (0.3 m/s peak), L1-L3. Displacement of point A (m) and force on the full plate (N), means over the last 0.5 s.
- `rigid_plate.txt`: force on a rigid plate with a zero gradient (zg) and the full pressure condition, mesh factors 1-4 (f1 = L1, f2 = L2, f4 = L3).
- `L3_*`, `L4_*`: histories of the corrected inflow. One of 800 L4 steps was accepted just above the floor.
