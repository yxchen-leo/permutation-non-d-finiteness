"""Build the manuscript in isolation with Tectonic or XeLaTeX (Python 3.10+)."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
PDF = "PermutationAvoidance.pdf"
BAD = re.compile(
    r"^! |undefined (?:references|citations)|(?:Reference|Citation) .+ undefined"
    r"|multiply defined|Rerun to get|Overfull \\[hv]box|Missing character:|LaTeX Error:"
    r"|There were undefined|Package .* Error:",
    re.IGNORECASE | re.MULTILINE,
)


def build(source: Path, target: Path, engine: str = "auto", cached: bool = False) -> None:
    if engine == "auto":
        engine = "tectonic" if shutil.which("tectonic") else "xelatex"
    if cached and engine != "tectonic":
        raise SystemExit("--cached requires Tectonic")
    if not shutil.which(engine):
        raise SystemExit(f"Missing {engine}. Install Tectonic or XeLaTeX and the listed packages.")
    env = os.environ.copy()
    env.setdefault("SOURCE_DATE_EPOCH", "1797552000")
    env.setdefault("FORCE_SOURCE_DATE", "1")
    with tempfile.TemporaryDirectory(prefix="paper-") as tmp:
        wd = Path(tmp)
        if engine == "tectonic":
            args = [engine, "--untrusted", "--keep-logs", "--outdir", tmp]
            if cached:
                args.append("--only-cached")
            runs = 1
        else:
            args = [engine, "-no-shell-escape", "-interaction=nonstopmode",
                    "-halt-on-error", "-file-line-error", "-output-directory=" + tmp]
            runs = 3
        for _ in range(runs):
            proc = subprocess.run([*args, "main.tex"], cwd=source, env=env,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if proc.returncode:
                raise SystemExit(proc.stdout.decode("utf-8", "replace")[-4500:])
        log = (wd / "main.log").read_text("utf-8", errors="replace")
        diagnostics = [line for line in log.splitlines() if BAD.search(line)]
        if diagnostics:
            raise SystemExit("\n".join(diagnostics))
        pdf = (wd / "main.pdf").read_bytes()
        if not (pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF")):
            raise SystemExit("Incomplete PDF")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(pdf)
        print(f"PASS {engine} {target.name} ({len(pdf)} bytes)")
        print("No missing characters, overfull boxes or unresolved references in final log.")


def arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--engine", choices=("auto", "tectonic", "xelatex"), default="auto")
    parser.add_argument("--cached", action="store_true", help="Use only cached Tectonic bundles")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    arguments(cli)
    cli.add_argument("--out", type=Path, default=ROOT / "build" / PDF)
    opts = cli.parse_args()
    build(ROOT / "paper", opts.out.resolve(), opts.engine, opts.cached)
