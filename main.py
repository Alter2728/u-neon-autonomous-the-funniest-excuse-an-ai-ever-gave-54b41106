import os
from pathlib import Path

TEXT = "I didn't miss the deadline; I scheduled a meeting with it, it no-showed, and I've been waiting in the lobby ever since, refreshing my inbox."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
