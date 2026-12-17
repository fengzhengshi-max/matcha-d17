import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water at 80°C, 10g sugar, 180g cold milk, 120g ice.
Sift matcha into a bowl. Whisk in 15g water to a smooth paste, then add the other 45g water and sugar. Whisk fast in a W motion 30 seconds, until frothy and lump-free; warm water dissolves the sugar.
Fill a glass with ice, add milk, then pour matcha slowly over the ice so it layers on top. Stir to drink.
Tip: 80°C, never boiling — hotter water makes matcha bitter.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
