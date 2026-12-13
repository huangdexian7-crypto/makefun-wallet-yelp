"""Wallet Yelp review, one line only."""

from pathlib import Path

REVIEW = (
    "One star: he treats me like an ATM with feelings, funding 2 a.m. "
    "impulse buys and a gym subscription untouched since spring, then "
    "shakes me like I hid the rent."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    emit()
