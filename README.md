# Non-D-finiteness for permutations avoiding 1234 and 1324

**Chen Yanxi** · Lean 4.35.0 · [Release v1.1.1](https://github.com/yxchen-leo/permutation-non-d-finiteness/releases/tag/v1.1.1) · [Manuscript](https://github.com/yxchen-leo/permutation-non-d-finiteness/blob/5c4ce503174684a1e0e746f480b6292f18fe021a/output/pdf/PermutationAvoidance.pdf) · [Complete development](https://github.com/yxchen-leo/permutation-non-d-finiteness/tree/5c4ce503174684a1e0e746f480b6292f18fe021a)

[Statement file](lean/Challenge.lean) · [Solutions](lean/Solution.lean) · [Comparator](lean/comparator.json) · [Metadata](formalization.yaml) · [Paper correspondence](https://github.com/yxchen-leo/permutation-non-d-finiteness/blob/5c4ce503174684a1e0e746f480b6292f18fe021a/docs/theorem-map.md)

The ordinary generating function for all permutations avoiding 1234 and 1324 is not D-finite. Over any field of characteristic zero the counts satisfy no nonzero polynomial-coefficient linear recurrence on a tail and the series satisfies no nonzero linear differential equation with polynomial coefficients and polynomial right side.

[OEIS A053617](https://oeis.org/A053617) concerns the ordinary generating function of all permutations in the class. The [Left to Solve proof](https://github.com/lefttosolve2/open-math-agents/pull/294216) rules out a rational polynomial recurrence valid at every index. This revision of the [first version](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000035&version=1) includes the equivalence for any natural-valued sequence. It allows coefficients in any field of characteristic zero and recurrences valid only on a tail.

The paper uses a kernel equation and a pole argument. The Lean proof uses a different obstruction. The nonlinear question in [Conjecture 5.4](https://arxiv.org/pdf/1510.00269#page=22) remains outside these results.

## Compared statements

- `PermutationAvoidanceClaim.no_recurrence`. Theorem 1.1. No eventual recurrence over the rationals.
- `PermutationAvoidanceClaim.no_polynomial_rhs`. Theorem 1.1. No linear differential equation with polynomial right side over a field of characteristic zero.
- `PermutationAvoidanceClaim.not_d_finite`. Theorem 1.1. Non-D-finiteness of the original series over any field of characteristic zero.
- `PermutationAvoidanceClaim.no_field_recurrence`. Theorem 1.1. No eventual linear recurrence with polynomial coefficients over the same field.
- `PermutationAvoidanceClaim.original`. Section 1. The exact obstruction to rational P-recursiveness, beginning at n = 0.
- `PermutationAvoidanceClaim.dfinite_iff`. Proposition 9.1. D-finiteness over K is equivalent to a rational recurrence at every index.
- `PermutationAvoidanceClaim.eventual_iff`. Proposition 9.1. Equivalence with an eventual recurrence over K.
- `PermutationAvoidanceClaim.polynomial_rhs`. Proposition 9.1. Descent from polynomial right sides over K to rational recurrences.
- `PermutationAvoidanceClaim.complement`. Section 2. Exact count by complement and the open rectangle condition.
- `PermutationAvoidanceClaim.quadratic_mod_two`. Proposition 4.1. For the original counting series A(t), put H(x) = A((x/(1+x²))²). No nonzero polynomial P(x,y) over F₂ of degree at most two in y vanishes at the coefficientwise reduction of H(x) modulo two..
- `PermutationAvoidanceClaim.quadratic`. Proposition 4.1. For the original counting series A(t), put H(x) = A((x/(1+x²))²). No nonzero polynomial P(x,y) over the integers of degree at most two in y vanishes at y = H(x)..
- `PermutationAvoidanceClaim.hankel`. Lemma 8.1(2). Eventual vanishing of initial Hankel determinants implies rationality over a field.

Left to Solve uses a rational recurrence starting at zero. For natural counts this is equivalent to D-finiteness over any characteristic-zero field and to a recurrence with finitely many exceptions. The formal argument derives the transfer relation on coefficient arrays and works on smaller disks in the analytic step. The manuscript uses rational kernels and a pole argument. The stronger conjecture about nonlinear algebraic differential equations is outside the result.

## Verification

The only allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The independent statement file imports no proof modules. Its 12 placeholders specify the questions. The solution supplies the proofs. The configuration, sources of the proofs and pinned dependencies are identical to those in the linked release.

From the repository root, with Git and elan installed, run the following commands. The final command uses Linux with bubblewrap and user namespaces enabled.

```sh
cd lean
lake exe cache get
lake build Challenge Solution
lake comparator --config comparator.json
```

For additional axiom reports and portable replay, use the [verification instructions](https://github.com/yxchen-leo/permutation-non-d-finiteness/blob/5c4ce503174684a1e0e746f480b6292f18fe021a/docs/reproducibility.md) in the source release. The [workflow](.github/workflows/palomar.yml) calls the full Palomar mechanical preflight.

## Authorship and use

Chen Yanxi is the author and maintainer. OpenAI Codex assisted extensively in research, proof development, writing and validation. [Contributions](https://github.com/yxchen-leo/permutation-non-d-finiteness/blob/5c4ce503174684a1e0e746f480b6292f18fe021a/docs/contributions.md) and [formalization.yaml](formalization.yaml) record the sources, earlier results and model attribution. Independent peer review is unconfirmed and priority is unknown.

The contents of this branch are distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The manuscript retains its separate copyright.
