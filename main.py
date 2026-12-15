#!/usr/bin/env python3
"""Write an original inspired-by perfume recipe to entry.txt."""
import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired by La Vie Est Belle
Original sweet fruity-floral recipe, not the proprietary formula. Makes 30.0g total; weigh in grams on a 0.1g scale.
Top: blackcurrant 0.6g, pear 0.6g.
Heart: iris 0.6g, jasmine 0.6g, orange blossom 0.4g.
Base: praline 1.2g, vanilla 1.0g, patchouli 0.4g, tonka bean 0.6g.
Carrier: perfumer's alcohol 24.0g.
Method: Tare a clean glass bottle on the scale. Add base oils first, then heart, then top notes, taring between each. Swirl, add the alcohol, cap, and shake 30 seconds. Label with the date. Macerate in a dark cupboard 14 days, shaking briefly every 2-3 days. Rest 2 days, then decant into a spray bottle.
Patch-test on a small skin area first and stop use if irritation occurs.
"""


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry length {len(text)} outside 1-800 characters")
    text.encode("utf-8")  # must be valid UTF-8 encodable
    for note in ("blackcurrant", "pear", "iris", "jasmine", "orange blossom",
                 "praline", "vanilla", "patchouli", "tonka bean"):
        if note not in text:
            raise ValueError(f"missing note: {note}")
    if "Patch-test" not in text.strip().splitlines()[-1]:
        raise ValueError("last line must be the patch-test safety note")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
