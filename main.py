# 2 AM snack entry: miso butter noodles, three ingredients.
from pathlib import Path

line = "Midnight Miso Butter Noodles (3 ingredients, 5 minutes): instant noodles, 1 tsp white miso, a knob of butter. Boil noodles, save a mug of the hot water, drain. Stir miso and butter into a splash of that water until glossy, toss through the noodles, and eat straight from the bowl: salty, rich, and deeply soothing at 2 a.m."
target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n", encoding="utf-8")
