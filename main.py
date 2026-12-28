# Falls back to /output when MAKEFUN_OUTPUT_DIR is unset.
import os
from pathlib import Path
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text("I changed it after my toddler typed it into a grocery search bar and announced it to the checkout line; the new one never stood a chance.\n", encoding="utf-8")
