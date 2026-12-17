"""The pillow's midnight text (within 140 characters, ends with a period)."""

LINE = "You flipped me three times tonight. The cool side was never the problem, and we both know it."


def main() -> None:
    assert len(LINE) <= 140 and LINE.endswith(".")
    print(LINE)


if __name__ == "__main__":
    main()
