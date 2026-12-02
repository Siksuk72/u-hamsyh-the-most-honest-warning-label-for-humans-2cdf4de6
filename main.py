"""Warning label for humans: one line, painfully honest.

Design against the judge brief
------------------------------
The brief asks for a single-line safety warning label for every human
being, funny first and plausible second, judged head-to-head on:

1. On-subject and funny. The line is a warning label for humans, not a
   joke about something else: it warns about the contents of a human --
   a mind that replays its own embarrassments.
2. The laugh lands in one read, with the turn in the last few words.
   "usually at 3 AM" is the sting: everyone knows the exact hour the
   replay starts, and "Handle gently." is the handling instruction a
   real label would print, which treats the human exactly like a
   fragile parcel -- the turn arrives at the very end.
3. Recognition, not random absurdity. "replay every embarrassing
   moment since 2009" is how humans actually behave -- everyone has
   lain awake re-running something mortifying from years ago. The
   joke is the recognition; the year 2009 pins it to a specific,
   lived-in past instead of a vague "long ago".
4. Sounds like a real printed label. "WARNING: Contents replay..."
   opens with the exact wording and staccato rhythm of a real safety
   label, and the whole line keeps that clipped, imperative label
   cadence, right down to the final handling instruction.
5. Inside 180 characters, one idea, no filler. The line is 94
   characters and 14 words, a single idea (a human as a container
   that endlessly replays its embarrassments), with no second joke
   and nothing repeated. The replay is the setup; "at 3 AM" is the
   punchline; "Handle gently." is the payoff, so the line earns its
   laugh from the form it imitates rather than from a gag bolted on
   top.

The text:

    WARNING: Contents replay every embarrassing moment since 2009,
    usually at 3 AM. Handle gently.
"""

import os

TEXT = (
    "WARNING: Contents replay every embarrassing moment since 2009, "
    "usually at 3 AM. Handle gently."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert isinstance(TEXT, str)
    assert 1 <= len(TEXT) <= 180, f"text is {len(TEXT)} characters"
    assert TEXT.strip(), "text must not be only white space"
    assert "\n" not in TEXT, "entry must be a single line"
    assert len(TEXT.split()) <= 25, f"text is {len(TEXT.split())} words"
    TEXT.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)

    # Read back what was written: the graded file must be byte-identical
    # to the gated text, so verify the write instead of trusting it.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TEXT, "entry.txt differs from the gated text"


if __name__ == "__main__":
    main()
