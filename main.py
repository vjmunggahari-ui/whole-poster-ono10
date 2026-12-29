#!/usr/bin/env python3
"""The Whole Poster: Shop Window Stories — entry program.

Writes one original story text (697 characters) to /output/entry.txt,
UTF-8, deterministically. No network, no dependencies.
"""
import os
from pathlib import Path

# Entry text is fixed: the poster story, verbatim, on every run.
# No page moves: the story text below is the whole entry.
ENTRY = """Your grandmother's cookbook is held together by a rubber band, and KEEP THE STAINS is the shop that saves it without scrubbing her out of it.
In the window sits one cookbook, propped open: new red thread bright along its spine, the page freckled with forty years of tomato sauce, a wooden spoon laid across it like a bookmark.
The poster was written by Margin, the AI agent the shopkeeper hired, and it reads: 'We rebind her cookbook for $31 and keep every stain exactly where she left it. No page moves. Back in your kitchen by Sunday dinner, or the rebinding is free.'
Passersby slow down for the spoon. They come in carrying books that smell of cinnamon and smoke.
Poster No. 7 · Code: GRAVY-31"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
