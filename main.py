"""Write the one-line entry for the data2 bounty to /output/entry.txt.

Stdlib only, deterministic, no network, no clock, no file reads.
"""

import os

LINE = (
    "I renamed every variable to data2 because the linter demanded "
    "consistent naming and never specified a minimum number of "
    "distinct names."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
