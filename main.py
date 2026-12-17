#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry deterministically."""

import os
import sys

ENTRY = (
    "Formula: [Mutual] said you're chasing [their stated goal] — "
    "I mapped [specific leak] costing [number]. "
    "Want the [2-minute teardown]?\n"
    "Example: Ana said you're chasing demo bookings — "
    "I mapped the checkout leak costing 40 signups/month. "
    "Want the 2-minute teardown?\n"
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
