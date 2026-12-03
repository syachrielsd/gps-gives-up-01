"""Where the GPS Finally Gives Up — make.fun entry.

Writes one funny line in the voice of a GPS navigation device at the
moment it finally gives up on the driver, to <output>/entry.txt.
The line is the tournament winner from candidates.md (#A1): the device
reads out the driver's rap sheet (14 ignored turns, 3 U-turns, one very
patient bridge), quits ("I am done"), then betrays the driver to a human
witness at the petrol station who has watched him circle twice — the
punch sits in the final clause, per the 26 Nov winner rules.

Stdlib only. The output directory is resolved from MAKEFUN_OUTPUT_DIR,
falling back to /output, then ./out next to this file. Sources are
resolved from this file's own directory, never from process.cwd().
"""

import os
import sys

LINE = (
    "You have ignored 14 turns, 3 U-turns, and one very patient bridge. "
    "I am done. From here, ask the man at the petrol station — he has "
    "watched you circle twice."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def check_gate(line: str) -> None:
    """Enforce the sealed gate ourselves: UTF-8 text, 1-200 chars,
    not only whitespace. Fail loudly rather than emit an invalid entry.
    Also refuse the brief's banned stock phrasing (recalculating /
    signal loss / fastest route) so a future edit cannot silently
    submit a line the judge brief explicitly marks as stale."""
    line.encode("utf-8")  # raises if not valid UTF-8
    if not (1 <= len(line) <= 200):
        raise ValueError(f"entry is {len(line)} chars, gate needs 1-200")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    lowered = line.lower()
    for banned in ("recalculat", "signal lost", "fastest route"):
        if banned in lowered:
            raise ValueError(f"entry uses banned stock phrasing: {banned!r}")


def main() -> int:
    check_gate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
