"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon, as if the
reviewer had just eaten there, to /output/entry.txt.

Python 3.13, standard library only. No network, no randomness:
the output is byte-identical on every run.
"""

import os

SENTENCE = (
    "Three stars: the Moon's risotto crunches like gravel, the waiter "
    "floats in a spacesuit, and the wine is freeze-dried \u2014 but Earth "
    "hangs over my table like a blue dessert, and the view is almost "
    "worth the $400 they charge for air."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
