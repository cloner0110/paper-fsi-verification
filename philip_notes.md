Feel free to push back on any of the comments below.

- **Page 27, paragraph before “Reference solution”:** Remove references to the sharp-edge filter of the released code and GitHub issue #756. Describe the numerical formulation and retain scientifically relevant sensitivity results. Throughout the manuscript, avoid references to software releases, GitHub issues and the chronology of software development.

- **Page 27, mesh selection for FSI1–FSI3:** Explain why FSI1 uses block-structured meshes while FSI2 and FSI3 use Gmsh meshes. The motivation was to achieve finer local resolution for accurate lift and drag predictions in FSI2 and FSI3. However, given the identical geometry, consider using the Gmsh approach for FSI1 as well if rerunning the study is computationally inexpensive. Otherwise, justify retaining the different mesh families.

- **Page 28, FSI3 reference solution:** The statement concerning the averaging window refers to “an earlier mesh family”. Avoid references to superseded meshes and numerical configurations throughout the paper. Repeat the sensitivity check using the reported mesh family if inexpensive; otherwise, consider omitting the statement.

**Page 28, end of the second paragraph of “Reference solution”:** Clarify that the estimated uncertainties of 3–5% are indicative of the observed inter-level variation, not estimates of the true discretisation error. In particular, the systematic increase in lift amplitude with refinement, together with any continuing temporal drift in the Featflow lift amplitude, may preclude a meaningful estimate of its accuracy. Check the published histories and qualify the statement accordingly.

**Page 28, Table 8 caption:** Replace “\(u_x\), corner-limited, not extrapolated” with clearer wording, such as “\(u_x\) is not extrapolated owing to the influence of stress singularities at the flag-tip corners.”

**Page 29, FSI3 verification results:** The coupling-tolerance and time-step sensitivity studies refer to an earlier build employing the acceleration-only interface pressure condition. Repeat these studies using the numerical formulation and settings of the reported simulations. The conclusion that the inter-level differences are predominantly attributable to spatial discretisation error should be supported by results obtained with the same numerical methods. Remove references to earlier builds and superseded configurations.

**Page 29, FSI3 verification results:** Remove the discussion of the earlier L2 mesh, its incomplete corner refinement and comparisons with superseded mesh configurations. Consistent refinement of all prescribed mesh sizes is already described on page 27. Replace the awkward phrase “material error sources” with clearer numerical terminology. Retain the scientifically relevant discussion of stress singularities, mesh realisation sensitivity and non-monotonic convergence, but support the conclusions using the mesh family actually reported in the paper.

**Section 5.2.3, flexible-bottom cavity, COMSOL results:** Resolve the highlighted pending text and confirm whether Emad Tandis has supplied the complete normal-flow outlet mesh refinement study. If not, follow up with him. Assuming the normal-flow outlet is consistent with the benchmark definition, report only this configuration and remove references to the default outlet. Update the numerical results and all corresponding statements and tables throughout the manuscript.

**Section 5.2.3, Verification results:** Simplify the discussion comparing the extrapolated \(F_y\) values with the respective GCIs. Explicitly identify which solutions are being compared and report the percentages directly rather than expressing them as multiples of the GCIs. Remove the awkward and insufficiently substantiated statement that the COMSOL difference “lies on the COMSOL side”. Revise this discussion once the final COMSOL normal-flow outlet results are available.

**Section 5.2.3, Table 10:** Reconsider the designation of SU2–CalculiX as the primary reference and FEniCSx as supporting evidence. The FEniCSx monolithic solution exhibits convergence orders closer to the expected second order for both quantities. Assess their respective discretisation uncertainties and consider adopting FEniCSx as the primary reference or treating both independent solutions as references of comparable standing.

**Page 32, Key findings:** Retain a brief discussion of the 4.3% displacement discrepancy with Tuković et al., given that they introduced the benchmark. Note that independent solutions and simulations using the original code agree closely with the present results. However, the reason for the discrepancy with the published displacement remains unidentified. Avoid unnecessary forensic detail or implying that an error in the original formulation has been established.

**Section 5.3.1, Turek–Hron FSI2:** Remove the statement that the build predates the sharp-edge filter, whose effect was not tested. Resolve this inconsistency by selecting a definitive numerical formulation and repeating the simulations where necessary. More generally, employ a consistent numerical formulation throughout the verification suite. Any case-specific departures or optional numerical treatments should be explicitly justified on scientific grounds, rather than reflecting the history of software development.

**Section 5.3.1, FSI2:** Repeat the iterative and temporal error sensitivity studies currently described as using an earlier build and the acceleration-only interface pressure condition. These checks must employ the same numerical formulation and software version as the reported benchmark solutions. Restarting from an established periodic solution over a sufficiently representative interval may reduce the computational cost.
Apply this requirement throughout the verification suite. Since the paper aims to provide reliable benchmark solutions, rather than merely benchmark problem definitions, demonstrating that iterative and temporal errors are sufficiently small for the actual reported solutions is fundamental to its scientific credibility.

**Mok benchmark, Kratos reference solution:** Report only the Kratos results obtained using the outlet boundary condition consistent with the benchmark definition. Confirm that the zero-gradient outlet refinement study is complete, update the reference values and remove the discussion of the alternative outlet formulation and the pending-data note.

Use of the word "solids4foam:: The solver is already established as solids4foam, so naming it here and it test case sectgions is unnecessary and inconsistent with the other sections.

Mok: "; the full interface pressure condition changes the QoIs by at most 0.16% (162 trough), decreasing with the mesh." => the full condition is the primary condition - if appropriate, you can mention the effect of the simpler condition but generally it is not needed so there is no need to mention the zero gradient condition at all

