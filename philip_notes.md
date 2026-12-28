Feel free to push back on any of the comments below.

**Section 6.1:**
- Remove the reference to the effect of regenerating the FSI3 mesh. This comparison involves a superseded mesh configuration and does not isolate mesh regeneration as an independent source of error. The non-monotonic convergence of \(u_x\) is sufficient to support the argument here.
- Remove the reference to the earlier four-level FSI1 study employing the standard solid discretisation. Base the discussion on the primary verification studies presented in the manuscript rather than superseded numerical configurations.

**Section 6.2:**
- Revise the opening statement to reflect that iterative errors are generally small relative to discretisation errors for the tolerances adopted in the reported studies. Distinguish this from the sensitivity to insufficiently tight tolerances. Retain any demonstrated exceptions, such as the iterative-error floor in the blob-in-treacle temporal convergence study.
- Clarify that the additional amplitude loss occurred when employing the alternative zero-gradient interface pressure condition, not with the numerical formulation adopted for the benchmark. Avoid wording that implies this is an inherent deficiency of IQN-ILS.

**Conclusions:** Update the statement regarding first-order pressure convergence to reflect the latest manufactured-solution investigations in Section 5.1.3. The cause is no longer entirely unidentified. Distinguish between the identified sources of error and the remaining first-order contribution.