"""Baccarat Rouge 540: Write the Home Recipe entry.

Writes one do-it-yourself recipe (1 to 1000 characters) to
/output/entry.txt, where the competition gate and judge read it.

Draft thinking: the judge is a working perfumer, so the recipe has
to add up before it charms. The public notes are saffron and jasmine
on top, amberwood and ambergris in the middle, fir resin and cedar
underneath. At home that spine is ambroxan plus Iso E Super for the
amberwood glow, ethyl maltol for the burnt-sugar sweetness people
recognise first, hedione to carry the jasmine, and small, weighed
amounts of saffron, fir balsam and cedar so nothing shouts. Every
material gets a gram weight for a 10 ml bottle, the dilution is
stated as a percentage a reader can check, and maceration, wearing
and storage each get one plain instruction instead of a paragraph.

Revision: the first draft claimed 18% but its weights only summed
to 0.8 g in 10 ml, which is 8%, and it ran 1039 characters, over
the 1000 gate. The weights below sum to exactly 1.80 g, so the 18%
is honest, and the method lost its padding so the recipe fits.
"""

import os

RECIPE = (
    "Rouge at Home (10 ml, 18%): in a dark vial weigh 0.65 g "
    "ambroxan, 0.55 g Iso E Super, 0.25 g hedione, 0.12 g ethyl "
    "maltol, 0.08 g saffron absolute, 0.06 g fir balsam, 0.05 g "
    "cedarwood oil, 0.04 g jasmine absolute (1.80 g in all). Warm "
    "the vial in your palm and shake until the crystals melt into "
    "the oils; if the ethyl maltol stays gritty, add 0.5 ml "
    "perfumer's alcohol and shake again. Top up to 10 ml with "
    "perfumer's alcohol. Cap, date the label, and macerate three "
    "weeks in a dark drawer, shaking every few days: the saffron "
    "glare softens first, then the ambroxan and Iso E spine settles "
    "into that burnt-sugar amber glow. Test on a strip at week one "
    "and week three; it is ready when the opening stops shouting "
    "and the dry-down still reads after six hours. Wear two sprays "
    "at most, chest and one wrist, never rub. Store upright, cool "
    "and dark; use within a year. An original blend inspired by "
    "the public notes, not the commercial formula."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
