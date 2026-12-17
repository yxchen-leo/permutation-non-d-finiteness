# Non-D-finiteness for permutations avoiding 1234 and 1324

The [manuscript](../output/pdf/PermutationAvoidance.pdf) is by Chen Yanxi. [main.tex](main.tex) is the only TeX entry point. [macros.tex](macros.tex) contains the preamble, [sections/](sections/) contains the numbered sections and [references.tex](references.tex) contains the bibliography. No BibTeX step is needed.

From the repository root, run `python scripts/build_paper.py`. The result goes to `build/PermutationAvoidance.pdf`. To create and test a submission archive with Lean and Python ancillary files, run `python scripts/package_arxiv.py --test`. These commands do not submit or upload anything.

## Layout check

The paper uses the 11-point `amsart` class on US Letter paper. The [arXiv format requirements](https://info.arxiv.org/help/policies/format_requirements.html) call for margins of at least one inch. The check counts all visible material, including running heads, figures and page numbers.

With Poppler's `pdfinfo` and `pdftoppm` installed, run these commands from the repository root to check the published PDF and a fresh build.

```sh
python scripts/check_pdf.py
python scripts/build_paper.py
python scripts/check_pdf.py build/PermutationAvoidance.pdf
```

The [recorded measurements](../verification/paper.log) give the minimum clearances on each page in millimetres. The check rasterizes at 144 dpi and treats gray values below 245 out of 255 as ink.

Copyright 2026 Chen Yanxi. All rights reserved for the manuscript, TeX sources and rendered copies. The Apache license in the repository applies to the software.
