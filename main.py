#!/usr/bin/env python3
"""One-line review of the most boring everyday object: a doorstop.

Writes the review, deterministically, to /output/entry.txt.
"""

LINE = "The doorstop has held the same door open for six years without a single complaint, promotion, or day off \u2014 the most reliable employee in this house, and it isn't even paid."


def main():
    # The bounty gate: one line, 1 to 200 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, "line breaks the gate"
    assert LINE.strip(), "line must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
