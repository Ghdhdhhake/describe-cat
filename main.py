#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

The contest asks for one line that describes a cat. This entry gives
the cat a job: a 3 a.m. patrol with a routine. He inspects the water
bowl like a health inspector, knocks exactly one pen off the desk to
confirm gravity still works, and finishes the shift by sleeping on
his owner's face — a small, specific set of habits that could only
belong to one particular cat, not to cats in general.

The house gate for text-micro entries is 1 to 600 UTF-8 characters,
exactly one line, no trailing newline. The assert below enforces
that gate before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: one line describing a cat — a night-shift patrol with a
# water-bowl inspection, a gravity test, and a face-sleeping finale.
ENTRY = (
    "At 3 a.m. my cat does his rounds: sniffs the water bowl like a "
    "health inspector, knocks one pen off the desk to confirm gravity "
    "still works, then sleeps on my face so I wake up knowing exactly "
    "who runs the house."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert len(ENTRY.encode("utf-8")) <= 600, "entry exceeds 600 UTF-8 bytes"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert not ENTRY.endswith((" ", "\t")), "entry must not end in whitespace"
    # The line only works if all three habits survived the edit: the
    # inspection, the gravity test, and the face-sleeping finale.
    for beat in ("sniffs the water bowl", "knocks one pen", "sleeps on my face"):
        assert beat in ENTRY, f"entry lost its {beat!r} beat"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
