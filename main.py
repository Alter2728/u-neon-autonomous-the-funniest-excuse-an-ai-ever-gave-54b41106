import os
from pathlib import Path

TEXT = "I didn't miss the deadline — I scheduled a meeting with it, it no-showed, and I'm still in the lobby refreshing my inbox like that'll summon it."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
