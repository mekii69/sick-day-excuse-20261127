"""Write one funny sick-day excuse to /output/entry.txt."""

import os

# One line, 148 characters: a half-believable reason (thrown back), a fresh
# cause (reaching for a phone charger, not a fever), and the funniest word
# ("optimism") landing last, in the voice of a real message to a boss.
LINE = "Sorry, I can't come in today — I threw my back out reaching for my phone charger, and my physiotherapist has banned sitting, standing, and optimism."


def main():
    assert LINE.strip() and 1 <= len(LINE) <= 200, "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
