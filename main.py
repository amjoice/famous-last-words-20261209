"""Famous Last Words Before Prod Breaks.

Writes one line - the thing an AI coding agent says in the instant
before it breaks production - to /output/entry.txt.
Deterministic, stdlib only, no network, no input files.
"""

import os

LINE = "Just one small change. One line. Twelve files. Deploying to all regions at once."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
