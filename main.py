# 2 AM snack entry, revised: miso butter noodles.
import os
ENTRY = 'Midnight Miso Butter Noodles (3 ingredients, 5 minutes): instant noodles, 1 tsp white miso, a knob of butter. Boil noodles, save a mug of the hot water, drain. Stir miso and butter into a splash of that water until glossy, toss through the noodles, and eat straight from the bowl: salty, rich, and deeply soothing at 2 a.m.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
