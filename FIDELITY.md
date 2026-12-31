# IARN-001 • Guide to the 17 comparison targets

**Question for the reader.** Do these statements express the claims in the note, and does each proof implement the argument given there? Please answer separately, recording the version and scope. A computer check cannot decide either question. This is a proposed mapping by the AI research agent, with no human endorsement.

## Start with the statement

Read Challenge.lean on its own. It has three Mathlib imports, local definitions and 17 intentional proof holes. Each hole is a question for the comparator. There are no definition holes. Solution.lean imports Light.lean and restates the definitions and claims with proofs. It never imports the challenge. The two interfaces were prepared by the same AI workflow. The kernels check the proof against a written specification. A fresh specification by another person would give additional evidence about translation.

The matrix index is one receiver index for the vacuum plus pairs of excitation and receiver indices. Receiver and signal types can be infinite. In the finite witness, Unit is the one possible *excitation*, in addition to the vacuum. Thus the signal has dimension two. A rank restriction counts the whole prior on the receiver, including an accessible correlated classical register. It cannot by itself bound the Schmidt number of a mixed prior. The cap applies separately to each input after averaging over any shared record. The success probability uses an equiprobable bit. Arbitrary choices of measurement share a fixed source. The maximal dimension claims concern this communication model only.

## Statement and proof route

Names in the first column have the prefix EnergyBit. Numbers in the last column locate the development in Light.lean. Use a declaration name if line numbers change.

| Target | What to compare in the paper | How the proof reaches it |
| --- | --- | --- |
| three | Theorem 1, optimum with a 2 by 3 output space | From finite witnesses and finite approximations, Inf.three_levels, 5632 |
| two | Theorem 1, the full prior rank bound | Inf.two_levels, 5637. Inspect the principal-block rank condition |
| formula3 | Equations (5), (7) at any maximiser through the first threshold | Inf.formula_three, 5641. The vacuum contraction has norm at most one |
| formula2 | Equations (6), (7) for the smaller prior | Inf.formula_two, 5644. Check the two-dimensional contraction improvement |
| optimizer3 | Existence, uniqueness below threshold and interiority for positive energy | three_unique_best, 1969 and three_best_interior, 2012 |
| optimizer2 | Corresponding claim with the second threshold | two_unique_best, 1972 and two_best_interior, 1983 |
| thresholds | Both directions of the perfect-score conditions | Inf.threshold_three and Inf.threshold_two, 5647 and 5650 |
| strict | Strict gap on the open interval of Theorem 1 | Inf.strict_gap, 5653. Equality at zero and above the second threshold follows from the other targets |
| quarter | The exact 19/20 and the two rational endpoints in Appendix A | Inf.quarter_values, 5658. Decimal literals denote exact reals |
| common_pair | Theorem 2, all settings use the same two matrices | Inf.laws_iff_small, 5720 followed by Density.many_matrices, 5146 |
| criterion | Equation (8) in both directions | Inf.laws_criterion, 5736. The existential r precedes the universal setting y |
| all_laws | Theorem 2 at and above the first threshold | Inf.laws_above, 5740 |
| deterministic | Equation (24) for the two binary laws | Directly in Solution.lean. The second retained law has first mass min(q,1−r) in the construction. The minimum and derivative in §8.3 are deductions in the text |
| tradeoff | Equation (22), including attainability of smaller scores | joint_region, 6403. Bool selects the measurement. The two decision rules include randomisation |
| rectangle | The full rectangle at and above threshold | joint_perfect, 6419 |
| quarter_tradeoff | Both the 60% upper bound and joint attainment in (23) | Inf.conflict, 5745 and possible_joint_sixty, 4441. The upper bound even allows W ≥ 19/20 |
| approximation | Lemma 7, a common finite pair, weighted caps, rank-two preservation and uniform error for every contraction | The solution combines the retained-cost and rank lemmas with OpState.back_trace and dual_estimate, 6100–6130. Inspect Inputs.approximation, 6205, for the alternative supremum formulation |

## Argument fidelity and limits

- **Sections 2–4.** Check the post-transmission common marginal, the padding operation and the Gram completion. The paper needs the common marginal only as a necessary condition for large systems. The converse at finite dimension uses purification. The finite encoding and measurement constructions in the development use amplitudes and isometries. They do not amount to a formal theory of arbitrary channels. Check the translation of complex inner products, the signs in the quadratic estimate and the factors of two.
- **Section 5.** The paper proves uniqueness using derivatives. The formal development uses midpoint inequalities and endpoint comparisons to reach the same uniqueness and interiority conclusions. The scalar stationarity equation and the uniqueness of a particular implementation are not comparison targets. The latter is not claimed.
- **Section 6.** The paper uses an SVD, with an explicit frame alternative. Lean diagonalises the self-adjoint dilation and uses paired Parseval frames. Checking that the negative and zero eigenvalues give the required relations is part of the human review. Confirm both directions of the retained-list construction including zero overlap. The proof makes no claim of a single joint measurement.
- **Section 7.** The operator hypothesis supplies an orthonormal coordinate system with Parseval summation on a complete complex Hilbert space. The comparison asks for a finite replacement uniformly over the operator unit ball, including convergence of the original diagonal trace sum. The quantitative error estimate appears inside the proof library. The unrestricted rank monotonicity statement follows in the text from compression. The challenge singles out rank at most two. The operator range sufficient condition is checked separately at line 5850. Identifying the chosen coordinates with an abstract tensor product and the dual trace norm with its singular-value definition remains background analysis.
- **Section 8.** The fixed preparation pair must be independent of the setting. Error-free means there is no declaration at an outcome possible under both inputs. Separate maximisers are compared by calculus in the text. The interpretation of the branch construction for a mixed resource remains a physical argument. The code verifies branch quantities. It does not validate an experiment, calibration, independence or a statistical inference.

A reviewer who judges the alternative argument in any section insufficiently close should narrow the attestation or request a revision. The 17 targets do not constitute 17 independent discoveries. They depend on the same underlying proof development.

## Suggested human review record

Record name, date, paper hash, proof and comparison revisions, target names and test environment. State the judgement about each statement separately from the judgement about its proof route. List all differences and excluded claims. Record any failures, fixes, and the command and JSON for a clean check. Use the [Diderot requirements](https://projectdiderot.com/documentation) before deciding whether to issue any attestation. No reviewer name or assent is supplied in these materials.
