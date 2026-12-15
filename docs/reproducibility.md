# Reproducing the manuscript and proofs

Run the commands from a clean clone. These checks use Git, Python 3.10 or later, the Lean toolchain selected by elan and a TeX engine. The project scripts use only the Python standard library. On systems where Python is named `python3`, substitute that executable.

## Complete run

```sh
cd lean
lake exe cache get
cd ..
python scripts/verify_all.py
```

The cache command fetches the pinned dependencies. The full check reads the release inventory, typesets the manuscript, reruns the exact computations, builds and tests a source archive, then runs the Lean checks. It returns a nonzero status on failure. Generated PDFs and ZIP files go in `build/`. The recorded PDF and logs remain unchanged.

For work on a modified checkout, use `python scripts/verify_all.py --worktree`. This skips the recorded file digests. The substantive Lean, computation and paper checks still run.

## Individual checks

| Task | Command from the root |
| --- | --- |
| Compare release files with their SHA-256 values | `python scripts/verify_release.py` |
| Run the finite checks | `python scripts/check_computations.py` |
| Typeset the manuscript | `python scripts/build_paper.py` |
| Build and recompile an extracted source bundle | `python scripts/package_arxiv.py --test` |
| Run all checks except Lean | `python scripts/verify_all.py --paper-only` |
| Rebuild, compare and replay the Lean development | `python scripts/check_lean.py` |
| Add the Linux Lake comparator command | `python scripts/check_lean.py --lake-comparator` |

For a normal Lake build, run `lake build` in `lean/` after populating the cache. The [module list](../lean/README.md) records the build order. The stricter Python check compiles each project module from source into fresh temporary storage.

### Lean environment and trust assumptions

The checker selects Lean 4.35.0 at the commit reported in [the log](../verification/lean.log). It verifies the Git revisions in [lake-manifest.json](../lean/lake-manifest.json) and checks for tracked modifications to the dependency checkouts. To reuse a standalone Mathlib checkout, pass `--mathlib /path/to/mathlib4`. Its pinned dependencies must already be cached in its own `.lake/packages`. The compiled Mathlib cache is used for elaboration. No project object files from a previous build are used.

The checker uses temporary space for object files, two exports and a small compiled comparison driver. Allow several gigabytes of free storage and sufficient memory to load Mathlib. To choose another drive, append `--temp-dir /path/to/scratch` to the Lean or complete command. It must be an existing directory that permits execution of the compiled helper.

1. [check_lean.py](../scripts/check_lean.py) validates the import order and builds each project file with one Lean worker. It treats proof warnings as failures. Exactly 3 intentional placeholders in [Challenge.lean](../lean/Challenge.lean) are required. These are isolated from [Solution.lean](../lean/Solution.lean).
2. [check_axioms.py](../scripts/check_axioms.py) runs `#print axioms` for each named result. Only `propext`, `Classical.choice` and `Quot.sound` are permitted.
3. [check_comparator.py](../scripts/check_comparator.py) exports the independent question and answer environments. The solution export includes the other named theorems in [audit.json](../lean/audit.json) and their dependencies.
4. [CheckExports.lean](../scripts/CheckExports.lean) calls `Lake.Check.compareAt` and `Lake.Check.checkAxioms` from the pinned toolchain. It compares the target types and referenced definitions. Only the 3 theorem proofs may change at the interface. A separate check scans axioms used across the solution export.
5. `leanchecker --from-export` replays the exported solution in an empty kernel environment. This covers the audited theorems and their transitive dependencies. Unrelated declarations in dependencies are outside that replay.

The portable procedure compiles the repository's own sources and assumes a trusted local toolchain and checkout. The optional Linux step also calls `lake comparator` on the two exports. It requires `bwrap` and working Linux namespaces. The [workflow](../.github/workflows/verification.yml) reports if the host lacks this option. The portable comparison and kernel replay remain mandatory on every host.

Statement comparison relates two Lean declarations. Assessing the correspondence between a mathematical text and those declarations also requires reading the [theorem map](theorem-map.md), hypotheses and definitions.

### Paper and archive

[main.tex](../paper/main.tex) uses `amsart`, geometry, AMS math packages, mathtools, microtype, booktabs, xcolor and hyperref. The references are ordinary TeX. The build script uses Tectonic when available and otherwise runs XeLaTeX three times. Choose `--engine xelatex` explicitly or use `--cached` with a populated Tectonic cache. It checks the final log for missing characters, overfull boxes and unresolved references. PDF bytes may vary with the engine and installed fonts.

[package_arxiv.py](../scripts/package_arxiv.py) puts the TeX entry point at the archive root and the Lean project, exact computations, checking scripts and notices under `anc/`. It fixes ZIP timestamps and entry order. A fresh extraction is built with `--test`. The ZIP contains no compiled Lean files, local review materials or PDF. It is a local source bundle. The scripts do not submit it to a publication service.

The software license and reserved manuscript rights are described in [NOTICE](../NOTICE).
