# Pressure next to the interface: cause of the first-order error (Section 5.1.3)

Fluid-only and coupled runs of the manufactured solution that trace the first-order pressure error in the row of cells next to
the interface. solids4foam `a6f2679ae` with the two optional corrections in `patches/`; OpenFOAM v2512; macOS and UCD Sonic.

- `patches/`: the corrections. `nonOrthogonalCorrection` adds the tangential increment to the boundary pressure on non-orthogonal
  cells; `faceSurfaceGradient` evaluates the wall-normal derivative of the normal velocity at the wall face. Both are off by
  default and are **not** used for the results of the paper's tables.
- `results/`: errors and orders per region (interface row, interface faces, interior, all cells), the truncation of the exact
  fields in the discrete operators, and the comparison with the unmodified pimpleFoam.
- `scripts/`: set-up and analysis. Paths to the work directory are placeholders.

Main numbers, coupled, n = 128, Robin-Neumann: error of the pressure in the interface row 3.90e-3 without and 8.5e-4 with both
corrections; order of the pressure over all cells 1.74 and 1.78.

Limits: no coupled run on n = 256, and no combined refinement, with the corrections; the pressure correction needs a Gauss
pressure gradient.
