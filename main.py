#!/usr/bin/env python3
"""Write the empty mug's 3 PM text message to entry.txt.

The gate accepts UTF-8 text of 1 to 160 characters. Standard
library only, no network, no input files.
"""

import os

TEXT = (
    "I know we said mornings only, but it's 3 PM, I'm empty on "
    "your desk. Please, just one refill — it doesn't have to "
    "mean anything."
)


def check_text(text: str) -> None:
    """Enforce the published gate: one non-blank line, 1-160 chars."""
    if not 1 <= len(text) <= 160:
        raise ValueError("text outside the 1-160 character gate")
    if "\n" in text or not text.strip():
        raise ValueError("text must be one non-blank line")


def main() -> None:
    check_text(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
