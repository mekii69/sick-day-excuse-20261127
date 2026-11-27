"""Write one funny sick-day excuse to /output/entry.txt."""

import os

LINE = "Sorry, I can't come in today — I sneezed in the shower and threw my back out, and now I walk like a folding chair in a hurricane."


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
