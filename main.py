"""Write the 5 A.M. alarm-clock text to /output/entry.txt."""

import os

LINE = (
    "Good morning! I bet the sunrise you'd be up before it, "
    "and I refuse to lose money to a giant ball of gas."
)


def main() -> None:
    # One deterministic line, comfortably inside the 140-character gate.
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
