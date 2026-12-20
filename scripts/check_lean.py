"""Compile fresh sources, report axioms and compare and replay the proof exports."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import check_axioms
import check_comparator


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "lean"
PIN = "eb6cafb7290e8bd5f2937522d8d804f58f02bafc"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
TOOLCHAIN = "leanprover/lean4:v4.35.0"


def need(test: bool, message: str) -> None:
    if not test:
        raise SystemExit(message)


def command(args: list, directory: Path = PACKAGE) -> str:
    proc = subprocess.run(args, cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          encoding="utf-8", errors="replace")
    need(proc.returncode == 0, f"Failed {args[0]}\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout.strip()


def inputs() -> dict[str, str]:
    files = list(PACKAGE.glob("*.lean")) + list((PACKAGE / "PermutationAvoidance").glob("*.lean"))
    for path in ("lakefile.toml", "lean-toolchain", "lake-manifest.json",
                 "audit.json", "comparator.json"):
        files.append(PACKAGE / path)
    return {p.relative_to(PACKAGE).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(files)}


def load(name: str) -> dict:
    return json.loads((PACKAGE / name).read_text(encoding="utf-8"))


def environment(work: Path, mathlib: Path | None) -> tuple[dict, dict]:
    need((PACKAGE / "lean-toolchain").read_text("utf-8").strip() == TOOLCHAIN,
         "Unexpected Lean toolchain")
    prefix = Path(command(["lean", "--print-prefix"])).resolve()
    tools = {name: prefix / "bin" / (name + (".exe" if os.name == "nt" else ""))
             for name in ("lean", "leanc", "leanexport", "leanchecker", "lake")}
    version = command([tools["lean"], "--version"])
    need("version 4.35.0," in version and PIN in version, "Wrong Lean version\n" + version)
    print(version, flush=True)
    libs = [work]
    packages = load("lake-manifest.json")["packages"]
    pins = {p["name"]: p["rev"] for p in packages}
    need(pins.get("mathlib") == MATHLIB and len(pins) == len(packages), "Bad lock file")
    need(MATHLIB in (PACKAGE / "lakefile.toml").read_text("utf-8"), "Mathlib pin mismatch")
    for p in packages:
        name = p["name"]
        if mathlib:
            repo = mathlib if name == "mathlib" else mathlib / ".lake" / "packages" / name
        else:
            repo = PACKAGE / ".lake" / "packages" / name
        need((repo / ".git").exists(), f"Missing checkout for {name}. Run lake exe cache get in lean/")
        need(command(["git", "rev-parse", "HEAD"], repo) == p["rev"], f"Wrong commit for {name}")
        need(not command(["git", "status", "--porcelain", "-uno"], repo),
             f"Modified dependency {name}")
        lib = repo / ".lake" / "build" / "lib" / "lean"
        if name == "mathlib":
            need((lib / "Mathlib.olean").is_file(), "Run lake exe cache get in lean/")
        if lib.is_dir():
            libs.append(lib)
        print("PIN", name, p["rev"], flush=True)
    libs.append(prefix / "lib" / "lean")
    env = os.environ.copy()
    env.update(LEAN_PATH=os.pathsep.join(map(str, libs)), LEAN_SYSROOT=str(prefix),
               LEAN_NUM_THREADS="1", PATH=str(prefix / "bin") + os.pathsep + env["PATH"])
    return tools, env


def inspect(audit: dict, config: dict, files: dict) -> list[str]:
    targets = config["theorem_names"]
    names = [*targets, *audit["additional_theorems"]]
    need(len(targets) == 12 and len(names) == 723 and len(set(names)) == len(names)
         and all(re.fullmatch(r"[A-Za-z0-9_.₀₁₂]+", n) for n in names),
         "Invalid or incomplete list of theorems")
    need(config["challenge_module"] == "Challenge" and config["solution_module"] == "Solution"
         and config["definition_names"] == []
         and set(config["permitted_axioms"]) == check_axioms.STANDARD,
         "Unexpected comparator policy")
    done = {"Mathlib"}
    sources = set()
    for row in audit["modules"]:
        name = row["module"]
        rel = name.replace(".", "/") + ".lean"
        need(name not in done and rel in files, f"Bad module {name}")
        text = (PACKAGE / rel).read_text("utf-8")
        imports = re.findall(r"(?m)^(?:public )?import (.+)$", text)
        need(imports == row["imports"] and "Challenge" not in imports
             and all(dep in done or dep.startswith("Mathlib.") for dep in imports),
             f"Unexpected imports in {name}")
        if name == "Challenge":
            need(imports and all(m == "Mathlib" or m.startswith("Mathlib.") for m in imports)\
                 and len(re.findall(r"(?m)^\s*sorry\s*$", text)) == len(targets),
                 "Challenge must contain exactly the listed independent proof obligations")
        else:
            forbidden = r"\b(sorry|admit|sorryAx|axiom|native_decide|ofReduceBool|ofReduceNat|unsafe)\b"
            need(not re.search(forbidden, text), f"Unexpected proof shortcut in {name}")
        sources.add(rel)
        done.add(name)
    need(sources == {f for f in files if f.endswith(".lean")} and
         {"Challenge", "Solution", "PermutationAvoidance"} <= done, "Module inventory mismatch")
    audit_source = (PACKAGE / "Audit.lean").read_text("utf-8")
    reported = re.findall(r"(?m)^#print axioms (\S+)$", audit_source)
    need(reported == names, "Audit.lean is out of sync with the theorem inventory")
    return names


def compile_modules(audit: dict, work: Path, lean: Path, env: dict) -> None:
    for row in audit["modules"]:
        module = row["module"]
        rel = Path(*module.split("."))
        obj = (work / rel).with_suffix(".olean")
        obj.parent.mkdir(parents=True, exist_ok=True)
        print("BUILD", module, flush=True)
        result = subprocess.run([lean, "-j1", "-DElab.async=false", "-o", obj,
                                 rel.with_suffix(".lean")], cwd=PACKAGE, env=env,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                encoding="utf-8", errors="replace")
        need(not result.returncode and obj.is_file(), result.stdout or f"Failed {module}")
        warnings = [line for line in result.stdout.splitlines() if "warning:" in line]
        if module == "Challenge":
            need(len(warnings) == len(load("comparator.json")["theorem_names"]) and all("declaration uses " in line and "sorry" in line
                                           for line in warnings), result.stdout)
            print("Challenge contains intentional placeholders outside the proof graph.")
        else:
            need(not warnings, result.stdout)


def arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--mathlib", type=Path, help="An already cached, pinned Mathlib checkout")
    parser.add_argument("--temp-dir", "--tmp", type=Path, help="Parent for isolated build and export files")
    parser.add_argument("--lake-comparator", action="store_true",
                        help="Also run the Linux Lake comparator command (requires bubblewrap)")


def verify(opts: argparse.Namespace) -> None:
    snapshot = inputs()
    audit = load("audit.json")
    config = load("comparator.json")
    names = inspect(audit, config, snapshot)
    with tempfile.TemporaryDirectory(prefix="lean-proof-", dir=opts.temp_dir) as tmp:
        work = Path(tmp).resolve()
        tools, env = environment(work, opts.mathlib.resolve() if opts.mathlib else None)
        compile_modules(audit, work, tools["lean"], env)
        check_axioms.check(names, tools["lean"], work, env)
        check_comparator.verify(PACKAGE, work, env, tools, audit["additional_theorems"],
                                opts.lake_comparator)
    need(inputs() == snapshot, "The Lean inputs changed during verification")
    print(f"PASS {len(audit['modules'])} fresh builds, {len(names)} axiom reports, "
          f"{len(config['theorem_names'])} statement comparisons and kernel replay.", flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    arguments(cli)
    verify(cli.parse_args())
