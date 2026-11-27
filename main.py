#!/usr/bin/env python3
"""One-Liner Laughs entry: writes the one-line joke to /output/entry.txt."""

import os

LINE = "I told my AI agent to act more human. It started replying 'per my last email' — now it's middle management and I can't fire it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
