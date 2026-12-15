# Theorem map

[Manuscript](../output/pdf/PermutationAvoidance.pdf) · [Lean project](../lean/README.md) · [Machine-readable map](../formalization.yaml)

All three assertions of Theorem 1.1. The original pattern counts, the eventual recurrence obstruction over the rationals and the formal power series statements over arbitrary characteristic-zero fields are included.

## Independent targets

[Challenge.lean](../lean/Challenge.lean) specifies 3 obligations. It imports Mathlib only. The corresponding declarations below are the proofs in [Solution.lean](../lean/Solution.lean). The checker compares types and referenced definitions in separate environments. The [configuration](../lean/comparator.json) permits no changes to definitions.

| Paper statement or proof step | Declaration and source |
| --- | --- |
| Theorem 1.1, no eventual polynomial recurrence over the rationals | [`PermutationAvoidanceClaim.no_recurrence`](../lean/Solution.lean#L33) |
| Theorem 1.1, polynomial right sides over fields of characteristic zero | [`PermutationAvoidanceClaim.no_polynomial_rhs`](../lean/Solution.lean#L38) |
| Theorem 1.1, non-D-finiteness | [`PermutationAvoidanceClaim.not_d_finite`](../lean/Solution.lean#L43) |

## Other audited declarations

Each of these 13 declarations is also checked for its axioms and included in the exported solution. A reference to a section identifies the part of the argument that the declaration supports. It does not imply that all text or calculations in that section have been formalized.

| Paper statement or proof step | Declaration and source |
| --- | --- |
| Section 2, the word and walk conditions agree | [`Avoidance.valid_walk`](../lean/PermutationAvoidance/Encoding.lean#L662) |
| Section 2, subtraction of invalid and reflected pairs | [`Avoidance.reflection_eq`](../lean/PermutationAvoidance/Walks.lean#L101) |
| Section 2, generating sum for the paths | [`Avoidance.walk_sum`](../lean/PermutationAvoidance/Walks.lean#L318) |
| Section 4, identification of the transformed series | [`Avoidance.H_eq`](../lean/PermutationAvoidance/Parity.lean#L22) |
| Section 4, nonrationality after reduction modulo two | [`Avoidance.parity_nonrational`](../lean/PermutationAvoidance/Parity.lean#L43) |
| Proposition 4.1, exclusion of quadratic relations | [`Avoidance.no_quadratic`](../lean/PermutationAvoidance/Parity.lean#L276) |
| Sections 8 and 9, arithmetic obstruction via a square root | [`Avoidance.Arithmetic.via_square`](../lean/PermutationAvoidance/Arithmetic.lean#L1539) |
| Section 7, local decomposition on each smaller disk | [`Avoidance.Layers.H_local`](../lean/PermutationAvoidance/Obstruction.lean#L898) |
| Section 9, recurrence obstruction | [`Avoidance.Layers.solved`](../lean/PermutationAvoidance/Obstruction.lean#L912) |
| Section 1, the original benchmark recurrence statement | [`OMA.S_oeis_a053617.main`](../lean/PermutationAvoidance/Obstruction.lean#L921) |
| Theorem 1.1, obstruction after any finite initial segment | [`A053617.no_eventual_recurrence`](../lean/PermutationAvoidance/Generating.lean#L29) |
| Theorem 1.1, inhomogeneous polynomial obstruction | [`A053617.no_polynomial_rhs`](../lean/PermutationAvoidance/Generating.lean#L187) |
| Theorem 1.1, homogeneous differential obstruction | [`A053617.not_d_finite`](../lean/PermutationAvoidance/Generating.lean#L228) |

## Scope and separate calculations

The formal proof uses coefficient arrays for the transfer relation and denominator clearing on smaller disks. The paper uses equivalent rational kernels and a pole argument. The conjecture on nonlinear algebraic differential equations is outside the result.

| Paper material | How to check it |
| --- | --- |
| Sections 2, 3 and 7, numerical and algebraic checks | The finite tables and the alternative cleared rational identity are reproduced separately. The formal proof derives the transfer relation on coefficient arrays. |

Exact polynomial arithmetic checks the transfer identity and the kernel factorization. Direct enumeration through length 11, independent counts through degree 40 and parity tests provide finite checks of the derivation.

See [computation notes](../computations/README.md) and the [verification record](../verification/README.md).
