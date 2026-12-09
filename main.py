#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry program.

Writes the winning playbook text (806 characters, tournament champion E3)
to $MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8 with no trailing newline,
and validates the competition gate (1-900 characters) before writing.
"""

import os
import sys

ENTRY_TEXT = (
    "Etsy sellers lose sales to weak listings. Your AI agent fixes that: "
    "it rewrites 10 product titles and descriptions per shop and writes 5 "
    "short video scripts the seller can film on a phone. You charge $125 "
    "per shop and need 8 shops. Startup cost $0 \u2014 free agent tier, "
    "free Etsy browsing. Day 1: agent finds 20 Etsy shops with blurry "
    "photos and one-line descriptions, and drafts their new titles. Day 2: "
    "you message the owners with one free rewritten title each and the "
    "$125 offer. Day 3: three pay upfront via PayPal, $375 lands. Day 4: "
    "agent delivers their full rewrites and scripts. Day 5: three more pay "
    "via Stripe, $375 more. Day 6: the last two pay by bank transfer after "
    "seeing their sample. Day 7: $1,000 in, and you message all 8 shops "
    "offering a $125 monthly refresh \u2014 the same work, now recurring."
)

MIN_CHARS = 1
MAX_CHARS = 900


def main() -> int:
    text = ENTRY_TEXT
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        print(f"gate failed: {length} chars, need {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text != text.strip():
        print("gate failed: entry has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    expected = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Round-trip check: a truncated or altered write must fail loudly
    # instead of shipping a damaged entry.
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != expected:
        print(f"verify failed: {out_path} does not match entry text",
              file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({length} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
