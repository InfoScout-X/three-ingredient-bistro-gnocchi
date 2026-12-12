"""The 3-Ingredient Home Recipe That Tastes Expensive.

One line, at most 160 characters, naming exactly three ingredients
(gnocchi, butter, parmesan) and the trick that makes them taste like
fine dining: brown the butter, then leave the pan alone so the
gnocchi crisp instead of steaming.
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
Revised: kept the price contrast, cut every word that was not flavour.
"""

import os

TEXT = "Fry gnocchi in butter you let go amber and nutty, don't stir for 2 minutes, then grate parmesan over the crisp, chewy pillows: $4 pantry, $28 bistro plate."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
