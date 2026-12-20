# Non-D-finiteness for permutations avoiding 1234 and 1324

**Chen Yanxi** · Software 1.1.1 · Manuscript 1.1.0 · 20 December 2026 · 18 pages

[Read the paper](output/pdf/PermutationAvoidance.pdf) · [TeX](paper/main.tex) · [Theorem map](docs/theorem-map.md) · [Lean proofs](lean/Solution.lean) · [Verification record](verification/README.md) · [Releases](https://github.com/yxchen-leo/permutation-non-d-finiteness/releases)

Let $a_n$ count the permutations of length $n$ avoiding both $1234$ and $1324$, with $a_0=1$. We prove that the ordinary generating function $A(t)=\sum_{n\ge0}a_nt^n$ is **not D-finite**.

Over any field of characteristic zero there is no nonzero linear differential equation with polynomial coefficients and a polynomial right side for $A(t)$. There is also no nontrivial linear recurrence with polynomial coefficients for the counts, even if it need hold only for sufficiently large $n$.

## Which conjecture is proved?

Jay Pantone stated the generating function conjecture in [OEIS A053617](https://oeis.org/A053617). The [Left to Solve statement](https://github.com/lefttosolve2/open-math-agents/blob/a5813c67a6761beba8f09a24fea851245583b759/statements/oeis-a053617.lean) asks about a polynomial recurrence over the rationals starting at index zero. [Proposition 9.1](paper/sections/09-conclusion.tex) and the [general Lean equivalences](lean/PermutationAvoidance/Recurrence.lean) show why the formulations agree. The [single-file proof](https://github.com/lefttosolve2/open-math-agents/pull/294216) was merged on 17 December 2026.

Complementing values gives the class avoiding 4321 and 4231. The counts include all permutations in the class. [Conjecture 5.4 of Albert and coauthors](https://arxiv.org/pdf/1510.00269#page=22) would also exclude nonlinear algebraic differential equations. That stronger question lies outside this result.

## Proof and verification

We count pairs of marked paths. A recurrence for these paths gives both a restriction modulo two and a representation over a field of convergent series with a square root adjoined. A Hankel determinant argument shows why D-finiteness is incompatible with the two conclusions.

The [proof outline](docs/proof-outline.md) and [theorem map](docs/theorem-map.md) distinguish the article from the formal arguments. [Lean](lean/README.md) proves the main theorem from the pattern counts. The [independent comparison](lean/Challenge.lean) has 12 targets. A separate [declaration index](docs/lean-index.md) and [machine-readable map](formalization.yaml) identify all 723 public theorems in the audit. [Finite checks](computations/README.md) compare enumeration, coefficient identities and parity.

## Reproduce the results

With Git, Python 3.10 or later, elan and either Tectonic or XeLaTeX, run the following from the repository root.

```sh
cd lean
lake exe cache get
cd ..
python scripts/verify_all.py
```

To run just the exact computations, use `python scripts/check_computations.py`. For individual checks, an offline Mathlib checkout or the source package, see the [reproduction guide](docs/reproducibility.md). A PDF build leaves the checked-in manuscript unchanged.

## Attribution and citation

This manuscript and its accompanying formalization used OpenAI Codex (GPT-6) extensively. OpenAI Codex (gpt-6.3-astra) assisted with the revised proofs, writing and verification. [Contributions and sources](docs/contributions.md) describes the roles of earlier contributors, the source history and AI assistance. This repository makes no claim of priority or peer review.

For the paper use the [BibTeX entry](citation.bib). The [citation file](CITATION.cff) also identifies the software version. [History](HISTORY.md) records the changes in this edition.

## Rights

The software, including the Lean code, computations, verification scripts and workflow, is distributed under the [Apache License, Version 2.0](LICENSE). The manuscript, its TeX sources and the PDF are © 2026 Chen Yanxi. **All rights reserved for the manuscript.** See [NOTICE](NOTICE) for the boundary and the upstream notices.
