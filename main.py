#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict - one-liner entry for make.fun.

The alien reviews Earth like a disappointed tourist on a travel site:
the beaches are nice, but the dominant species stares at a glowing
rectangle eight hours a day and calls it "a living", and they invented
Monday. The joke works because the alien judges humanity by its most
absurd habit (screen-staring as work) and its most hated invention
(Monday), then delivers the tourist's ultimate verdict: would not
invade again.

Writes the single line (under the 199 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "1/5 stars. The beaches are nice but the dominant species stares at a glowing rectangle 8 hours a day and calls it 'a living.' They invented Monday. Would not invade again."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the line fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
