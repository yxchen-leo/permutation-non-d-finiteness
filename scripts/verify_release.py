"""Check a versioned repository against its SHA-256 inventory."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SUMS = "verification/SHA256SUMS"
MANIFEST = "verification/manifest.json"


def need(condition: bool, detail: str) -> None:
    if not condition:
        raise SystemExit(detail)


def verify() -> None:
    rows = (ROOT / SUMS).read_text("utf-8").splitlines()
    inventory = {}
    for line in rows:
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_./-]+)", line)
        need(match is not None, f"Malformed checksum entry {line!r}")
        digest, name = match.groups()
        path = ROOT / name
        need(name not in inventory and name != SUMS and name == PurePosixPath(name).as_posix()
             and ".." not in PurePosixPath(name).parts and not path.is_symlink()
             and path.resolve().is_relative_to(ROOT) and path.is_file(),
             f"Unexpected or missing file {name}")
        need(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Changed file {name}")
        inventory[name] = digest
    need(MANIFEST in inventory, "Missing verification manifest")
    data = json.loads((ROOT / MANIFEST).read_text("utf-8"))
    need(data["sha256"] == {k: v for k, v in inventory.items() if k != MANIFEST},
         "Manifest and checksum file disagree")
    needed = {"lean/Challenge.lean", "lean/Solution.lean", "lean/lean-toolchain",
              "lean/lake-manifest.json", "lean/comparator.json", "lean/audit.json",
              "verification/lean.log", "verification/paper.log", "verification/computations.log",
              "formalization.yaml", "paper/main.tex", "output/pdf/PermutationAvoidance.pdf", "LICENSE", "NOTICE"}
    need(needed <= set(inventory), "Incomplete release")
    if (ROOT / ".git").exists():
        result = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True,
                                check=True)
        tracked = set(result.stdout.decode("utf-8").strip("\0").split("\0"))
        need(tracked == set(inventory) | {SUMS},
             f"Difference from Git file set {sorted(tracked ^ (set(inventory) | {SUMS}))}")
    print(f"PASS {len(inventory)} SHA-256 entries and manifest")


if __name__ == "__main__":
    verify()
