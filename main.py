"""Write the single 5 A.M. alarm-clock line to /output/entry.txt, deterministically."""

import os

LINE = (
    "Good morning: I have notified the sun, the coffee, and your "
    "calendar; the only one not briefed is you."
)


def main() -> None:
    # One deterministic line, comfortably inside the 140-character gate.
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
