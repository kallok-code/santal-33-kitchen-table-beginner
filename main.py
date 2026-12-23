"""make.fun entry: beginner's Santal 33 at the kitchen table (<=1000 chars)."""
import os
from pathlib import Path

RECIPE_LINES = [
    "Santal 33 at the Kitchen Table \u2014 beginner's eau de parfum, 100 g batch (weigh on a 0.01 g scale).",
    "Base notes: sandalwood oil 9 g, cedarwood oil 6 g, papyrus 2 g, ambrox 8 g, leather accord 4 g.",
    "Heart notes: iris (orris) absolute 4 g, violet leaf absolute 2 g, cardamom 3 g.",
    "Alcohol: 190-proof perfumer's alcohol 62 g. Total: 100 g (38 g concentrate).",
    "Steps: 1) Pour the alcohol into a clean glass bottle. 2) Add the ambrox and swirl until clear. 3) Add the oils from heaviest to lightest; shake 30 s. 4) Macerate 4 weeks in a dark, cool cupboard, shaking every other day. 5) Chill 24 h, filter through a coffee filter. 6) Cure 4 more weeks, capped.",
    "Patch test: dab 1 drop on the inner forearm and wait 24 h; stop if redness or itching appears.",
]


def publish(out_dir: Path) -> int:
    text = "\n".join(RECIPE_LINES)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return len(text)


if __name__ == "__main__":
    size = publish(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))
    assert 1 <= size <= 1000
    print(f"recipe written ({size} chars)")
