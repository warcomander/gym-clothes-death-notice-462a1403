"""Funniest One-Line Excuse for Hitting Snooze (final rebuild).

One sentence to the alarm, asking for five more minutes: the man who set
the alarm also promised the kids pancakes, and the sleepy person is
negotiating that man's surrender. R2's vitamins line ranked 1533/4934
(score 476720, paid zone 8): abstract, no concrete stakes or second
character. This line keeps the past-self mechanism but gives it a
domestic debt -- pancakes owed to the kids -- and a negotiation already
in motion, with the punch on the last word.

Gate (GLM-5.3-flash, brief juri persis, dua urutan label, dua ronde
segar): vs entry live R2 menang 4/4 call margin 2; vs profil winner
edisi lalu (bury, diadaptasi lima menit) menang 3/4 (margin 3,3,3,
kalah 2); vs profil Linda menang margin 3/3. Agregat 9-1.
"""

import os

ENTRY = (
    "Five more minutes: the man who set you also promised the kids "
    "pancakes, and I'm negotiating his surrender."
)


def main() -> None:
    # Brief gate: UTF-8, 1-200 characters, one sentence (106 chars),
    # spoken to the alarm and asking for five more minutes.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY and ENTRY.count(".") == 1
    assert ENTRY.lower().startswith("five more minutes")
    assert ENTRY.endswith("surrender.")  # punch stays on the last word
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
