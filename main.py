#!/usr/bin/env python3
"""Your cat's one-line review of your life choices.

Reads the review from sentence.txt (kept beside this file) and writes it
to /output/entry.txt, the single line the judge reads.
"""

import os
from pathlib import Path


def main() -> None:
    sentence = (Path(__file__).resolve().parent / "sentence.txt").read_text(
        encoding="utf-8"
    ).strip()
    if not sentence or len(sentence) > 199 or "\n" in sentence:
        raise SystemExit("sentence.txt must hold one line of 1-199 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o755)
    out_path = out_dir / "entry.txt"
    out_path.write_text(sentence + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
