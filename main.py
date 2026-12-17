"""Entry for make.fun competition u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.

Writes a single confessional line (<=140 characters) to /output/entry.txt.
Python standard library only.
"""

import os

LINE = (
    "'Work smarter, not harder,' my boss said, so I automated my job; "
    "IT found the script, promoted it to my desk, and fired me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
