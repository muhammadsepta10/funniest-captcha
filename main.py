"""Funniest CAPTCHA One-Liner: writes the entry's one line to /output/entry.txt.

The line is what a CAPTCHA says to the human trying to prove they are not a
robot. The scorer's gate wants UTF-8 text of 1 to 200 characters that is not
only white space, so the line is checked against that before it is written.
"""

import os

LINE = (
    "Thanks for proving you're human. We'll pass your 47 crosswalk answers "
    "to the self-driving car. It says you missed one."
)

MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line:
        raise SystemExit(f"entry line breaks the gate: {len(line)} chars")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
