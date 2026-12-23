"""One-line pitch tagline entry for make.fun.

Zero excuses.
"""

import os

ENTRY = (
    "Give it one line and a deadline; it returns a trophy, "
    "a receipt, and zero excuses."
)


def main() -> None:
    print(ENTRY)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
