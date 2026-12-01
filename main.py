#!/usr/bin/env python3
"""Copy the single-line entry (line.txt) into the configured output dir.

This module is intentionally tiny and deterministic: it reads line.txt
relative to the script and writes it verbatim to entry.txt in the
MAKEFUN_OUTPUT_DIR (or /output)."""

from pathlib import Path
import os


def main():
    # Read the entry line relative to this file
    src = Path(__file__).resolve().parent / "line.txt"
    data = src.read_bytes()

    # Determine output directory from environment, default to /output
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)

    outpath = outdir / "entry.txt"
    outpath.write_bytes(data)
    # Ensure file is world-readable (0644)
    outpath.chmod(0o644)

if __name__ == "__main__":
    main()
