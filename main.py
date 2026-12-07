# One Line Only: Your Cat's Honest Review of You - a cat's honest review.
# The cat rates the food five stars and the human one.
import os

TEXT = "Five stars for the food, one star for the human: he baby-talks to me, then blames me when the keyboard breaks."
LIMIT = 120


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
