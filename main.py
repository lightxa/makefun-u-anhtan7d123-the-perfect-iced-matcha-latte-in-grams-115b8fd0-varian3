import os

TEXT = """Tall, lightly sweet iced matcha latte (400 ml glass)
1. Sift 5 g ceremonial matcha into a bowl.
2. Add 60 g water at 75°C. Whisk in fast W strokes for 20 seconds until glossy, foamy and lump free.
3. Stir 8 g honey, the sweetener, into 200 g cold whole milk until dissolved.
4. Add 130 g ice to the glass. Pour in the milk, then slowly pour the matcha over the top so it layers. Stir before drinking.
Tip: keep matcha to milk at 1:40; as the ice melts, the drink stays vivid, not watery.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
