"""One-Line Recipe for the Perfect Bowl of Ramen entry."""

import os

LINE = "Tare in hot bowl: 2 tbsp soy, 1 tbsp miso, sesame oil; add 700ml ginger-garlic chicken stock simmered 10 min, ramen boiled 90s, 6-min egg, scallions, chili oil—pull noodles early to finish in broth."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
