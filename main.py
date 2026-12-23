#!/usr/bin/env python3
"""Write a reusable two-line image prompt to entry.txt.

The prompt frames any subject as a large taped photograph filling a bare
wall, forcing exactly one concrete detail: one peeling tape corner.
Replace [subject] with anything — a face, a mountain, a meal, a building —
and the scene stays believable.
"""

import os

LINE_1 = (
    "A large taped photograph of [subject] filling a bare wall, "
    "one yellowed tape corner peeling and curling away"
)
LINE_2 = "one peeling tape corner"


def main() -> None:
    entry = LINE_1 + "\n" + LINE_2
    assert 1 <= len(entry) <= 140, f"entry must be 1-140 characters, got {len(entry)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
