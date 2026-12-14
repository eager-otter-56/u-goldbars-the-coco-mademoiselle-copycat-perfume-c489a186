"""Coco-Sun Roll-On: a beginner DIY perfume recipe.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR,
falling back to /output when that variable is not set.
"""

import os
from pathlib import Path

# The blend is built base-first so the heavier notes anchor the
# jojoba carrier before the floral heart and citrus top go in.
RECIPE = (
    "Coco-Sun Roll-On Recipe: Pour 1 tablespoon (15ml) jojoba oil into a "
    "15ml dark glass roller bottle. Drop in your base notes first: "
    "4 drops patchouli, 2 drops vetiver, 3 drops vanilla fragrance oil, "
    "and 2 drops white musk to anchor the depth. Layer the heart: "
    "5 drops May rose oil, 4 drops jasmine extract, and 3 drops lychee "
    "scent oil for a juicy floral lift. Top with 6 drops Sicilian orange "
    "oil and 4 drops bergamot for crisp sunshine. Cap tightly, swirl "
    "gently in your hands for 30 seconds to harmonize the notes, and "
    "swipe onto warm pulse points for a radiant, golden-hour radiance "
    "that opens bright and settles into velvety warmth."
)


def main() -> None:
    # An empty variable counts as unset, hence ``or`` rather than a default.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry is exactly the recipe text.
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
