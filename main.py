"""Write the one-line ramen recipe entry to entry.txt."""

import os

ENTRY = (
    "Simmer 500ml chicken stock, ginger, kombu 10 min, whisk in tare of "
    "2 tbsp miso, 1 tbsp soy, sesame oil, cook ramen 2 min, top jammy egg, "
    "scallions, nori, swirl mayo-whisked yolk for tonkotsu silk."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
