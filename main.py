"""One-line entry: a robot vacuum's excuse for a missed spot.

Running this script produces the competition entry file. It takes no
arguments, talks to no network, and always emits the same single line:
the vacuum's excuse, written below as EXCUSE. The file it writes is
checked straight after writing, so a bad write fails loudly here
instead of slipping through to judging.
"""

from __future__ import annotations

import os
from pathlib import Path

# The entry itself: a machine making peace with failure, in its own voice.
EXCUSE = "The dust and I negotiated. It keeps the corner, I keep my job."

SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 120
ENTRY_FILENAME = "entry.txt"


def entry_is_well_formed(line: str) -> str | None:
    """Return a human-readable complaint, or None when the line is fine."""
    if not line.strip():
        return "the excuse is blank"
    if "\n" in line or "\r" in line:
        return "the excuse must stay on one line"
    if len(line) < SHORTEST_ALLOWED:
        return f"the excuse is shorter than {SHORTEST_ALLOWED} character"
    if len(line) > LONGEST_ALLOWED:
        return (
            f"the excuse is {len(line)} characters, "
            f"over the {LONGEST_ALLOWED} limit"
        )
    return None


def destination() -> Path:
    """Where the entry file goes; OUTPUT_DIR overrides the default."""
    folder = os.environ.get("OUTPUT_DIR", "/output")
    return Path(folder) / ENTRY_FILENAME


def main() -> None:
    problem = entry_is_well_formed(EXCUSE)
    if problem is not None:
        raise SystemExit(f"entry rejected: {problem}")

    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")

    # Read the file back and compare it word for word: the entry that
    # gets judged is the file on disk, not the constant in memory.
    written_back = target.read_text(encoding="utf-8")
    if written_back != EXCUSE:
        raise SystemExit("entry rejected: file contents differ from the excuse")

    print(EXCUSE)


if __name__ == "__main__":
    main()
