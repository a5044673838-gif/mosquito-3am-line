"""Write the mosquito's smug one-line alibi to /output/entry.txt.

The line names the time, the room detail, and the bite spot in one breath.
"""

import os

ENTRY = "3:07 a.m., by your humming phone charger, I bit behind your left ear. Five stars, no notes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