- **Mok benchmark, reference comparison:** Revise the discussion around “These differences are of the size of the outlet effect”. The published literature values have substantial uncertainties, whereas the present solution and the independent Kratos solution agree closely. Make this distinction clear and compare solutions using consistent boundary conditions.

- **Mok benchmark, mesh quality:** Confirm whether the reported inverted faces on the \(96^2\) and \(128^2\) meshes persist with the corrected mesh-motion configuration. If so, resolve the problem, potentially by including the inlet, outlet and other walls in the inverse-distance diffusivity calculation. Given the low computational cost, repeat the affected simulations and establish their convergence with valid meshes. Remove references to diagnostic runs employing the zero-gradient interface pressure condition, which is not the formulation being verified.

**Section 5.3.3, Beam in cross-flow:**
- Remove the claim that this is the only steady three-dimensional case involving flow around a solid obstacle, since the Hessenthaler Phase I benchmark also falls into this category. Review similar claims of uniqueness throughout the manuscript for accuracy and scientific relevance.
- Emphasise that this is a demanding spatial verification benchmark, requiring substantial mesh refinement to obtain accurate displacement and force predictions.
- Reconsider the use of the zero-gradient interface pressure condition, given the full condition employed elsewhere. The sensitivity checks on two coarse meshes at \(t=1\) s do not establish its influence on the reported steady-state solutions.
- Simplify the discussion of the erroneous published inlet velocity. Retain the correction confirmed by Richter, but avoid repeating the same finding across multiple paragraphs.

**Section 5.3.4, Blob in treacle:** Replace “The published values do not apply to the redefined case” with a clear explanation that the published results employ a different constitutive model and are therefore not directly comparable. Avoid presenting the benchmark definition as a chronology of preliminary numerical investigations.

**Section 5.3.4, Blob in treacle:** Remove the statement concerning the Kratos contributor's prior knowledge of the displacement results. Unless a formal blind comparison was part of the study methodology, this detail is unnecessary.

Throughout the manuscript, remove statements concerning whether contributors were blinded to other numerical results. The scientific value of independent solutions should be established through their independent formulations, discretisations and convergence studies, rather than whether contributors had prior knowledge of reference values.

**Section 5.3.4, Blob in treacle:** Reconsider the designation of Kratos as the primary reference and FEniCSx as supporting evidence. Treat both independent solutions on equal footing unless there is a clear numerical justification for prioritising one. Review similar classifications throughout the manuscript.

Throughout the manuscript, treat independent numerical solutions on equal footing unless there is a clear scientific justification for designating one as the primary reference. Any such distinction should be based on consistency with the benchmark definition, demonstrated convergence and quantified numerical uncertainty, rather than historical considerations or closer agreement with our results.

**Section 5.3.4, Blob in treacle, Reference solution:** Simplify the discussion of the Kratos outlet conditions. Wherever possible, report independent solutions employing equivalent boundary conditions. If a discrepancy is unavoidable, briefly explain and quantify its influence without describing the history of alternative configurations.

**Section 5.4, No qualified independent reference (category D):** Clarify that the primary purpose of including the Hessenthaler flap is numerical verification through refinement studies, with comparison against experimental measurements providing additional validation evidence. Throughout the manuscript, maintain this distinction and ensure that the discussion reflects numerical verification as the primary objective of the study.

**Section 5.4.1, Three-dimensional pressure-pulse tube:**
- **Boundary conditions:** Explicitly specify the outlet velocity boundary condition for completeness and consistency with the other benchmarks.
- **Simulation duration:** Clarify that the simulations extend to 20 ms to capture the reflected wave, whereas the reported QoIs characterise the incident wave before reflection.
- **Mesh description:** Introduce the three-dimensional quarter-domain discretisation before explaining its purpose of testing a curved, non-conformal interface.
- **Interface pressure:** Employ the full interface pressure condition (6) throughout the primary verification study. Retain the acceleration-only comparison only if scientifically informative.
- **Constitutive model:** Perform the temporal, iterative and coupling sensitivity studies using the St Venant–Kirchhoff wall adopted for the benchmark. Present the influence of the alternative constitutive model as a separate investigation.
- **Independent reference:** Investigate extending the Kratos study to finer meshes. Given that submission is several weeks away, this may be feasible and could improve the reference classification.
- **Axisymmetric meshes:** Explain the wedge-based representation of axisymmetry when first introduced in the manuscript. Consider an additional L5 wedge simulation to strengthen the convergence evidence at relatively low computational cost.
- **Pressure oscillations:** Clarify whether the oscillations have been established to be numerical artefacts. Sensitivity to discretisation alone does not conclusively demonstrate this.
- **Literature discrepancy:** Replace “solids4foam lowers its peak” with wording focused on the numerical method. Remove the distracting finite element versus finite volume comparison unless directly relevant to the conclusions.
- **Pressure pulse:** Quantify the influence of the switch-off ramp using the computationally inexpensive axisymmetric meshes rather than leaving it as a hypothetical explanation for the remaining discrepancies.
- One additional minor point: the verification results labelled **“Space”** involve simultaneous spatial and temporal refinement. I would label this as combined refinement, consistent with the paper's stated methodology.

**Section 5.4.2, Hessenthaler flap:**
- Remove the reference to the immersed-boundary simulation [79] unless its results are directly relevant to the present verification study. Apply the same principle to incidental literature references throughout the manuscript.
- Reduce the prominence of the comparison between the full and acceleration-only interface pressure conditions. Present the full condition as the adopted numerical formulation and retain the alternative condition only as a concise sensitivity result, if scientifically informative.
- Clarify the solid-mesh sensitivity study. Ideally, perform it using one of the reported fluid meshes to quantify the influence of solid discretisation independently. Avoid implying that the fluid and solid discretisation errors are additive.
