# Non-D-finiteness for permutations avoiding 1234 and 1324

[Companion paper, v1.0.0](https://github.com/yxchen-leo/permutation-non-d-finiteness/blob/ebf15b801cd28778adf4a8a6979508b933b4755b/output/pdf/PermutationAvoidance.pdf) · [Statement map](formalization.yaml) · [Challenge](lean/Challenge.lean) · [Solution](lean/Solution.lean)

Let $a_n$ count the permutations avoiding both $1234$ and $1324$, with $a_0=1$. Then $A(t)=\sum_{n\ge0}a_nt^n$ satisfies no nonzero linear differential equation with polynomial coefficients and polynomial right side over any field of characteristic zero. The sequence has no eventual nonzero polynomial recurrence over the rationals.

## Scope

All three assertions of Theorem 1.1. The original pattern counts, the eventual recurrence obstruction over the rationals and the formal power series statements over arbitrary characteristic-zero fields are included.

The formal proof uses coefficient arrays for the transfer relation and denominator clearing on smaller disks. The paper uses equivalent rational kernels and a pole argument. The conjecture on nonlinear algebraic differential equations is outside the result.

## Reading the independent statements

The [Comparator configuration](lean/comparator.json) selects the following results, in this order.

The function `occurrences` counts strictly increasing quadruples of positions whose four images have exactly the pairwise order of the specified pattern. The function `count` counts all permutations of `Fin n` with zero such quadruples for both 1234 and 1324. In particular, the empty permutation is counted once. The coefficient of $t^n$ in `series K` is the natural-number count mapped into $K$.

- `PermutationAvoidanceClaim.no_recurrence`. For every threshold $N$ and order $r$, no choice of rational polynomials $p_0,\ldots,p_r$ with $p_r\ne0$ can make $\sum_{i=0}^r p_i(n)a_{n+i}=0$ for every $n\ge N$. Lower coefficients may vanish and order zero is included.

- `PermutationAvoidanceClaim.no_polynomial_rhs`. In any field $K$ of characteristic zero, applying a nonzero linear differential operator with coefficients in $K[t]$ to the ordinary formal series never gives a polynomial. The operator has arbitrary finite order and a nonzero leading polynomial. Derivatives are iterated formal derivatives, with the zeroth derivative equal to the series itself.

- `PermutationAvoidanceClaim.not_d_finite`. In particular there is no such homogeneous equation. This is the failure of D-finiteness over each such field. The coefficients need no analytic interpretation.

The challenge states 3 proof obligations. Its placeholders are intentional. The solution imports the proof modules separately. Only `propext`, `Classical.choice` and `Quot.sound` are permitted. They express propositional extensionality, classical choice and soundness of quotients. The [statement map](formalization.yaml) records the correspondence with the paper, assumptions and items outside the formal proof.

## Verification

Use Lean 4.35.0 with the checked-in Lake manifest. Run the following from the directory containing `lakefile.toml`.

```sh
lake exe cache get
lake build Solution
lake build Challenge
```

## Sources and contributions

[Original question or sequence](https://oeis.org/A053617) · [Earlier public record](https://github.com/lefttosolve2/open-math-agents/pull/294216)

Jay Pantone recorded the conjecture in OEIS A053617. Sudharsan Rajendiran supplied the benchmark statement. Contributors 12fn and HamsaOmar-dev discussed complements and avoidance classes. Albert, Homberger, Pantone, Shar and Vatter developed the related container approach.

The motivating OEIS question concerns the entire avoidance class. The [container paper](https://arxiv.org/abs/1510.00269) studies related classes and poses a stronger question in Conjecture 5.4. The [involution enumeration](https://arxiv.org/abs/2609.39952) restricts the permutations, while the [q-difference results](https://arxiv.org/abs/2608.09078) treat other patterns. This project concerns only the linear differential and recurrence obstructions for the stated pair.

The proof has been separated into the permutation encoding, the path transfer, a mod-two obstruction, the arithmetic and local analytic arguments and the formal power series consequences. The article follows the two-path proof. An earlier draft used a different container argument.

The linked paper and the code in this repository were developed together. The code reorganizes and extends the earlier development in the same account. It retains the external contributions and ports the earlier work to the stated toolchain. Priority for the result as a whole has not been established.

See also the [earlier standalone formalization](https://github.com/yxchen-leo/open-math-agents/tree/73cbf6d80fb74e289da0fbe071517e1b92249352/research/oeis-a053617) and the [detailed attribution](https://github.com/yxchen-leo/permutation-non-d-finiteness/blob/ebf15b801cd28778adf4a8a6979508b933b4755b/docs/contributions.md).

OpenAI Codex (GPT-6) was used extensively in the research, proof development, formalization, computation, verification and writing. The human author and responsible maintainer is Chen Yanxi. The reported checking comprised machine verification and a Codex review of the statements against the manuscript. No independent human review or endorsement is claimed.

## License

The files in this snapshot are distributed under [Apache-2.0](LICENSE). See the [notice](NOTICE) and the [upstream notice](lean/UPSTREAM-NOTICE.txt). The separately linked paper is outside this distribution.
