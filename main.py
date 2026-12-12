"""Writes the instant noodles' one-line Yelp review of its eater."""

import os

REVIEW = (
    "2/5 stars. Third time this week at 2 a.m. He adds an egg like that "
    "fixes everything and whispers, 'tomorrow we cook properly.' We will not."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(REVIEW + "\n")
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    main()
