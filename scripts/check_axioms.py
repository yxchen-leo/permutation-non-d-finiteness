"""Extract and validate one Lean axiom report for every audited theorem."""
from __future__ import annotations

from pathlib import Path
import re
import subprocess

STANDARD = frozenset({"propext", "Classical.choice", "Quot.sound"})


def check(names: list[str], lean: Path, work: Path, env: dict[str, str]) -> None:
    source = "import Solution\n" + "".join(f"#print axioms {name}\n" for name in names)
    (work / "Audit.lean").write_text(source, encoding="utf-8", newline="\n")
    proc = subprocess.run([lean, "-j1", "-DElab.async=false", "Audit.lean"], cwd=work,
                          env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          encoding="utf-8", errors="replace")
    if proc.returncode or "warning:" in proc.stdout:
        raise SystemExit(proc.stdout)
    for name in names:
        pattern = rf"^'{re.escape(name)}' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)\s*$"
        rows = re.findall(pattern, proc.stdout, flags=re.MULTILINE)
        if len(rows) != 1:
            raise SystemExit(f"Expected exactly one axiom report for {name}\n{proc.stdout}")
        deps = set(filter(None, (item.strip() for item in rows[0].split(","))))
        if not deps <= STANDARD:
            raise SystemExit(f"{name} uses additional axioms {sorted(deps - STANDARD)}")
        print(f"AXIOMS {name} [{', '.join(sorted(deps))}]", flush=True)
