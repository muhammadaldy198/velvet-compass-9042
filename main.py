# SPDX-License-Identifier: MIT
import os

LINE = (
    "Can't come in: my cough set off my watch's crash detection "
    "twice, so it alerted my emergency contact: my mother."
)


def main():
    # Gate: one line, 1-160 UTF-8 characters, not only white space.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
