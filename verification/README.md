# Verification record

Version 1.0.0 (manuscript) · Repository v1.0.1 · [Manifest and environment](manifest.json) · [SHA-256 inventory](SHA256SUMS)

The 18 December 2026 layout update preserves the manuscript version. The [paper log](paper.log) covers the new PDF and source archive. The Lean log covers the unchanged proof sources.

| Check | Recorded result |
| --- | --- |
| [Lean reconstruction](lean.log) | 11 project modules built from source with the pinned dependencies |
| Axiom audit | 16 declarations using only `Classical.choice`, `Quot.sound` and `propext` |
| Independent interface | 3 statements and their referenced definitions matched in `Lake.Check` |
| Kernel | `leanchecker --from-export` accepted the solution with all audited declarations and their dependencies |
| [Exact examples](computations.log) | All recorded values reproduced |
| [Manuscript](paper.log) | Tectonic built the paper and its extracted archive. pdfLaTeX also compiled the archive. |
| [Margins](../scripts/check_pdf.py) | All 15 pages passed the one-inch check, including running heads and page numbers. |

The 3 `sorry` placeholders belong exclusively to the deliberately separate challenge module. The proof modules contain none. The recorded comparison used the public Lake libraries on Windows. The optional Linux command has its own CI output.

Exact polynomial arithmetic checks the transfer identity and the kernel factorization. Direct enumeration through length 11, independent counts through degree 40 and parity tests provide finite checks of the derivation. The limits of the formalization are documented in the [theorem map](../docs/theorem-map.md). The logs describe local checks. No priority determination or external mathematical review is implied.

Run `python scripts/verify_release.py` to verify the checkout. The manifest covers the material and logs. The checksum list additionally covers the manifest and excludes itself. A digest confirms consistency with this version. The [reproduction guide](../docs/reproducibility.md) explains how to rerun the checks.

The GitHub release attaches a TeX-only `paper-source.zip` for the manuscript. The larger bundle below also contains Lean and Python files, so its digest is different.

The deterministic source bundle `PermutationAvoidance-arXiv.zip` has 42 entries. Recreate it with `python scripts/package_arxiv.py --test`. Its SHA-256 digest is

```text
58eadc3e0f4dd51ed017cdf4f3da46346ebbcbd31501707590fad6537db8b41a
```
