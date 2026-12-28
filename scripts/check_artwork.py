"""Check the logo artwork: the files each family needs, and that each file's format is sound.

No unit test: this script is the test.
Names and folders come from the README's logo table, so they live in one place.
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAMILY = ROOT / "logos" / "macroscope-family"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
# A family that lawfully lacks a file goes here, with the reason: {(name, file): reason}
EXCEPTIONS: dict[tuple[str, str], str] = {}

failures = 0
total = 0


def report(ok: bool, what: str) -> None:
    global failures, total
    total += 1
    if not ok:
        failures += 1
    print(f"{'PASS' if ok else 'FAIL'}: {what}", flush=True)


def readme_families() -> list[tuple[str, str]]:
    """Return (name, folder) pairs from the README's logo table."""
    pairs = []
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and re.fullmatch(r"`[\w-]+/`", cells[1]):
            pairs.append((cells[0], cells[1].strip("`").rstrip("/")))
    return pairs


def check_family(name: str, folder: str) -> None:
    base = FAMILY / folder
    report(base.is_dir(), f"README folder {folder}/ exists")
    for file in (f"{name}-icon.svg", f"{name}.svg", f"{name}-lockup.svg", f"{name}.iconset", f"{name}.icns"):
        if (name, file) in EXCEPTIONS:
            print(f"SKIP: {folder}/{file}: {EXCEPTIONS[(name, file)]}", flush=True)
            continue
        report((base / file).exists(), f"{folder}/{file} present")


def check_formats() -> None:
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if any(p.startswith(".") or p in ("worktrees", "z_archive") for p in rel.parts):
            continue
        if path.suffix == ".svg":
            try:
                ET.parse(path)
                ok = True
            except ET.ParseError:
                ok = False
            report(ok, f"{rel} parses as XML")
        elif path.suffix == ".png":
            with path.open("rb") as f:
                report(f.read(8) == PNG_SIGNATURE, f"{rel} has the PNG signature")
        elif path.suffix == ".icns":
            with path.open("rb") as f:
                report(f.read(4) == b"icns", f"{rel} starts with icns")


def main() -> int:
    families = readme_families()
    report(bool(families), "README logo table lists families")
    for name, folder in families:
        check_family(name, folder)
    check_formats()
    print(f"{total - failures} of {total} checks passed", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
