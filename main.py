#!/usr/bin/env python3
"""Coco Mademoiselle inspired-by DIY perfume recipe entry.

Draft notes (internal versions considered):
- v1: generic note list with drops only; rejected, reads like a label.
- v2: added a Sunday-afternoon mixing scene but steps were vague on order.
- v3 (chosen): base-first "warm coat" order, exact drops for a 10 ml bottle,
  a minute-10 / hour-3 smell timeline so a beginner can check it worked,
  and two concrete fixes (too sharp / too sweet). Safety note included:
  patch test, personal use, inspired-by not the brand formula.
- v4 revision: tightened wording to stay comfortably under the 800-char gate
  while keeping every public note (orange, bergamot, rose, jasmine, lychee,
  patchouli, vetiver, vanilla, white musk) and the 48-hour rest; dropped a
  redundant "shake well" line so the ordered steps stay scannable.
Gate: /output/entry.txt must be UTF-8, 1-800 characters, not only whitespace.
"""
import os
from pathlib import Path

ENTRY = (
    "Make 10 ml in a clean spray bottle. "
    "1) Add 8 ml perfumer's alcohol (or 190-proof vodka). "
    "2) Base first, the warm coat: 6 drops patchouli, 3 vetiver, "
    "4 vanilla extract, 4 white-musk fragrance oil; swirl 10 seconds. "
    "3) Heart: 8 drops rose oil, 6 jasmine oil, 3 lychee fragrance oil; swirl again. "
    "4) Top last: 10 drops sweet orange, 8 bergamot. "
    "Cap, shake 20 seconds, rest 48 hours in a dark drawer, shaking once daily. "
    "Spray once on a wrist: citrus flashes first, rose-jasmine blooms by minute 10, "
    "patchouli-vanilla still lingers at hour 3. "
    "Too sharp? Add 2 drops vanilla. Too sweet? Add 2 bergamot. "
    "Inspired-by only, not the brand formula; patch-test 24 h, keep off broken skin, "
    "personal use, not for sale."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
