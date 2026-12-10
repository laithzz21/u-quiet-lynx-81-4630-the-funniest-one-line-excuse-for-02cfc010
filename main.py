#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun competition."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — I left early, then checked the locked door three times like it was lying to me."
MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the gate: one non-empty line, at most 120 chars incl. newline."""
    if not ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single non-empty line")
    if len(text) > MAX_CHARS or len(text.encode("utf-8")) > MAX_CHARS:
        raise SystemExit(f"entry too long: {len(text)} chars > {MAX_CHARS}")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise SystemExit("entry must end with exactly one trailing newline")


def main() -> None:
    text = ENTRY + "\n"
    validate(text)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
