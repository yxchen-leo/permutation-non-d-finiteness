# Theorem map

[Paper](../output/pdf/PermutationAvoidance.pdf) · [Statement file](../lean/Challenge.lean) · [All public results](lean-index.md) · [Machine-readable map](../formalization.yaml)

Lean proves Theorem 1.1 for the original avoidance counts. It excludes a recurrence even on a tail over any field of characteristic zero. Proposition 9.1 connects the rational recurrence in the catalogue with the ordinary generating series. The equivalences hold for arbitrary sequences of natural numbers.

## Which assertion is being answered?

Jay Pantone's 2015 [OEIS conjecture](https://oeis.org/A053617) concerns D-finiteness of the ordinary generating series of **all** permutations avoiding 1234 and 1324, including the empty permutation. The [Left to Solve statement](https://github.com/lefttosolve2/open-math-agents/blob/a5813c67a6761beba8f09a24fea851245583b759/statements/oeis-a053617.lean) excludes a rational recurrence beginning at zero. Its definitions and theorem type are preserved in [Encoding](../lean/PermutationAvoidance/Encoding.lean#L27) and [`OMA.S_oeis_a053617.main`](../lean/PermutationAvoidance/Obstruction.lean#L921). The [proof](https://github.com/lefttosolve2/open-math-agents/blob/c7333ff83be358c62c08d9e9b4812246af57a8ac/proofs/oeis-a053617.lean) was [merged](https://github.com/lefttosolve2/open-math-agents/pull/294216) on 17 December 2026. See the [source checksums](../verification/provenance.json).

