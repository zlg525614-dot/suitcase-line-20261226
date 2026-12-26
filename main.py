"""Write the suitcase line to /output/entry.txt."""

import os

ENTRY = (
    "Still aching from your knee on my zipper and dusty from three airport floors, "
    "I have spent all week by the front door, guarding souvenirs you already forgot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
