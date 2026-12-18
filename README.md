# Non-D-finiteness for permutations avoiding 1234 and 1324

**Chen Yanxi** · Manuscript dated 16 December 2026 · Typeset 18 December 2026 · 15 pages

[Read the paper](output/pdf/PermutationAvoidance.pdf) · [TeX](paper/main.tex) · [Theorem map](docs/theorem-map.md) · [Lean proofs](lean/Solution.lean) · [Verification record](verification/README.md) · [Releases](https://github.com/yxchen-leo/permutation-non-d-finiteness/releases)

Let $a_n$ count the permutations avoiding both $1234$ and $1324$, with $a_0=1$. Then $A(t)=\sum_{n\ge0}a_nt^n$ satisfies no nonzero linear differential equation with polynomial coefficients and polynomial right side over any field of characteristic zero. No nontrivial **linear** recurrence with polynomial coefficients in $n$ over the rationals holds for all sufficiently large $n$.

[Original question, A053617](https://oeis.org/A053617) · [Proof outline](docs/proof-outline.md) · [History](HISTORY.md)

## Formal proof and scope

Lean covers all three assertions of Theorem 1.1, starting from the original pattern counts. The differential equations are interpreted in the ring of formal power series.

The formal proof uses coefficient arrays for the transfer relation and denominator clearing on smaller disks. The paper uses equivalent rational kernels and a pole argument.

The [Lean guide](lean/README.md) explains the separation between the [independent statements](lean/Challenge.lean) and their solutions. The [machine-readable map](formalization.yaml) records 3 main targets and 13 additional audited declarations. The proof modules contain no placeholders.

Exact polynomial arithmetic checks the transfer identity and the kernel factorization. Direct enumeration through length 11, independent counts through degree 40 and parity tests provide finite checks of the derivation.

The investigation concerns the D-finiteness question for all permutations in the avoidance class. The stronger differential-algebraicity question raised in the literature remains separate. Counts of involutions alone describe a different sequence.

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

This manuscript and its accompanying formalization used OpenAI Codex (GPT-6) extensively. [Contributions and sources](docs/contributions.md) describes the roles of earlier contributors, the source history and AI assistance. This repository makes no claim of priority or peer review.

For the paper use the [BibTeX entry](citation.bib). The [citation file](CITATION.cff) also identifies the software version. [History](HISTORY.md) records the changes in this edition.

## Rights

The software, including the Lean code, computations, verification scripts and workflow, is distributed under the [Apache License, Version 2.0](LICENSE). The manuscript, its TeX sources and the PDF are © 2026 Chen Yanxi. **All rights reserved for the manuscript.** See [NOTICE](NOTICE) for the boundary and the upstream notices.
