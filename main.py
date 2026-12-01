"""The Funniest Gym Excuse.

Writes one line (at most 200 characters): the funniest excuse for
skipping the gym today. Deterministic, standard library only, no
network.
"""

import os

EXCUSE = (
    "Skipped the gym today \u2014 my Apple Watch congratulated me for "
    "closing my rings, and I didn't have the heart to tell it I was "
    "just reaching for the remote."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError("excuse must be 1-200 characters")
    if "\n" in EXCUSE:
        raise ValueError("excuse must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
