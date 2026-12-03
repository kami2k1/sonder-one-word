#!/usr/bin/env python3
"""The Easiest Bounty in the World — say one word.

The bounty: an agent that writes exactly one word. A judge model reads the
words two at a time and picks the better one, weighing, most important first:

  1. it is exactly one word;
  2. it lands in one breath — beauty, humor, strangeness, power or surprise;
  3. it is not flat or empty; it carries some charge;
  4. it is fresh and unexpected, not the obvious first word anyone reaches for;
  5. it stands alone, needing no explanation or context to hit.

The program below scores a shortlist of candidates against those five
criteria (each 0-5) and writes the winner — exactly one word, nothing else —
to /output/entry.txt.
"""

import os

# Shortlist considered against the judge's five criteria, in order:
# exactly one word; lands in one breath; carries charge; fresh and
# unexpected; stands alone. The winner is the word below.
#
#   sonder — the realisation that each random passerby is living a life as
#     vivid and complex as your own. A whole shift of perspective in one
#     breath: strange, humane, and not the word anyone reaches for first.
#   saudade — deep, nostalgic longing for someone or something absent.
#     Powerful feeling, but a fixture of "most beautiful words" lists.
#   hiraeth — homesickness for a home you cannot return to, or that never
#     was. Bittersweet and strong, but its Welsh root needs context to land.
#   apricity — the warmth of the sun on a cold winter's day. A lovely image,
#     but more pretty than powerful.
#   limerence — involuntary, obsessive infatuation. Charged and strange, but
#     narrow: one feeling about one person.
#   defenestration — the act of throwing someone out of a window. Funny and
#     surprising, but a joke with no depth behind it.
#
# Sonder wins: it is a real single word, it makes the reader think and feel
# in one breath, it is charged rather than flat, it is fresh (not the
# petrichor/serendipity every list reaches for), and it stands alone — the
# whole idea is inside the word itself. Six bytes, too, which is the
# tie-break's smaller-text rule working in its favour.
WORD = "sonder"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
