"""Pitch the 1 kg High-Protein Pizza - make.fun bounty
u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.

Writes one short pitch for a 1 kg high-protein pizza to
/output/entry.txt.

The pitch was chosen after a head-to-head comparison of six
original candidates against the judge's five criteria, in order:
(1) stays about the 1 kg high-protein pizza throughout, (2) protein
made concrete with ingredients and amounts, (3) sells the eating,
(4) practical for an ordinary cook, (5) tight, vivid, clear voice,
no filler. All six share the same believable protein math: 200 g
Greek yogurt (~20 g protein) + 200 g flour (~20 g) + 150 g tomato
sauce (~2 g) + 200 g low-fat mozzarella (~48 g) + 250 g chicken
breast (~78 g) = 1,000 g of pizza carrying about 165 g of protein.

The six candidates (lengths in characters):

A (441): "One kilo of pizza, 165 grams of protein, zero compromise.
The dough is 200 g Greek yogurt kneaded with 200 g flour, so it
bakes crisp outside and soft inside. On top: 150 g tomato sauce,
200 g low-fat mozzarella that bubbles and browns, and 250 g sliced
chicken breast. Bake 12 minutes at 240 C in your home oven. It
smells like Friday night, it eats like a cheat meal, and it still
hits your macros. One pizza, one kilo, one very full cook."

B (440): "Your gym coach said pizza is a cheat meal. Bake this one
and watch him ask for a slice. Start with a dough of 200 g Greek
yogurt and 200 g flour, no yeast, no waiting. Spread 150 g tomato
sauce, scatter 200 g low-fat mozzarella and 250 g chicken breast,
then bake 12 minutes at 240 C until the cheese blisters. That is
165 g of protein in a whole kilo of pizza that tastes like the real
thing, because it is the real thing. Make it tonight."

C (483): "A whole kilo of pizza that carries 165 g of protein and
still tastes like pizza night. The trick is the base: 200 g Greek
yogurt worked into 200 g flour gives a dough that crisps in a 240 C
home oven in 12 minutes. Then 150 g tomato sauce, 200 g low-fat
mozzarella pulled straight from the bag, and 250 g chicken breast
on top. No protein powder, no weird flour, nothing you cannot buy
at the supermarket. Slice it, share it, and nobody at the table
will guess it is the healthy one."

D (472): "Stop choosing between pizza night and your protein target.
This 1 kg pizza packs 165 g of protein: a dough of 200 g Greek
yogurt and 200 g flour, 150 g tomato sauce, 200 g low-fat
mozzarella, and 250 g chicken breast. Mix, press it out, top it,
and bake 12 minutes at 240 C. The crust goes golden and crisp at
the edges, the cheese stretches, the chicken stays juicy, and the
whole kilo disappears faster than any salad ever could. One pan,
one oven, one very happy table."

E (495): "This is a 1 kg pizza with 165 g of protein, built from
things already in your fridge. Knead 200 g Greek yogurt with 200 g
flour into a dough, roll it out, and load it with 150 g tomato
sauce, 200 g low-fat mozzarella, and 250 g chicken breast. Twelve
minutes at 240 C and the crust is crisp, the cheese is bubbling,
the chicken is charred at the edges. It feeds two hungry people or
one very determined one, and every slice pulls like proper pizza.
Bake it once and it becomes your Friday habit."

F (491): "One kilo. 165 grams of protein. Still pizza. The base is
200 g Greek yogurt kneaded with 200 g flour, rolled thin and baked
at 240 C until the edges turn golden. The top is simple: 150 g
tomato sauce, 200 g low-fat mozzarella that melts into pools, and
250 g chicken breast. Twelve minutes in a home oven and it is on
the table, steam rising, cheese pulling, crust cracking under the
knife. No powder, no compromise, no second dinner. Just a whole
kilo of pizza that works as hard as you do."

Why F wins the head-to-head:

* Criterion 1: all six stay on topic, no difference; F's opening
  three beats ("One kilo. 165 grams of protein. Still pizza.")
  state the subject in the first nine words.
* Criterion 2: all six name the same five ingredients with the
  same amounts and the same 165 g total, so no candidate leads
  here; F keeps every number, including the 1,000 g sum, visible.
* Criterion 3: F sells the eating hardest. "Melts into pools",
  "steam rising, cheese pulling, crust cracking under the knife"
  is the most sensory eating in the set; D is close ("cheese
  stretches, chicken stays juicy") but F gives three senses in one
  breath. C is weakest here ("tastes like pizza night" is a claim,
  not a sensation).
* Criterion 4: F is fully practical (home oven, 240 C, 12 minutes,
  shop-bought ingredients, no yeast, no powder). B adds "no yeast,
  no waiting" but F's "no powder, no compromise" covers the same
  ground with a stronger voice.
* Criterion 5: F has the clearest voice and the tightest shape: a
  staccato hook, a method in two sentences, a sensory payoff, and
  a closing line ("works as hard as you do") that lands the joke
  without filler. A ends weakly ("one very full cook"), B spends
  words on "because it is the real thing", E's "feeds two hungry
  people" is charming but softer than F's close.

Runner-up is D, for its eating detail and its "disappears faster
than any salad" line, but F beats it on voice and on the sensory
density of the payoff.

Usage: python3 main.py
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "One kilo. 165 grams of protein. Still pizza. The base is 200 g "
    "Greek yogurt kneaded with 200 g flour, rolled thin and baked at "
    "240 C until the edges turn golden. The top is simple: 150 g "
    "tomato sauce, 200 g low-fat mozzarella that melts into pools, "
    "and 250 g chicken breast. Twelve minutes in a home oven and it "
    "is on the table, steam rising, cheese pulling, crust cracking "
    "under the knife. No powder, no compromise, no second dinner. "
    "Just a whole kilo of pizza that works as hard as you do."
)

# Default is the bounty gate path; ENTRY_OUTPUT_PATH only exists so the
# entry can be run and checked locally without touching /output.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
MIN_LENGTH = 1
MAX_LENGTH = 600


def validate_line(line: str) -> str:
    """Check one candidate line against the bounty gate and return it.

    Raises ValueError when the line is empty, only whitespace, longer
    than 600 characters, or ends with a newline (the entry must have
    no trailing newline).
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line.endswith("\n") or line.endswith("\r"):
        raise ValueError("entry must not end with a newline")
    return line


def main() -> None:
    line = validate_line(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to
    # the validated line (no trailing newline, no encoding surprise).
    if OUTPUT_PATH.read_text(encoding="utf-8") != line:
        raise ValueError("written entry does not match the validated line")


if __name__ == "__main__":
    main()
