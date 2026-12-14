import os

ENTRY = "$45,800 on Friday Dec 18: BTC is down 26% in a month and just lost $47k, leaving the 52-week low at $45,575 as the next magnet."


def main() -> None:
    # Bounty rule: one line, at most 160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
