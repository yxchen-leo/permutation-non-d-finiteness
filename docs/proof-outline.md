# Proof outline

[Read the manuscript](../output/pdf/PermutationAvoidance.pdf) · [Original question](https://oeis.org/A053617) · [Declaration index](theorem-map.md)

Let $a_n$ count the permutations avoiding both $1234$ and $1324$, with $a_0=1$. Then $A(t)=\sum_{n\ge0}a_nt^n$ satisfies no nonzero linear differential equation with polynomial coefficients and polynomial right side over any field of characteristic zero. No nontrivial **linear** recurrence with polynomial coefficients in $n$ over the rationals holds for all sufficiently large $n$.

## Argument

1. Complement values and encode a permutation by two increasing lattice paths with matched marks. Reflection and a change of variables give a linear system with finite rows.

2. Modulo two, symmetry reduces the system to the diagonal and excludes quadratic dependence. Over characteristic zero, its layers give meromorphic continuation after adjoining a square root.

3. Assuming a recurrence allows denominator clearing and a Hankel determinant argument, forcing the excluded dependence. A differential equation over a characteristic-zero field would imply an eventual recurrence over the rationals.

## Source sections

- [1. The result](../paper/sections/01-statement.tex)
- [2. Two paths with common marks](../paper/sections/02-paths.tex)
- [3. A change of basis](../paper/sections/03-transform.tex)
- [4. A quadratic obstruction modulo two](../paper/sections/04-parity.tex)
- [5. The equations on layers](../paper/sections/05-layers.tex)
- [6. Finitely many initial values](../paper/sections/06-columns.tex)
- [7. Two roots and a quadratic extension](../paper/sections/07-roots.tex)
- [8. An arithmetic lemma for differential systems](../paper/sections/08-determinants.tex)
- [9. Excluding recurrences and differential equations](../paper/sections/09-conclusion.tex)
- [10. Formal verification and provenance](../paper/sections/10-formalization.tex)

## Checking the result

Exact polynomial arithmetic checks the transfer identity and the kernel factorization. Direct enumeration through length 11, independent counts through degree 40 and parity tests provide finite checks of the derivation.

The formal proof uses coefficient arrays for the transfer relation and denominator clearing on smaller disks. The paper uses equivalent rational kernels and a pole argument. The conjecture on nonlinear algebraic differential equations is outside the result.

The [replication programs](../computations/README.md) document their inputs and methods. See [reproduction](reproducibility.md) for the checks on the Lean development and manuscript.
