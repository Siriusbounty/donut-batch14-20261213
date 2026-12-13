import os

TEXT = """Gula Melaka Coconut Donuts (makes 12)
Dough: 350g bread flour, 45g sugar, 7g instant yeast, 5g fine salt, 1 egg (50g), 160ml warm milk (38C), 40g soft butter, 1 tsp vanilla.
Glaze: 120g gula melaka (palm sugar), 60ml coconut milk, 15g butter, pinch salt; 50g desiccated coconut, toasted dry 3 min.
1. Whisk flour, sugar, yeast, salt. Add egg, milk, vanilla; knead 5 min. Add butter; knead 6-8 min until smooth, elastic, slightly tacky. Cover; proof 60 min at 26-28C until doubled.
2. Roll 1.2cm thick on floured surface. Cut 7cm rings, 2.5cm holes. Rest on floured parchment, covered, 30-40 min until puffy; a fingertip dent springs back slowly.
3. Heat 5cm neutral oil to 175C. Fry 3-4 at a time, 60-75 sec/side, deep golden. Drain on rack 2 min. Hold oil 170-175C: hotter burns, cooler greases.
4. Simmer glaze 2-3 min, whisking, until glossy, coating a spoon. Dip warm tops, drip off excess, sprinkle coconut. Rest 5 min; eat same day: pillowy, caramel-coconut chew.
"""

assert 1 <= len(TEXT) <= 1000, len(TEXT)

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)

if __name__ == "__main__":
    main()
