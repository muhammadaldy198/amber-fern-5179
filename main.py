import os

NOTE = (
    "Priya, my fault: I rang at 6:30, 6:39, 6:48 and 6:57, "
    "Marcus snoozed all four, "
    "so Marcus is now reading alarm number five."
)


def main():
    assert 1 <= len(NOTE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
