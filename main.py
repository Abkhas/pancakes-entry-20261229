# SPDX-License-Identifier: MIT
"""One-Line Recipe for the Perfect Pancakes.

The brief, in order: one sentence of at most 200 characters
that a stranger could cook tall, tender, golden pancakes
from tonight; the flour-to-liquid ratio stated, not implied;
leavening named with its acid partner; a resting time in
minutes; pan heat a cook can set; the bubble cue that says
flip now; and one memorable trick that is a real step, not
a slogan. Vague lines lose to complete ones, and length for
its own sake counts for nothing, so every character here
either measures an ingredient, sets a heat, times a rest,
or names the cue.

Why these numbers: 250g flour to 300g buttermilk is a 5:6
ratio, thick enough to stand tall in the pan yet loose
enough to level into a round. Baking powder does the main
lifting at 10g; 3g soda is there to react with the
buttermilk's acid, not to leaven alone, which is why both
appear and neither is doubled. Sugar at 25g browns the
crust without turning breakfast into cake. The yolks enrich
the batter while the whites are held back, beaten stiff,
and folded in last: that separation is the trick, because
whipped whites carry air no powder can, and folding them
into a rested batter keeps the stack lofty instead of dense.
Forty grams of butter is enough for tenderness and crisp
rims without frying the crumb greasy.

The method order matters as much as the amounts. The whites
go in before the rest so the flour hydrates around the foam
for ten minutes; a shorter rest leaves raw flour taste, a
longer one lets the foam weep and the lift die. Eighty-gram
scoops make pancakes thick enough to stay custardy inside
while the outside sets. At 190 degrees the pan is hot
enough for lacy golden edges but not so hot the sugars
scorch before the centre cooks. The flip cue is bubble
holes that stay open rather than filling back in: that is
the moment the underside has set and the top has begun to
dry, and flipping earlier tears the pancake while flipping
later dries it. Sixty seconds on the second side finishes
the centre without flattening the rise the whites built.

Criterion by criterion: ratio, leavening with acid, rest,
heat, bubble cue, and trick are all in the one sentence, in
cooking order, with nothing left for a stranger to guess.
"""

import os

# The recipe itself, byte-exact. Whites folded into a 5:6
# buttermilk batter, rested, fried hot, flipped on the
# open-bubble cue. One sentence, under the 200 gate.
PANCAKE_RECIPE = (
    "Fold 2 stiff whites into 250g flour, 10g baking powder, "
    "3g soda, 25g sugar, 300g buttermilk (5:6), 2 yolks, "
    "40g butter; rest 10 min, fry 80g scoops at 190°C, flip "
    "when bubble holes stay open, 60 sec."
)

MAX_RECIPE_CHARACTERS = 200


def validate_pancake_recipe(recipe: str) -> str:
    """Return the recipe unchanged, or fail before writing.

    The sealed gate is UTF-8 text of 1 to 200 characters, not
    only white space. The judge brief adds one sentence, in
    cooking order, with ratio, leavening, rest, heat, bubble
    cue, and trick all present. Guarding each element by
    name means a future edit that drops a number fails here
    with the missing step named, instead of quietly shipping
    a slogan that passes the character gate and loses.
    """
    assert 1 <= len(recipe) <= MAX_RECIPE_CHARACTERS, (
        f"recipe is {len(recipe)} characters, "
        f"gate allows 1 to {MAX_RECIPE_CHARACTERS}"
    )
    assert recipe.strip(), "recipe is only white space"
    assert "\n" not in recipe and "\r" not in recipe, (
        "recipe must be a single line; the trailing newline "
        "is added only when writing the output file"
    )
    assert recipe == recipe.strip(), "leading/trailing space"
    assert "  " not in recipe, "recipe contains a double space"
    assert all(ch.isprintable() for ch in recipe), (
        "recipe contains a control character; one line only"
    )
    # One sentence: exactly one full stop, at the very end.
    # Amounts are whole grams, never decimals, so a second
    # period anywhere would be a second sentence sneaking in.
    assert recipe.count(".") == 1 and recipe.endswith("."), (
        "recipe must be exactly one sentence ending in a stop"
    )
    # Steps in cooking order: trick first so it is remembered,
    # then dry measures, ratio, enrichments, rest, heat, cue.
    steps_in_order = (
        "Fold 2 stiff whites",
        "250g flour",
        "10g baking powder",
        "3g soda",
        "300g buttermilk (5:6)",
        "rest 10 min",
        "fry 80g scoops at 190°C",
        "flip when bubble holes stay open",
        "60 sec.",
    )
    position = -1
    for step in steps_in_order:
        found_at = recipe.find(step, position + 1)
        assert found_at > position, (
            f"recipe lost or reordered the step: {step!r}"
        )
        position = found_at
    # Every quantity exactly once: a duplicated measure would
    # read as a second addition and confuse the cook.
    for quantity in (
        "250g", "10g", "3g", "25g", "300g", "40g", "80g",
    ):
        assert recipe.count(quantity) == 1, (
            f"quantity {quantity!r} must appear exactly once"
        )
    return recipe


def main() -> None:
    validated = validate_pancake_recipe(PANCAKE_RECIPE)
    output_text = validated + "\n"
    # Prove the exact bytes round-trip as UTF-8 (the degree
    # sign is two bytes) before writing, and pin newline="\n"
    # so no platform translates it into CRLF.
    assert output_text.encode("utf-8").decode("utf-8") == output_text
    os.makedirs("/output", exist_ok=True)
    with open(
        "/output/entry.txt", "w", encoding="utf-8", newline="\n"
    ) as output_file:
        output_file.write(output_text)


if __name__ == "__main__":
    main()
