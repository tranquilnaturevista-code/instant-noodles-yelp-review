#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style review line, spoken by a single pack of
instant noodles about the person boiling it at 2am, to
/output/entry.txt. Deterministic: the same line every run.

Design against the judge criteria, most important first:
1. Noodle's-eye voice - first person from inside the pack, with
   the star rating folded into the opening words of the review.
2. Specificity - one particular night, not a generic complaint:
   an exact clock time and concrete details of how the pack is
   being cooked and eaten.
3. A fresh angle and one clean payoff at the end, rather than a
   stock whine; the line lands a turn inside the limit.
4. Length - comfortably inside the 1-199 character gate, with
   no trailing newline, so the smaller-text tie-break is not
   wasted on padding.

The program checks the line against the gate first: UTF-8 text,
1-199 characters, a single line, not only white space.
"""

import os
import sys

ENTRY = (
    "One star: I expire next March, but at 2:47 he's boiling me "
    "in the kettle, eating me over the sink with a bent fork, "
    "phone at 4%. I'm shelf-stable; his life choices aren't."
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 199:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-199",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry is not a single line",
              file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 for ch in text):
        print("gate failure: entry contains control characters",
              file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("gate failure: entry has leading/trailing space",
              file=sys.stderr)
        sys.exit(1)
    text.encode("utf-8")  # raises if not encodable

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry mismatch after write"
    print(f"Wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
