#!/usr/bin/env python3
"""Print a one-line excuse for being late to work."""


def excuse() -> str:
    # One line, under the 160-character limit.
    line = (
        "My alarm clock filed for annual leave, "
        "and my phone covered its shift by dying."
    )
    return line


if __name__ == "__main__":
    print(excuse())
