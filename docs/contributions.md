# Sources and contributions

## Mathematical context

[Original question](https://oeis.org/A053617) · [Earlier public record](https://github.com/lefttosolve2/open-math-agents/pull/294216) · [Predecessor sources](https://github.com/yxchen-leo/open-math-agents/tree/73cbf6d80fb74e289da0fbe071517e1b92249352/research/oeis-a053617)

Jay Pantone recorded the conjecture in OEIS A053617. Sudharsan Rajendiran supplied the benchmark statement. Contributors 12fn and HamsaOmar-dev discussed complements and avoidance classes. Albert, Homberger, Pantone, Shar and Vatter developed the related container approach.

The investigation concerns the D-finiteness question for all permutations in the avoidance class. The stronger differential-algebraicity question raised in the literature remains separate. Counts of involutions alone describe a different sequence.

The [benchmark](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a053617.lean) phrases the problem as P-recursiveness. [Albert and coauthors, Section 5.2](https://arxiv.org/abs/1510.00269) treat a complementary class and state a stronger conjecture. The argument here uses increasing paths with corresponding marks. The bibliography distinguishes related work on involutions and different avoidance classes.

## Development history

The earlier proof and subsequent work published under [yxchen-leo](https://github.com/yxchen-leo) provide the basis for this edition. The earlier Left to Solve record dates to 2026-12-14 UTC. An issue, discussion or proof submission is a record of what was communicated. It does not by itself establish priority, acceptance or an assessment of novelty.

The proof has been separated into the permutation encoding, the path transfer, a mod-two obstruction, the arithmetic and local analytic arguments and the formal power series consequences. The article follows the two-path proof. An earlier draft used a different container argument.

The table identifies the earlier files used for the port. Checksums are for those inputs. Current files have separate entries in the [release inventory](../verification/SHA256SUMS).

| Standalone input | SHA-256 |
| --- | --- |
| [A053617.lean](https://github.com/yxchen-leo/open-math-agents/blob/73cbf6d80fb74e289da0fbe071517e1b92249352/research/oeis-a053617/A053617.lean) | `4c85252a60e6111debad9e6df90d171264f2cb166b9173fd9ee71549374b7f22` |
| [Generating.lean](https://github.com/yxchen-leo/open-math-agents/blob/73cbf6d80fb74e289da0fbe071517e1b92249352/research/oeis-a053617/Generating.lean) | `54ff2e3d50ef14c6cf9e4e3709bffef8de3eb3cd4cff8a1edc185bc12449f637` |

The [upstream notice](../lean/UPSTREAM-NOTICE.txt) and [project notice](../NOTICE) explain the licenses and preserve contributor credits.

## Authorship and computational assistance

The manuscript is attributed to Chen Yanxi. OpenAI Codex (GPT-6) was used extensively in the mathematical investigation, proof construction, Lean code, checking, literature searches, drafting and repository preparation. Earlier contributors have their own roles and tool histories. The [bibliography](../paper/references.tex) gives the cited sources.

The [verification record](../verification/README.md) covers named formal statements and specific computations. Human assessment of the exposition and correspondence to the problem is a separate task. No external peer review or endorsement is implied.
