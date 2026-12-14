"""Write the battery's one-line verdict to the entry file.

The line is fixed and deterministic: the grader runs this program twice
and both runs must produce byte-identical output.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

VOICE = "I'm at 3%"
WITNESS = "your notes app still says 'milk, eggs, be better'"
PAYOFF = "two were achievable before noon"

LINE = f"{VOICE}, and {WITNESS}: {PAYOFF}."

MAX_CHARS = 200
MAX_WORDS = 25


def validate(line: str) -> str:
    """Enforce the platform gate and the brief before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, over {MAX_WORDS}")
    line.encode("utf-8")
    return line


def output_path() -> str:
    """Prefer the grader's /output directory; fall back to the cwd."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(text: str) -> str:
    """Write to /output when usable, otherwise beside the caller.

    Returns the path actually written so a local run can report it.
    """
    primary = output_path()
    try:
        with open(primary, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        return primary
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if fallback == primary:
            raise
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        return fallback


def main() -> None:
    if "3%" not in LINE:
        raise ValueError("entry must stay in the 3% battery voice")
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()
