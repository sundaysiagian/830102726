# 04 — PPA_03b AHP Appendix (EL4090) — digest for B200

Source: `PPT Edunex\1772419776957_EL4090_PPA_03b_AHPAppendix.pdf` (8 pages = textbook Appendix B "Decision Making with Analytical Hierarchy Process", book pp. 231–238; text-only with tables, read in full). Page references below are book page numbers.

**Relevance in one line: almost none of this bears on B200.** It is a tutorial on the decision-matrix method used for *solution selection* (B100-B / PPA03a), and B100 Rev 2 already applied it (S2 Self-Optimizing Control 0,403 vs RTO 0,353 vs setpoint scheduling 0,243). B200 does not repeat or re-justify that choice.

## What it says
- **AHP/decision matrix (p.231–232):** criteria (rows) with weights ω_i, alternatives (columns) with ratings α_ij, score S_j = Σ ω_i α_ij (eq. B.1). Five steps: determine criteria → determine weights → rate alternatives → compute scores → review the decision.
- **Criteria first, alternatives second (p.232, p.237):** "The pitfall of identifying alternatives first is that the criteria may be selected to bias towards a particular alternative."
- **Weights (p.232–233):** pairwise comparison on the 1/3/5/7/9 scale (reciprocals for "less important", x_ij = 1/x_ji); inconsistency is common; weights from the **geometric mean of each row**, normalized to sum 1 (Table B.3).
- **Ratings (p.234–235):** use quantitative data where available; for minimise-type criteria use α = min[cost]/cost (eq. B.3); normalize ratings per criterion to sum 1 (otherwise criteria are implicitly re-weighted); for subjective criteria use pairwise comparison or a 1/5/9 rubric.
- **Hierarchical criteria (p.235–237):** sub-criteria compared within their group; sub-criterion ratings are weighted into the parent rating, then multiplied by the parent weight.
- **Review (p.235, p.237–238):** small score differences mean several alternatives are acceptable; check which subjective ratings drive the result and test sensitivity by varying weights/ratings.
- No rules or formats for B200, no assessment criteria, no list of common mistakes (aside from the criteria-before-alternatives pitfall).

## Where it matters for the other documents
- **B100:** already used (decision basis and weights). If supervisors question the choice at B200 review, the defence belongs to B100 Section "Pemilihan Solusi" and its AHP appendix (sensitivity of 0,403 vs 0,353 is a small margin — the appendix's own advice is to check subjective ratings and sensitivity).
- **B300:** the selected solution and its architecture are elaborated there; component selection can reuse the decision-matrix method with ratings taken from B200 spec margins.

## Implications for Bennaya's B200 (LNG Control)
1. **Do not carry AHP or the chosen solution (S2) into B200 spec text.** Specs stay solution-independent (PPA03a s.5); the AHP result may be mentioned at most once in 1.1 Ringkasan as context ("solusi terpilih pada B100 …"), or omitted.
2. **Use AHP's idea only indirectly:** the B100 need weights can order Tabel 2 (highest-priority needs first) and indicate which specs are acceptance-critical; no new weighting is required in B200.
3. **Spec margins matter for B300 selection:** the 0,403/0,353 margin means the verification criteria (e.g., SP1 energy gap ≤2%) must be tough enough to separate S2 from the runner-up in B500; no change to the spec itself.
4. **If the abbreviation list (1.4) includes AHP,** add it only if the term actually appears in the B200 text; otherwise leave it out to avoid unused entries.
