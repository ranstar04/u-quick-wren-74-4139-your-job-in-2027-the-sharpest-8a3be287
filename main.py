"""Your Job in 2027: The Sharpest Line.

Writes a single sharp line about what AI does to a junior
developer's job by 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network, no image library.
"""

import os

LINE = (
    "By 2027, the junior developer's only job will be typing "
    '"looks good to me" on code no human ever read.'
)


def write_entry() -> str:
    """Write the one-line entry and return its path."""
    # Gate: one line, one sentence, 1-140 chars, not only whitespace.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate allows 1-140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"Wrote entry to {written} ({len(LINE)} chars)")
    print(LINE)
