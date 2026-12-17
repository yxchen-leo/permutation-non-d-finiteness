"""Measure the visible margins including running heads and footers. Requires Poppler's pdfinfo and pdftoppm."""

import argparse
import re
import subprocess
from pathlib import Path

# Adapted for this repository from Chen Yanxi's A279609-RH margin check.
# https://github.com/yxchen-leo/A279609-RH/blob/935606b12daa1a8d38fb6daa96f4f42a45f05b3d/scripts/check_pdf.py
from build_paper import PDF, ROOT

DPI = 144
INK_MAP = bytes(1 if n < 245 else 0 for n in range(256))


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def margins(pdf, page, width, height):
    cmd = [
        "pdftoppm",
        "-r",
        str(DPI),
        "-f",
        str(page),
        "-l",
        str(page),
        "-singlefile",
        "-gray",
        pdf,
    ]
    image = subprocess.check_output(cmd)
    header = re.match(rb"P5\s+(\d+)\s+(\d+)\s+255\r?\n", image)
    require(header, f"Missing PGM header for page {page}")
    w, h = int(header[1]), int(header[2])
    require(
        abs(w - width) <= 1 and abs(h - height) <= 1, f"Page {page} is a different size"
    )
    data = image[header.end() :].translate(INK_MAP)
    require(len(data) == w * h and 1 in data, f"Missing ink on page {page}")
    left, right = w, 0
    for y in range(h):
        row = data[y * w : (y + 1) * w]
        if 1 in row:
            left = min(left, row.index(1))
            right = max(right, row.rindex(1) + 1)
    top = data.index(1) // w
    bottom = data.rindex(1) // w + 1
    return [v * 25.4 / DPI for v in (left, width - right, top, height - bottom)]


def run(path):
    info = subprocess.check_output(["pdfinfo", path]).decode("utf-8", "replace")
    count = re.search(r"(?m)^Pages:\s+(\d+)", info)
    size = re.search(r"(?m)^Page size:\s+([\d.]+) x ([\d.]+) pts", info)
    require(count and size, "Missing PDF page metadata")
    width, height = (float(x) * DPI / 72 for x in size.groups())
    require(
        abs(width / DPI - 8.5) < 0.005 and abs(height / DPI - 11) < 0.005,
        "Expected US Letter paper",
    )
    require(re.search(r"(?m)^Author:\s+Chen Yanxi\s*$", info), "Unexpected author")
    pages = int(count[1])
    require(pages > 0, "The PDF has no pages")
    print(
        f"US Letter, {pages} pages, {DPI} dpi. Ink margins in mm (left, right, top, bottom)."
    )
    for n in range(1, pages + 1):
        m = margins(path, n, width, height)
        print(f"{n:02d}  " + "  ".join(f"{x:.2f}" for x in m))
        require(min(m) >= 25.4, f"Page {n} has a margin under 1 inch")
    print("All page margins passed, including the running heads and page numbers.")
    return pages


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", nargs="?", type=Path, default=ROOT / "output" / "pdf" / PDF)
    run(parser.parse_args().pdf)
