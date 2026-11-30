"""Entry for make.fun's Pets Complain: One Line, One Laugh.

Writes one line (at most 140 characters) to /output/entry.txt: the
household pet's formal complaint about the smart feeder that
replaced the one job the human was good at. Standard library only.
"""

import os

COMPLAINT = (
    "The human bought a $200 'smart feeder' to replace the only job "
    "he was actually good at."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..140 characters.
    assert 1 <= len(COMPLAINT) <= 140, len(COMPLAINT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(COMPLAINT + "\n")


if __name__ == "__main__":
    main()
