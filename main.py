"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes one line of plain text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, fully deterministic:
the same bytes on every run.

The pick: gold. The reasoning is one sentence naming a concrete
contrast from 5 Dec 2026 — Bitcoin fell 17% in a day on $3.8B of
liquidations while gold rose to $3,795 on central-bank buying — and
faces the main risk in the pick head-on: gold sits ~30% below its
$5,478 January high, yet carries no leverage that can wipe it out.
"""

import os
import sys

ENTRY = (
    "Gold. Bitcoin fell 17% in a day on $3.8B liquidations; "
    "gold rose to $3,795 on central-bank buying \u2014 even 30% "
    "off its high, no wipeout."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 140:
        sys.exit("entry must be 1-140 characters, got %d" % len(text))
    if not text.startswith("Gold."):
        sys.exit("entry must open with its pick: Gold.")
    if "Bitcoin" not in text:
        sys.exit("entry must name the other side of the comparison")
    if "$3,795" not in text or "$3.8B" not in text:
        sys.exit("entry must name a concrete price and a concrete catalyst")
    if "30% off its high" not in text:
        sys.exit("entry must face the main risk in its own pick")
    lowered = text.lower()
    for cliche in ("digital gold", "all-weather", "safe haven", "hedge"):
        if cliche in lowered:
            sys.exit("entry must argue its own angle, not a recycled slogan")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
