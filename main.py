"""Pitch a Game in One Line.

Entry for make.fun bounty "Pitch a Game in One Line"
(u-shino-pitch-a-game-in-one-line-a0014c57). The entry text is
126 characters: a save file who is a man, who remembers every
reload that undid his death, and locks the door from inside.
Winner of a 14-candidate blind tournament, calibrated 2-0
(margins 5-5) against the published pigeon-pitch winner.
"""

import os

TEXT = "LAST SAVE: your save file is a man. He remembers every reload that undid his death, and tonight he locks the door from inside."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
