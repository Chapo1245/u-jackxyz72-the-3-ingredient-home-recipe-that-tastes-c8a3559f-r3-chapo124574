import os

LINE = (
    "2 eggs, 60g feta, 1 tsp chili crisp: fry feta dry till lacy, "
    "crack eggs on top, lid 90 seconds—shattering cheese, runny gold, "
    "chili warmth, hotel brunch."
)


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
