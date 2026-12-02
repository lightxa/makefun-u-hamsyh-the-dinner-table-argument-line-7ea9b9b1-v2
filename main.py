"""One sharp dinner-table argument line about ice cubes.

The program emits a single unpopular food opinion as plain UTF-8 text,
one line and nothing else. The competition gate allows 1 to 180
characters, so the line below is kept comfortably inside that window.
"""

import os


DINNER_LINE = "Ice cubes are just frozen tap water the restaurant sells you by the glass, and yours is already half empty before your first sip."


def line_passes_gate(text):
    """Return True only when *text* fits the competition gate.

    The gate wants UTF-8 text of 1 to 180 characters, a single line,
    and more than just whitespace.
    """
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 180:
        return False
    if any(ord(ch) < 32 for ch in text):
        return False
    if not text.strip():
        return False
    return True


def pick_output_dir():
    """Resolve the output directory from the environment.

    OUTPUT_DIR wins, then MAKEFUN_OUTPUT_DIR, then the default /output.
    A blank value counts as unset, so an empty variable cannot point
    the program at the current directory by accident.
    """
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and value.strip():
            return value
    return "/output"


def main():
    """Validate the line, then write it to entry.txt in the output dir."""
    if not line_passes_gate(DINNER_LINE):
        raise SystemExit("entry line fails the gate")
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(DINNER_LINE)


if __name__ == "__main__":
    main()
