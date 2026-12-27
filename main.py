import os

# Revised: sugar for golden browning, and the egg split so the whipped
# white folded in last lifts the stack tall without toughening it.
LINE = (
    "Mix 1 cup flour, 2 tsp baking powder, \u00bc tsp soda, 1 tbsp sugar, "
    "pinch salt into \u00be cup buttermilk, 1 yolk; fold in whipped white, "
    "rest 10 min, fry in butter, medium-hot, till bubbles pop, flip once."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
