"""One-line recipe entry for The 3-Ingredient Home Recipe That Tastes Expensive."""

from pathlib import Path

LINE = (
    "Spaghetti, garlic, olive oil: toast sliced garlic pale gold, "
    "toss hard with starchy pasta water until it turns to silk "
    "— aglio e olio, restaurant-style."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= 160, "entry must stay within 160 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
