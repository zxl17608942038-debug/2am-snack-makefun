# 2 AM snack entry: three ingredients, one pan.
import os
ENTRY = 'Crispy Chili-Cheese Tortilla (3 ingredients, 4 minutes): 1 flour tortilla, a handful of shredded cheese, 1 tsp chili crisp. Heat a dry pan on medium, lay the tortilla flat, scatter cheese edge to edge, and dot with chili crisp. When the bottom is golden and crisp and the cheese bubbles (about 2 minutes), fold it in half and press 30 seconds per side. Eat standing at the counter: shattering, salty, spicy, and molten — maximum comfort, one pan, zero regrets.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY+"\n")
