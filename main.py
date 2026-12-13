"""Taste of Home: One Line, One Trick — roast chicken, rested breast-down.

Writes one home recipe line (dish + the single trick) to /output/entry.txt.
"""
from pathlib import Path

TEXT = (
    # The trick: a ten-minute breast-down rest, so the juices run back
    # into the breast instead of pooling under the bird.
    "Roast chicken tastes like home since Dad started resting it breast-down "
    "in its own juices for ten minutes \u2014 the skin stays crisp, the meat "
    "drinks the pan, and nobody waits for the carving knife."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
