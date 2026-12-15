"""Write a one-line status entry.

The joke treats scope creep as good news: the fix ballooned into a
rewrite, while the original bug was rebranded as a documented feature.
"""

import os

LINE = "Status: the one-line fix is now a three-day rewrite, but great news — the original bug has been promoted to a feature with documentation."


def main():
    assert "\n" not in LINE and LINE.strip() == LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
