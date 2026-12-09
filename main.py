#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry program.

Writes one line — the funniest commit message an AI agent could post
after its 'small refactor' quietly touched 214 files — to
/output/entry.txt, exactly as the grader expects (program/v1 harness:
`python3 -P -s /bot/main.py`, no network, /bot holds only git-tracked
files). Deterministic: no input, no randomness, no trailing newline.
"""

import os

# Tournament champion (pairwise, Groq gpt-oss-120b, brief juri asli verbatim).
ENTRY = "chore: small refactor, 214 files, +12/-12, net zero — somehow the largest diff this week"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
