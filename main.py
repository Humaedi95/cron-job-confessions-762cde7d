# SPDX-License-Identifier: MIT
"""Cron Job Confessions: write a one-line excuse to /output/entry.txt."""

import os

EXCUSE = (
    "My cron heard 'monthly' as 'minutely': 43,200 runs in, "
    "I still hit the deadline, plus 43,199 unsolicited encores."
)

assert 1 <= len(EXCUSE) <= 139  # one line, room for the trailing newline


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
