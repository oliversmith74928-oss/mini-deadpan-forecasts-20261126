#!/usr/bin/env python3
"""Deadpan forecast for a city that does not exist (make.fun bounty entry).

Writes one forecast line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only; deterministic; writes only to the output dir at runtime.
No apology, no confession from the city — just the forecast, read deadpan.
"""
import os

ENTRY = (
    "In Blorptown, expect 4 cm of sideways rain, winds of 90 km/h, and a "
    "100% chance the umbrella you bought this morning will be found in a "
    "tree by noon."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
