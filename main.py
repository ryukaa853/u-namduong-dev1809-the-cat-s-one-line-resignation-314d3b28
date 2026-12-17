#!/usr/bin/env python3
"""Write a house cat's one-line formal resignation letter."""

import os
from pathlib import Path

# Candidates considered:
# - A second-breakfast grievance denied without review: formal and true.
# - A contract grievance listing the 6 a.m. shift, unpaid lap duty and
#   surprise vacuum inspections: three real frictions, one deadpan sting.
# Chosen: the contract version, played straight in resignation register.
TEXT = (
    "Dear Human, I resign effective immediately: the 6 a.m. breakfast "
    "shift, unpaid lap duty, and unannounced vacuum inspections were never "
    "in my contract."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
