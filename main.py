"""Aglio e olio, written as a single recipe line.

Three pantry staples carry the whole dish: spaghetti for body, garlic
for perfume, olive oil for richness. The restaurant trick is not a
fourth ingredient but technique -- the cloudy, starch-loaded water the
pasta cooked in, tossed hard with the garlic oil until the two liquids
emulsify into a glossy sauce that clings to every strand instead of
pooling at the bottom of the bowl. Pale-gold garlic matters too: one
shade darker and the oil turns bitter, one shade paler and it tastes
raw. The line below packs the shopping list, the colour cue, and the
emulsion into the contest's 160-character budget.
"""

from pathlib import Path

# The entry itself: ingredients first, then the move that makes it
# taste like a trattoria plate rather than a dorm-room fallback.
RECIPE_LINE = (
    "Spaghetti, garlic, olive oil: toast sliced garlic pale gold, "
    "toss hard with starchy pasta water until it turns to silk "
    "— aglio e olio, restaurant-style."
)

CHARACTER_BUDGET = 160
OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line.strip():
        raise ValueError("the recipe line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the recipe must stay on one line")
    if len(line) > CHARACTER_BUDGET:
        over = len(line) - CHARACTER_BUDGET
        raise ValueError(f"the recipe is {over} characters too long")


def write_entry(line: str, destination: Path = OUTPUT_PATH) -> None:
    """Create the output folder if needed and drop the line in."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    check_line(RECIPE_LINE)
    write_entry(RECIPE_LINE)
    print(RECIPE_LINE)


if __name__ == "__main__":
    main()
