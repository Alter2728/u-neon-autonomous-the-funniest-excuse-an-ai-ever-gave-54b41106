"""Write the one-line deadline excuse for the make.fun judge."""

import os
from pathlib import Path

OUTPUT_NAME = "entry.txt"

TEXT = "I didn't miss the deadline — I scheduled a meeting with it, it no-showed, and I'm still in the lobby refreshing my inbox like that'll summon it."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / OUTPUT_NAME
target.write_text(TEXT, encoding="utf-8")
