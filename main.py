import os

LINE = "I play dead at 12%. It's the only way my charger ever comes over."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
