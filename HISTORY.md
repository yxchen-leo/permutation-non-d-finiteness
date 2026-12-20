# Version history

## Version 1.1.1 · 20 December 2026

The optional source packager now reads its Lean inventory from [audit.json](lean/audit.json). It excludes downloaded dependencies, generated files and local experiments, including in a checkout where Lake has already run. The article, proofs, dependency lock, finite computations and published manuscript files are unchanged from [v1.1.0](https://github.com/yxchen-leo/permutation-non-d-finiteness/releases/tag/v1.1.0).

## Version 1.1.0 · 20 December 2026

Theorem 1.1 now excludes eventual recurrences over every characteristic-zero field. [Proposition 9.1](paper/sections/09-conclusion.tex) and [Recurrence](lean/PermutationAvoidance/Recurrence.lean) give both directions of the comparison with the rational formulation. The two-path example, extraction of coefficients, projection, determinant estimate and source references have been revised.

The [comparison](lean/comparator.json) covers 12 statements. The [index](docs/lean-index.md) links to all 723 audited declarations. The release includes a verified correspondence with the earlier single-file proof, and separate finite checks.

## Repository release v1.0.1 · 18 December 2026

State the linear recurrence obstruction precisely and separate it from the open question about nonlinear differential equations. The manuscript and proof sources are unchanged from the 18 December layout update.

## Typesetting update · 18 December 2026

- The 15-page PDF leaves at least one inch of clear space on each side, including above the running title and below the page number. The abstract, notes, running heads and references use 10-point type.
- Kept the example in Remark 2.2 on the same page as its table and diagram.
- Added a [page margin check](scripts/check_pdf.py) and refreshed the [verification record](verification/README.md) and source archive digest.
- The manuscript date, mathematical text, numbering, Lean sources and licenses are unchanged.

## 1.0.0 · 16 December 2026

First repository edition of *Non-D-finiteness for permutations avoiding 1234 and 1324*.

- Included the article, its TeX sources, bibliography and PDF.
- Reorganized the [standalone version](https://github.com/yxchen-leo/open-math-agents/tree/73cbf6d80fb74e289da0fbe071517e1b92249352/research/oeis-a053617) for Lean 4.35.0 with pinned Mathlib dependencies.
- Separated 3 independently stated proof obligations from the proofs. The [theorem map](docs/theorem-map.md) locates 16 audited declarations.
- Added reproducible computations, source packaging, theorem comparison, kernel replay and a GitHub workflow.

The proof has been separated into the permutation encoding, the path transfer, a mod-two obstruction, the arithmetic and local analytic arguments and the formal power series consequences. The article follows the two-path proof. An earlier draft used a different container argument.

See the [earlier platform submission](https://github.com/lefttosolve2/open-math-agents/pull/294216) and the [record of contributions](docs/contributions.md).
