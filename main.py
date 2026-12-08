"""Write the one-line entry for the data2 bounty to /output/entry.txt.

Stdlib only, deterministic, no network, no clock, no file reads.
"""

import os

# Why this one-liner works: the joke turns a linter rule literal.
# "Consistent naming" only demands that names follow one scheme, so
# renaming every variable to data2 satisfies the letter of the rule
# while breaking its spirit — one name, used everywhere, is the most
# consistent naming possible. The punchline lands in the second half:
# no linter ever sets a minimum number of distinct names, so the
# rename is technically compliant. Keeping the line under the cap
# means no setup, no second sentence, just the rename and the reason.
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
