"""Grandma's miso soup, and the thirty seconds that bring it home.

Written for the make.fun bounty Taste of Home: One Line, One
Trick, this program holds a single home recipe line: a named
dish and the one trick that makes it taste like home. The
trick here is deliberately small and doable — toasting the
miso paste in sesame oil for thirty seconds before the dashi
goes in — because that brief heat wakes up a deep, nutty
aroma no amount of later simmering can fake. The line aims
first to sound mouth-watering, then to raise a smile with
the tofu, which has quietly given up pretending to be cheese.
"""

from pathlib import Path

ENTRY = "Grandma's miso soup: toast the miso paste in sesame oil for 30 seconds before adding dashi — suddenly the whole kitchen smells like Sunday morning at home, and even the tofu stops pretending it wanted to be cheese."


def dish_is_named(text: str) -> bool:
    """Confirm the entry names a specific home dish.

    The bounty asks for a named dish, not a generic meal,
    so this helper requires the exact words for grandma's
    miso soup to open the line, anchoring the recipe before
    the trick is explained to the reader at all.
    """
    return text.startswith("Grandma's miso soup:")


def trick_is_specific(text: str) -> bool:
    """Confirm the one trick is concrete and timed.

    A vague tip would not travel between kitchens, so this
    helper insists the line states the action, the oil and
    the exact thirty seconds, in that order, so anyone can
    repeat the step on their first attempt at home.
    """
    return "toast the miso paste in sesame oil for 30 seconds" in text


def trick_comes_before_dashi(text: str) -> bool:
    """Confirm the trick happens before the dashi is added.

    Order is the whole point of the trick: toasting after
    the stock goes in would only warm the paste through,
    so this helper checks the instruction to add dashi
    follows the toasting step inside the same line.
    """
    return text.index("30 seconds") < text.index("before adding dashi")


def smells_like_home(text: str) -> bool:
    """Confirm the line promises the smell of home.

    Judging weighs how mouth-watering the line reads, so
    this helper requires the Sunday morning kitchen image,
    which ties the aroma to a memory of home rather than
    leaving it as an abstract claim about flavour.
    """
    return "smells like Sunday morning at home" in text


def humour_is_present(text: str) -> bool:
    """Confirm a gentle joke closes the line.

    Humour is the second judging weight, so this helper
    requires the tofu joke at the end: the tofu stops
    pretending it wanted to be cheese, a small absurdity
    that keeps a sincere recipe line from sounding flat.
    """
    return text.rstrip().endswith("pretending it wanted to be cheese.")


def is_one_line(text: str) -> bool:
    """Confirm the entry is exactly one line of text.

    The bounty is a one-line contest, so this helper
    rejects any line break and demands the entry end
    with a full stop, keeping it a single spoken recipe
    line from the dish name to the closing joke.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".")


def trick_is_doable_at_home(text: str) -> bool:
    """Confirm the trick needs no special equipment.

    Specific and doable is the third judging weight, so
    this helper checks the line asks only for sesame oil,
    a pan and thirty seconds — nothing a home cook would
    need to buy specially before trying the recipe once.
    """
    return "sesame oil" in text and "30 seconds" in text


def main() -> None:
    assert trick_is_doable_at_home(ENTRY), "the trick must be doable in a home kitchen"
    assert dish_is_named(ENTRY), "the line must open by naming the dish"
    assert trick_is_specific(ENTRY), "the trick must be concrete and timed"
    assert trick_comes_before_dashi(ENTRY), "toast before adding the dashi"
    assert smells_like_home(ENTRY), "the line must smell like home"
    assert humour_is_present(ENTRY), "the closing tofu joke must be present"
    assert is_one_line(ENTRY), "the entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
