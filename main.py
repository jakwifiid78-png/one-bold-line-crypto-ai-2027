#!/usr/bin/env python3
"""One Bold Line: Crypto + AI 2027 — make.fun contest entry.

Writes a single bold prediction about crypto and AI in 2027 to
entry.txt inside the output directory. The output directory defaults
to /output and can be overridden with the OUTPUT_DIR environment
variable.
"""

import os

# Single bold prediction line.
LINE = (
    "By December 2027, over a million AI agents will hold their own "
    "crypto wallets and pay each other for work, with no human "
    "approving a single transaction."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"Wrote prediction to {entry_path}")


if __name__ == "__main__":
    main()
