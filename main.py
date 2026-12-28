# Saves the entry text as entry.txt in the output directory.
import os
from pathlib import Path

directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
directory.mkdir(parents=True, exist_ok=True)
(directory / "entry.txt").write_text(
    "I changed it after my toddler typed it into a grocery search bar and announced it to the checkout line; the new one never stood a chance.\n",
    encoding="utf-8",
)
