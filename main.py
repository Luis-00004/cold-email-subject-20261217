#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry deterministically.

The entry is one fill-in formula plus one filled example. Its four slots
are decisions the sender re-makes for every prospect, not fixed wording:

1. Mutual -- a named person both sides know, so the line opens with
   borrowed trust instead of a cold claim about the sender.
2. Stated goal -- the outcome the prospect has already said they want,
   quoted in their terms, so relevance is shown rather than asserted.
3. Quantified leak -- one specific, observable problem paired with a
   number for what it costs, so the pain is concrete and checkable.
4. Tiny asset -- a small, named deliverable (here, a 2-minute teardown)
   offered as a yes/no question, so replying costs almost nothing.

Keeping the slots explicit is what makes the formula reusable: swap the
four values per prospect and the structure still holds. The entry text
itself is fixed below and written byte-for-byte, so re-runs are stable.
"""

import sys
from pathlib import Path

ENTRY = (
    "Formula: [Mutual] said you're chasing [their stated goal] — "
    "I mapped [specific leak] costing [number]. "
    "Want the [2-minute teardown]?\n"
    "Example: Ana said you're chasing demo bookings — "
    "I mapped the checkout leak costing 40 signups/month. "
    "Want the 2-minute teardown?\n"
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def write_entry(output_path: Path) -> None:
    """Write ENTRY to output_path as UTF-8, creating parent dirs first."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


def main(argv: list[str]) -> None:
    output_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path)


if __name__ == "__main__":
    main(sys.argv)
