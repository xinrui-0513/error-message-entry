#!/usr/bin/env python3
"""Funniest Error Message entry (v3): writes one error message to /output/entry.txt."""
import os
NOTE = "Error 404: Motivation not found. Last seen 3 coffees ago; it left no forwarding address and took the deadline with it."
assert 1 <= len(NOTE) <= 180, "entry must be 1 to 180 characters"
assert len(NOTE.split()) <= 25, "entry must be at most 25 words"
assert NOTE.startswith("Error 404"), "entry must carry a realistic error code"
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