The classical complex-field equivalence is [Stanley's Theorem 1.5](https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf#page=2). For natural counts, Proposition 9.1 identifies the rational formulation with D-finiteness over **any** characteristic-zero field and with an eventual recurrence over that field. Thus the source conjecture and the catalogue statement have the same truth value, with no assumptions about the first few terms. The linear conclusion does not decide [Conjecture 5.4](https://arxiv.org/pdf/1510.00269#page=22) on nonlinear algebraic differential equations.

## Twelve comparison statements

| Statement | Declaration and proof |
| --- | --- |
| Theorem 1.1. No eventual recurrence over the rationals | [`PermutationAvoidanceClaim.no_recurrence`](../lean/Solution.lean#L33) |
| Theorem 1.1. No linear differential equation with polynomial right side over a field of characteristic zero | [`PermutationAvoidanceClaim.no_polynomial_rhs`](../lean/Solution.lean#L38) |
| Theorem 1.1. Non-D-finiteness of the original series over any field of characteristic zero | [`PermutationAvoidanceClaim.not_d_finite`](../lean/Solution.lean#L43) |
| Theorem 1.1. No eventual linear recurrence with polynomial coefficients over the same field | [`PermutationAvoidanceClaim.no_field_recurrence`](../lean/Solution.lean#L49) |
| Section 1. The exact obstruction to rational P-recursiveness, beginning at n = 0 | [`PermutationAvoidanceClaim.original`](../lean/Solution.lean#L58) |
| Proposition 9.1. D-finiteness over K is equivalent to a rational recurrence at every index | [`PermutationAvoidanceClaim.dfinite_iff`](../lean/Solution.lean#L61) |
| Proposition 9.1. Equivalence with an eventual recurrence over K | [`PermutationAvoidanceClaim.eventual_iff`](../lean/Solution.lean#L68) |
| Proposition 9.1. Descent from polynomial right sides over K to rational recurrences | [`PermutationAvoidanceClaim.polynomial_rhs`](../lean/Solution.lean#L74) |
| Section 2. Exact count by complement and the open rectangle condition | [`PermutationAvoidanceClaim.complement`](../lean/Solution.lean#L88) |
| Proposition 4.1. For the original counting series A(t), put H(x) = A((x/(1+x²))²). No nonzero polynomial P(x,y) over F₂ of degree at most two in y vanishes at the coefficientwise reduction of H(x) modulo two. | [`PermutationAvoidanceClaim.quadratic_mod_two`](../lean/Solution.lean#L104) |
| Proposition 4.1. For the original counting series A(t), put H(x) = A((x/(1+x²))²). No nonzero polynomial P(x,y) over the integers of degree at most two in y vanishes at y = H(x). | [`PermutationAvoidanceClaim.quadratic`](../lean/Solution.lean#L110) |
| Lemma 8.1(2). Eventual vanishing of initial Hankel determinants implies rationality over a field | [`PermutationAvoidanceClaim.hankel`](../lean/Solution.lean#L116) |

The last two quadratic tests use series with finite support as polynomial coefficients. Over the integers this gives the rational-function statement by clearing the three polynomial denominators and the finitely many rational number denominators. The same clearing of polynomial denominators works modulo two.

## From the class to the obstruction

| Paper | Proof in the library |
| --- | --- |
| Lemma 2.1, Remark 2.2 and the path equations | [`Avoidance.count_good`](../lean/PermutationAvoidance/Encoding.lean#L119) counts by complements. [`Avoidance.valid_walk`](../lean/PermutationAvoidance/Encoding.lean#L662) translates the word conditions, [`Avoidance.reflection_eq`](../lean/PermutationAvoidance/Walks.lean#L101) handles the first common vertex and [`Avoidance.walk_sum`](../lean/PermutationAvoidance/Walks.lean#L318) recovers the series. |
| Proposition 3.1 | [`Avoidance.V_act`](../lean/PermutationAvoidance/Transfer.lean#L1056) conjugates the operator and [`Avoidance.layer_step`](../lean/PermutationAvoidance/Transfer.lean#L1068) is the transformed recurrence on entries. [`Avoidance.H_origin`](../lean/PermutationAvoidance/Parity.lean#L24) recovers the counting series. |
| Proposition 4.1 | [`Avoidance.rr_dvd`](../lean/PermutationAvoidance/Parity.lean#L91) and [`Avoidance.rr_rec`](../lean/PermutationAvoidance/Parity.lean#L99) control successive ratios. [`Avoidance.quad_mod_two`](../lean/PermutationAvoidance/Parity.lean#L202) and [`Avoidance.no_quadratic`](../lean/PermutationAvoidance/Parity.lean#L276) exclude a relation before and after lifting. |
| Section 5 and Lemma 6.1 | [`Avoidance.Layers.ang_eq`](../lean/PermutationAvoidance/Layers.lean#L321) and [`Avoidance.Layers.decomp`](../lean/PermutationAvoidance/Layers.lean#L1034) give the layer equation and a decomposition with a norm bound. The statement of the latter retains C ≥ 1. Its proof chooses the cutoff and C using the estimates for the update. |
| Proposition 7.1 and Corollary 7.2 | [`Avoidance.Layers.stem.descend`](../lean/PermutationAvoidance/Obstruction.lean#L664), [`Avoidance.Layers.stem.root`](../lean/PermutationAvoidance/Obstruction.lean#L767) and [`Avoidance.Layers.vanish`](../lean/PermutationAvoidance/Obstruction.lean#L881) yield [`Avoidance.Layers.H_local`](../lean/PermutationAvoidance/Obstruction.lean#L898). [`Avoidance.Arithmetic.to_along`](../lean/PermutationAvoidance/Arithmetic.lean#L1066) combines the radii. |
| Lemma 8.1 and Proposition 8.2 | [`Avoidance.Arithmetic.both_integral`](../lean/PermutationAvoidance/Arithmetic.lean#L192) proves entrywise integrality. The determinant identity in [`Avoidance.Arithmetic.hank_large`](../lean/PermutationAvoidance/Arithmetic.lean#L205) establishes the integral multiple in part (1) within the proof of the lower bound. [`Avoidance.Arithmetic.hank_rational`](../lean/PermutationAvoidance/Arithmetic.lean#L103), [`Avoidance.Arithmetic.determinant_test`](../lean/PermutationAvoidance/Arithmetic.lean#L315) and [`Avoidance.Arithmetic.differential_rat`](../lean/PermutationAvoidance/Arithmetic.lean#L494) provide rationality and coefficient estimates. |
| Proposition 9.1 | [`RecurrenceSeries.from_tail`](../lean/PermutationAvoidance/Recurrence.lean#L214) supplies the initial factors. [`RecurrenceSeries.coeff_transform`](../lean/PermutationAvoidance/Recurrence.lean#L154) identifies each coefficient of the operator, [`RecurrenceSeries.transform_nonzero`](../lean/PermutationAvoidance/Recurrence.lean#L173) tests a monomial and [`RecurrenceSeries.of_polynomial_rhs`](../lean/PermutationAvoidance/Recurrence.lean#L388) projects to the rationals. |
| Theorem 1.1 | [`Avoidance.Arithmetic.prec_system`](../lean/PermutationAvoidance/Arithmetic.lean#L1514) gives the differential system and [`Avoidance.Arithmetic.via_square`](../lean/PermutationAvoidance/Arithmetic.lean#L1539) the conditional obstruction. [`Avoidance.Layers.solved`](../lean/PermutationAvoidance/Obstruction.lean#L912) discharges its hypotheses for these counts. [Generating](../lean/PermutationAvoidance/Generating.lean) specializes Proposition 9.1. |

## Exact scope of the correspondence

| Passage | Evidence and limits |
| --- | --- |
| Sections 1 and 2, examples | The initial terms and the reading of 42513 are illustrations. Enumeration through length 11 is checked by Python. The general counting argument is formalized. |
| Section 3, rational kernels | The coefficient-array argument proves the required transformed equation. The displayed generating function calculation is an alternative on paper. The integer polynomial identity (3.5) has a separate exact check. |
| Sections 5 to 7, presentation of the field argument | The formal proof uses a coefficient norm and a projection to prove a local representation for every smaller disk. The intersection argument in Corollary 7.2 is expressed in terms of the common square root. The factorization of the displayed polynomial is also checked separately. |
| Section 8, analytic presentation | The common conclusions use different routes. The holomorphic pole argument and the precise constants in the displayed asymptotic estimate are on paper. Lean uses denominator clearing on smaller disks and quantitative coefficient bounds. |
| Section 9, equations over different fields | The equivalences and the descent for arbitrary polynomial right sides are formal. For the obstruction Lean also forms an Euler system directly from a hypothesized recurrence, with a constant component. |
| Section 10, tests and attribution | Test ranges describe separate computations. The conjecture for nonlinear algebraic differential equations is not a claim of this paper. |

[Proof outline](proof-outline.md) · [Reproduce](reproducibility.md) · [Verification](../verification/README.md)
