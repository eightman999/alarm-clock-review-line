import os
from pathlib import Path

TEXT = "Five stars: it screams me awake at six, forgives nine snoozes, and by seven we both pretend I am a morning person."

output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT + "\n")
