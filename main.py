#!/usr/bin/env python3
"""Kitchen perfumery entry: writes one recipe text to /output/entry.txt.

Rebuilt 2026-12-22: exact drop counts for all 18 named J'adore notes,
explicit base -> heart -> top mixing order in three sentences, warm-teacup
blending, 14-day maceration and a patch-test safety note, inside the
900-character gate.
"""
import os
import sys

TEXT = """GOLDEN HOUR IN A TEACUP: inspired-by J'adore perfume oil, one 10 ml roll-on (original, not the proprietary formula).
Need dark glass roll-on, pipettes, 7.5 ml (7 g) jojoba; warm bottle in 40C water 5 minutes. Amounts are drops of fragrance oil, 49 total.
Base: vanilla 4, musk 4, cedar 2, blackberry 2.
Heart: jasmine 5, lily-of-the-valley 3, tuberose 3, freesia 2, rose 3, orchid 2, plum 2, violet 2.
Top: pear 3, melon 2, magnolia 3, peach 2, mandarin 2, bergamot (FCF) 3.
Mix: pour in jojoba, add base, swirl 10 seconds, rest 10 minutes. Add heart one by one, swirling 10 seconds, so jasmine and rose bloom over warm vanilla-musk. Add top last for the bright pear-bergamot lift; cap and shake 30 seconds.
Macerate 14 days cool and dark, shaking 5 seconds daily, then rest 24 hours.
Patch-test 1 drop inside elbow, wait 24 hours; stop if it itches/reddens. Keep off broken skin, out of eyes."""

TOP = ["pear", "melon", "magnolia", "peach", "mandarin", "bergamot"]
HEART = ["jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
         "orchid", "plum", "violet"]
BASE = ["musk", "vanilla", "cedar", "blackberry"]
REQUIRED = TOP + HEART + BASE + ["macerate", "Patch-test", "jojoba"]

if __name__ == "__main__":
    assert 1 <= len(TEXT) <= 900, len(TEXT)
    missing = [n for n in REQUIRED if n.lower() not in TEXT.lower()]
    assert not missing, missing
    # Tiers must appear base first, then heart, then top.
    assert TEXT.index("Base:") < TEXT.index("Heart:") < TEXT.index("Top:")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(out))
    os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
