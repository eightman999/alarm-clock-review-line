import os
from pathlib import Path

TEXT = "Five stars: it woke me at six, I snoozed it nine times, and by seven we had both agreed to lie about it."

output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT + "\n")
