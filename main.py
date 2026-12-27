"""Fridge complaint one-liner entry for make.fun.

Deterministic: every run writes exactly the same line.
"""

LINE = (
    "You open me 14 times a night, stare at the soup like it might confess, "
    "then order fries \u2014 I'm not your emotional support vending machine."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        try:
            with open("entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
