import os

ENTRY = (
    "At 1:47 a.m. on 9 March 2022, I lent my cousin Leo $317.40 "
    "for a tow truck; by Christmas he'd repaid $61, the broken "
    "air fryer I'd given him for his birthday, and a card "
    "thanking me for the 'gift'."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
