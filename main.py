#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins entry.

Writes one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): the excuse sent after
missing a 9 AM call.

The line dodges the worn standards -- no alarm clock,
no traffic, no oversleeping. Instead it is a morning
everyone has actually lived: the connection froze one
minute in, mid-nod, and the speaker's whole update was
delivered by a still image. The sting is in the tail:
frozen and silent turns out to be the most attentive
the sender has ever been in a meeting, which is both
the confession and the punchline, with no explanation
bolted on.

Gate: UTF-8 text of 1 to 120 characters, not only
whitespace. Pure standard library, deterministic, no
network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I missed the 9 AM call \u2014 I froze mid-nod "
    "at 9:01 and spent it as a statue, my most attentive "
    "meeting yet."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what
    # we wrote -- one frozen nod, held for the whole call.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
