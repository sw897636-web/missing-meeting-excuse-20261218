"""Write the meeting excuse entry line for the make.fun bounty."""

import os
from pathlib import Path

LINE = 'Sorry, the invite said "FYI," so I assumed my presence was informational too.'

assert 1 <= len(LINE) <= 150, "entry must fit the 150 character gate"
assert len(LINE.split()) <= 20, "entry must stay within twenty words"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
