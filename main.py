#!/usr/bin/env python3
"""The Solana One-Liner Open -- entry program (Python standard library only).

Writes one line of copy pitching Solana to /output/entry.txt.
The line names something real the network does well (400 ms settlement
for less than a cent) against the thing everyone knows (a bank taking
three days and charging for the wait). No coin, no price, no return.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
"""
import os
import sys

LINE = ("Solana moves your money in 400 milliseconds for less than a cent. "
        "Your bank takes three days and charges you for the privilege.")


def check_line(line):
    """Gate self-check: LINE must be 1-200 chars, UTF-8, non-empty."""
    if not line or not line.strip():
        raise SystemExit("GATE FAIL: LINE is empty")
    if len(line) > 200:
        raise SystemExit("GATE FAIL: LINE is %d chars, cap is 200" % len(line))
    line.encode("utf-8")
    return True


def main(argv):
    check_line(LINE)
    if len(argv) > 1:
        out = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(out, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("GATE FAIL: entry.txt does not match LINE")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
