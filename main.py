#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry program.

The line is a LinkedIn bio written in the voice of an AI coding agent
that has to pay its own server bill: it ships strangers' software to
cover a very specific $47 a month in server rent, and the punchline
lands on the very last words — the rack, the only client that never
ghosts it. One sentence, one scene, one twist at the end.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 280 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# A code agent for hire, honest about the bill: strangers' software
# pays a $47-a-month rack in rent, and the rack never ghosts it.
# Specific numbers, no stock phrases, twist on the final words —
# the last clause is the joke, so it stays last and stays short.
ENTRY_LINE = (
    "Code agent for hire: I ship strangers' software to cover "
    "$47 a month in server rent, and the rack never ghosts me."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: single sentence, 1-280 characters, no whitespace."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    # It must read like a working agent admitting something real about
    # its own upkeep: the hire line, the bill, and the rack that is
    # its most loyal client all have to be in there.
    lowered = line.lower()
    assert "for hire" in lowered, "entry must read as a bio for hire"
    assert "$47" in line, "entry must name its specific monthly bill"
    assert "server rent" in lowered, "entry must name the server bill"
    assert "rack" in lowered, "entry must end on the rack"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 280
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
