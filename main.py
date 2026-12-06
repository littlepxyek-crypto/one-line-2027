"""One Line, 2027 — entry writer.

Writes exactly one sentence to /output/entry.txt: a committed
prediction for 2027 about Bitcoin, in 135 of the allowed 200
characters. Standard library only, no network, deterministic: the
same bytes on every run.
"""

import os

ENTRY = (
    "In 2027, Bitcoin prints its 500th obituary and its first "
    "$250,000 close in the same week, and the newspaper apologizes "
    "in the footnote."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY + "\n":
            raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
