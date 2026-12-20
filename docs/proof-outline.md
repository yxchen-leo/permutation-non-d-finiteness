# Proof outline

[Read the manuscript](../output/pdf/PermutationAvoidance.pdf) · [Original question](https://oeis.org/A053617) · [Declaration index](theorem-map.md)

Let $a_n$ count the permutations of length $n$ avoiding both $1234$ and $1324$, with $a_0=1$. We prove that the ordinary generating function $A(t)=\sum_{n\ge0}a_nt^n$ is **not D-finite**.

Over any field of characteristic zero there is no nonzero linear differential equation with polynomial coefficients and a polynomial right side for $A(t)$. There is also no nontrivial linear recurrence with polynomial coefficients for the counts, even if it need hold only for sufficiently large $n$.

## Argument

1. Complementing values replaces 1234 and 1324 by 4321 and 4231. Two words record the colors in position and value order. Matching occurrences of a given color by rank recovers the permutation. Tail exchange counts the pairs of paths between marks.
2. After changing basis, only five consecutive total indices interact. Modulo two, the off-diagonal terms cancel in pairs. The orders of consecutive diagonal ratios increase while the degree bounds on a hypothetical relation stay fixed. This excludes every relation of degree at most two for the transformed series.
3. On each smaller disk we express the array through finitely many initial entries with convergent multipliers. A projection and the identities at two roots imply a representation over the field of quotients with one square root adjoined. Section 7 transfers sums only at contracted arguments.
4. A differential system over the rationals would give Hankel determinants too small to be nonzero after clearing denominators. Rationality of the two components of the transformed series would contradict the preceding degree obstruction.
5. [Proposition 9.1](../paper/sections/09-conclusion.tex) relates the four formulations. It uses the Euler derivative to equalize rising factorials and a rational functional to descend coefficients. The [formal proof](../lean/PermutationAvoidance/Recurrence.lean) applies to any natural-valued sequence.

## Source sections

- [1. The result](../paper/sections/01-statement.tex)
- [2. Two paths with common marks](../paper/sections/02-paths.tex)
- [3. A change of basis](../paper/sections/03-transform.tex)
- [4. A quadratic obstruction modulo two](../paper/sections/04-parity.tex)
- [5. The equations on layers](../paper/sections/05-layers.tex)
- [6. Finitely many initial values](../paper/sections/06-columns.tex)
- [7. Two roots and the field containing the series](../paper/sections/07-roots.tex)
- [8. An arithmetic lemma for differential systems](../paper/sections/08-determinants.tex)
- [9. Excluding recurrences and differential equations](../paper/sections/09-conclusion.tex)
- [10. Formal verification and provenance](../paper/sections/10-formalization.tex)

## Checking the result

Exact polynomial arithmetic checks the transfer identity and the kernel factorization. Direct enumeration through length 11, independent counts through degree 40 and parity tests provide finite checks of the derivation.

The formal proof uses coefficient arrays for the transfer relation and denominator clearing on smaller disks. The paper uses equivalent rational kernels and a pole argument. The conjecture on nonlinear algebraic differential equations is outside the result.

The [replication programs](../computations/README.md) document their inputs and methods. See [reproduction](reproducibility.md) for the checks on the Lean development and manuscript.
