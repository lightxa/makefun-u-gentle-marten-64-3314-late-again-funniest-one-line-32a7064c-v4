#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse (variant 4).

Writes a single deadpan excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library, deterministic, no network.

The joke: the bus driver pulls over mid-route to finish his
crossword and refuses to move until nine across is solved, so the
narrator arrives late through no fault of their own. One concrete
incident, a straight face throughout, and the laugh lands in the
final words. New angle versus the earlier variants: no animal, no
household appliance, no HR, no resignation; the blocker is a
stranger's stubbornness on public transport, told in the narrator's
own calm voice to the boss.
"""

import os

# One beat only: the bus driver will not drive until the crossword
# is finished. The punch lands at the end, on "nine across".
EXCUSE = (
    "Sorry I'm late, the bus driver pulled over to finish his "
    "crossword and refused to move until nine across was solved."
)


def write_entry(path, text):
    """Write one line of text to path, UTF-8, with a trailing newline."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def validate(text):
    """Enforce the kit gate: 1 to 159 chars, one line, not blank."""
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1 to 159 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")


def main():
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), EXCUSE)


if __name__ == "__main__":
    main()
