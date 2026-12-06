"""Rice cooker one-liner entry.

Writes the single judged line to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "Three nights a week you press Warm, not Cook, "
    "and blame me at dawn. I kept your raw rice warm. Faithfully."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())


if __name__ == "__main__":
    main()
