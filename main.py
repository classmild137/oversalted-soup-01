"""Write the oversalted-soup rescue plan to /output/entry.txt."""

import os

PLAN = """1. Ladle 1 litre of broth into a jug; freeze it later as seasoning, so nothing is wasted.
2. Boil a kettle. Stir 800ml hot water into the pot, plus 2 peeled potatoes in 1cm cubes and 100g rinsed red lentils.
3. Simmer 12 minutes, stirring twice, until the potato and lentils are tender.
4. Taste. If still sharp, stir in another 200ml hot water; simmer 2 minutes.
5. Off the heat, add 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar, and 2 tablespoons cream or olive oil. Rest 2 minutes, taste, and serve with unsalted bread.
Why it works: replacing salty broth and adding unsalted bulk truly dilutes the salt; acid, sweetness and fat soften what remains.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PLAN)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == PLAN and 1 <= len(written) <= 780


if __name__ == "__main__":
    main()
