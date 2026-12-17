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
    # Gate guard: exactly one line of 1-140 characters, checked before writing.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # newline="\n" pins LF line endings on every platform (no CRLF surprise).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
