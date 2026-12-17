# SPDX-License-Identifier: MIT
"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

ENTRY = (
    "Checkout charged me $1,899 for an 84-inch couch after I measured my "
    "31-inch doorway, called the warning 'negativity,' and clicked Buy to "
    "prove size is a mindset."
)


def render() -> str:
    return ENTRY + "\n"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(render())


if __name__ == "__main__":
    main()
