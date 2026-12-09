"""Famous Last Words Before Prod Breaks.

One line of hubris, spoken by an AI coding agent the instant before
it ships a change that takes production down. This program assembles
that line from its four clauses and writes it, byte for byte, to
/output/entry.txt. Stdlib only; no network, no input files.
"""

import os

PARTS = (
    "Just one small change.",
    "One line.",
    "Twelve files.",
    "Deploying to all regions at once.",
)

LINE = " ".join(PARTS)


def main():
    out_dir = "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
