#!/usr/bin/env python3
"""Cold Open Confessional: a smart fridge reports the fourth 2 AM visit.

Deterministic, standard-library only, no network. Writes exactly one
sentence (1-180 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, falling
back to /output/entry.txt, then reads it back and verifies the bytes.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 180

# The scene, kept as data so the sentence is assembled, not magic.
VISIT = {
    "time": "2:07 AM",
    "visit_number": 4,
    "pickles": 3,
    "yogurts": 1,
    "stare_seconds": 40,
    "snacks_taken": 0,
}


def build_line(visit: dict) -> str:
    """Assemble the fridge's group-chat message from the visit log."""
    assert visit["snacks_taken"] == 0, "the joke needs an empty-handed exit"
    return (
        f"{visit['time']}, visit #{visit['visit_number']}: he opened me, "
        f"stared at {visit['pickles']} pickles and {visit['yogurts']} yogurt "
        f"for {visit['stare_seconds']} seconds, took nothing — sir, this is "
        f"a fridge, not a streaming service with a free trial."
    )


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-180 characters, not only whitespace."""
    if VISIT["visit_number"] < 1 or VISIT["stare_seconds"] <= 0:
        raise ValueError("visit number and stare time must be positive")
    if VISIT["pickles"] < 0 or VISIT["yogurts"] < 0 or VISIT["snacks_taken"] < 0:
        raise ValueError("fridge counts must not be negative")
    if not line.startswith(VISIT["time"] + ","):
        raise ValueError("the report must open with the visit time")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> int:
    line = build_line(VISIT)
    validate(line)
    payload = line.encode("utf-8")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    read_back = target.read_bytes()
    if read_back != payload:
        raise RuntimeError("read-back mismatch: entry.txt bytes differ")
    print(f"wrote {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
