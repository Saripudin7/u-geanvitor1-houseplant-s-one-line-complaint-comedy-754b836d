# SPDX-License-Identifier: MIT
"""Write a houseplant's one-line complaint to /output/entry.txt."""

import os

ENTRY = "Day seven without water: I've written my will—you get the empty pot, the cactus gets custody of the windowsill."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character gate"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
