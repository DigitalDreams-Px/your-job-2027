#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes a single one-line prediction/roast about what AI does to the
email marketer's job by 2027, to /output/entry.txt.
Stdlib only.
"""

import os

# One sentence, one beat: the marketer's last remaining job is taking
# the blame for the metric the AI already owns. 140-char gate applies.
LINE = (
    "By 2027 AI will write the emails, A/B test them against itself, "
    "and keep the email marketer just to apologise when unsubscribes win."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
