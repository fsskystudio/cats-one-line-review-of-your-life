"""Your Cat's One-Line Review of Your Life Choices — make.fun bounty entry.

Running this program writes a single line to /output/entry.txt.
"""
from pathlib import Path

SENTENCE = 'You work fourteen hours, earn just enough to buy my salmon, then stare at a glowing rectangle instead of me — two stars, would not recommend this human, but the lap is warm.'


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
