"""40 Coughs at 3 A.M.: One Sick-Day Excuse.

Writes the single one-line excuse (131 characters, under the 160 limit)
to /output/entry.txt for the make.fun judge.
"""

import os

ENTRY = (
    "Boss, I can't come in \u2014 I coughed 40 times at 3 a.m., "
    "my neighbor asked if the exorcism needed help, and honestly, "
    "I think it does."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
