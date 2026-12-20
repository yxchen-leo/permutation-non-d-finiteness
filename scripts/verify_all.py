"""Reproduce one manuscript, ancillary archive, finite tests and Lean checks."""
import argparse

import build_paper
import check_computations
import check_lean
import package_arxiv
import verify_release


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    build_paper.arguments(parser)
    check_lean.arguments(parser)
    parser.add_argument("--paper-only", action="store_true",
                        help="Build the paper, check finite examples and test the ZIP")
    parser.add_argument("--worktree", action="store_true",
                        help="Check edited sources without enforcing the release hashes")
    parser.add_argument("--quick", action="store_true",
                        help="Verify the inventory, recreate the source archive and check the finite calculations")
    opts = parser.parse_args()
    if opts.quick:
        if opts.worktree or opts.paper_only or opts.lake_comparator:
            parser.error("--quick requires a release checkout and does not run compilers")
        verify_release.verify()
        check_computations.verify()
        package_arxiv.package(package_arxiv.DEFAULT, False, opts.engine, opts.cached)
        print("PASS quick checks. Lean and TeX compilers were not run.")
        return
    if opts.paper_only and opts.lake_comparator:
        parser.error("The Linux comparator requires the Lean checks")
    if not opts.worktree:
        verify_release.verify()
    root = build_paper.ROOT
    build_paper.build(root / "paper", root / "build" / build_paper.PDF,
                      opts.engine, opts.cached)
    check_computations.verify()
    package_arxiv.package(package_arxiv.DEFAULT, True, opts.engine, opts.cached)
    if not opts.paper_only:
        check_lean.verify(opts)
    print("PASS manuscript and computations" if opts.paper_only else "PASS all checks")


if __name__ == "__main__":
    main()
