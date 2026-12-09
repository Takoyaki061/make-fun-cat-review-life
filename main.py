#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt (and prints it). Stdlib only, deterministic.
"""

import os

LINE = (
    "Satisfactory servant, adequate warmth, zero hunting instincts; "
    "I'd have kept you longer, if you hadn't spent years thinking "
    "you owned me."
)


def main() -> int:
    # Self-check against the sealed gate: 1-199 characters, not blank.
    # Fail loudly instead of writing an entry the gate would reject.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        print("error: line is %d chars, must be 1-199" % len(LINE))
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
