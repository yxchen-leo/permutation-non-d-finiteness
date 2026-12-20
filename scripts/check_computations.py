"""Recompute the exact finite examples and compare them with the recorded values."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def verify() -> None:
    folder = ROOT / "computations"
    result = subprocess.run([sys.executable, "-B", "finite.py"], cwd=folder,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf-8", errors="replace")
    expected = (folder / "expected.txt").read_text(encoding="utf-8")
    if result.returncode or result.stdout != expected or not expected.strip():
        raise SystemExit("Unexpected computation result\n" + result.stdout[-4000:])
    print(result.stdout, end="")
    print("PASS exact checks and numerical examples")


if __name__ == "__main__":
    verify()
