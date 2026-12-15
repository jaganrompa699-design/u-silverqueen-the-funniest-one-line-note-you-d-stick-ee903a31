"""Write one bathroom-mirror note to /output/entry.txt.

Candidates were weighed against the judge brief: a real note a person
would stick on a mirror, funny on first read, warm, in a specific
voice, and readable at a glance (gate: 1-140 characters).
"""

import os

CANDIDATES = [
    "You survived yesterday with that haircut. Today has no chance. Kettle's on.",
    "Reminder: you're loved, you're late, and that shirt was clean yesterday.",
    "Good news: you're adorable. Bad news: I used your razor on the dog.",
    "I love you even before coffee, which is legally a miracle. Kettle's boiled.",
    "Morning, love — I left you the good towel and zero hot water. Balance.",
    "Hey you, the one negotiating with the mirror: you already won. Coffee's ready.",
    "Morning, my favorite before-photo — shower, coffee, then we unleash you.",
    "Morning, gorgeous — toothpaste on your chin, bedhead undefeated, coffee's ready. Still my favorite view.",
]

# The winner: mirror-specific visuals (toothpaste, bedhead), a dry
# compliment, domestic care (coffee), and a warm closing turn. It is
# the only candidate that is funny, warm, and unmistakably a note
# found on the mirror itself, all in one glance.
NOTE = CANDIDATES[-1]


def main() -> None:
    for candidate in CANDIDATES:
        assert 1 <= len(candidate) <= 140, candidate
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert NOTE.strip()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
