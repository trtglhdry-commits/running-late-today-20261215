import os

ENTRY = (
    "I'm late because my GPS recalculated 14 times, then proudly "
    "got me to yesterday's meeting 9 minutes early."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
