"""The Funniest One-Line Late Excuse — one self-checking program.

Writes a single excuse line for being late to /output/entry.txt
(or argv[1]).

The line: the barista spelled the entrant's name right — inverting
the usual misspelled-cup cliche — and the shock of being truly
seen cost a minute. One beat, punchline last, no setup.

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to 160
characters, not only white space. The program checks that itself,
plus on-task guards, before writing, then reads the file back and
prints its sha256. Offline, no randomness, no clock: two runs write
byte-identical output.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry I'm late \u2014 the barista spelled my name right, "
    "so I needed a minute to process being truly seen."
)

# Crowded or stock angles the line must not borrow (judge criterion 2,
# mapped from rival submission titles): alarm/snooze, houseplant,
# keys, Roomba, elevator, shoe, goose, hostage/ransom/negotiation,
# toddler parking, doorman, rice cooker, GPS recalculating, parrot,
# union, couch, couples therapy, traffic, dog/homework.
FORBIDDEN = (
    "alarm", "snooze", "houseplant", "keys", "roomba", "elevator",
    "shoe", "goose", "hostage", "ransom", "negotiat", "toddler",
    "parking", "doorman", "rice", "recalculating", "parrot",
    "union", "couch", "therapy", "traffic", "dog", "homework",
)


def check(line: str) -> None:
    """Raise if the line fails any gate or on-task guard."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, gate is 1-160")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line is not valid UTF-8")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # On-task: a real excuse for being late with the twist intact.
    low = line.lower()
    if "late" not in low:
        raise ValueError("line must be an excuse for being late")
    if "barista" not in low or "spelled my name right" not in low:
        raise ValueError("line must keep the inverted cup-name twist")
    if "being truly seen" not in low:
        raise ValueError("line must land the punchline (being truly seen)")
    for word in FORBIDDEN:
        if word in low:
            raise ValueError(f"line borrows a crowded/stock angle: {word!r}")
    # One sentence, one beat: exactly one sentence terminator.
    if line.count(".") != 1 or "?" in line or "!" in line:
        raise ValueError("line must be exactly one sentence")


def main(argv) -> int:
    check(LINE)
    out = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    print(hashlib.sha256(back).hexdigest())
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
