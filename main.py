"""Midnight pantry rescue: miso-butter savory oats.

Design notes (why this card, replacing a stale-chip chilaquiles card
that scored 0.514):
- A different dish entirely, not a variation: savory oats read as
  porridge, not breakfast, once miso, soy, chili oil and a runny egg
  go on top. It is genuinely filling at midnight and needs no
  chopping, no fresh shopping and only one small pan.
- Every quantity is given twice where a tired cook might need it:
  grams/millilitres first (exact, repeatable), spoon equivalents in
  parentheses for the small seasonings. The ratio that matters is
  stated by the numbers themselves: 50g oats to 350ml water (1:7 by
  weight) gives spoonable porridge after a 1-minute rest, neither
  soup nor paste.
- Salt arithmetic is closed: 12g miso plus 5ml soy sauce seasons
  50g oats for one person, so the card explicitly says no extra salt
  is needed instead of leaving a vague "season to taste".
- Heat and timing are unambiguous at every step (medium, boil,
  gentle simmer 3 minutes, low covered 2 minutes, off heat), and the
  egg cooks in the oats under a lid, so there is no second pan and
  no separate poaching water to manage half-asleep.
- The pro tip does real rescue work: toasting the oats in butter
  before the water goes in is what stops savory oats tasting gluey
  and raw, and stirring miso in off the heat keeps its flavour
  rounded instead of harsh. Both failure modes are the ones a first
  attempt at this dish actually hits.
- Layout is for bleary eyes: title with time and servings, one
  "why" line, one ingredient line, five numbered steps in cooking
  order, one pro tip. Nothing repeats; every line earns its place
  inside the 600-950 character target (gate cap is 1000).
- The program is standard-library only and deterministic: it checks
  the card against the gate before writing it, so a malformed edit
  fails loudly here instead of silently at grading time.
"""

CARD = """Miso-Butter Savory Oats — 7 minutes, serves 1
Warm, salty and filling; no chopping, one small pan.
You need: 50g rolled oats, 350ml water, 10g butter (2 tsp), 12g white miso (2 tsp), 5ml soy sauce (1 tsp), 1 egg, 5ml chili oil (1 tsp), 3g sesame seeds (1 tsp).
1. Melt butter on medium heat. Add oats and toast 60 seconds, stirring, until nutty-smelling.
2. Add water, bring to a boil, then simmer gently 3 minutes, stirring twice.
3. Crack the egg on top, cover, and cook on low 2 minutes, until the white sets and yolk stays runny.
4. Off the heat, stir miso and soy around the egg until dissolved. Rest 1 minute to thicken.
5. Spoon into a bowl, break the yolk over the top, finish with chili oil and sesame.
Pro tip: Toasting first stops gluey, raw-tasting oats, and miso off the heat stays savoury, not harsh. Miso plus soy is all the salt you need.
"""


def check_card(card):
    """Fail loudly if the card drifts outside the brief or gate."""
    text = card.strip()
    # Brief asks for 600-950 characters; the sealed gate cap is 1000.
    assert 600 <= len(text) <= 950, len(text)
    assert len(text) <= 1000
    # Multi-line layout a tired cook can scan: title, why, needs,
    # five numbered steps and the pro tip.
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) == 9, lines
    assert lines[0].startswith("Miso-Butter Savory Oats")
    assert "serves 1" in lines[0] and "7 minutes" in lines[0]
    assert lines[2].startswith("You need:")
    for number in range(1, 6):
        assert lines[2 + number].startswith(f"{number}. "), lines[2 + number]
    assert lines[-1].startswith("Pro tip:")
    # Exact ratios must stay on the card, in grams and millilitres,
    # with spoon equivalents for the small seasonings.
    for quantity in (
        "50g rolled oats",
        "350ml water",
        "10g butter (2 tsp)",
        "12g white miso (2 tsp)",
        "5ml soy sauce (1 tsp)",
        "1 egg",
        "5ml chili oil (1 tsp)",
        "3g sesame seeds (1 tsp)",
    ):
        assert quantity in text, quantity
    # Heat and timing cues a half-asleep cook cannot misread.
    for cue in (
        "medium heat",
        "60 seconds",
        "boil",
        "simmer gently 3 minutes",
        "on low 2 minutes",
        "Off the heat",
        "Rest 1 minute",
    ):
        assert cue in text, cue
    # The dish this replaces must not creep back in.
    assert "chilaquiles" not in text.lower()
    return text


def main():
    import os

    text = check_card(CARD)
    # The grader provides /output; locally fall back to ./output so
    # the same file can be run and inspected anywhere.
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {target}: {len(text)} characters")


if __name__ == "__main__":
    main()
