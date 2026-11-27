# Wi-Fi word: smallest possible pipeline. Read, gate, drop.

import os
from pathlib import Path

word = (Path(__file__).resolve().parent / "entry.txt").read_text(
    encoding="utf-8"
).strip() or ""

assert word and len(word) <= 20, f"not a one-word answer ({len(word)} chars)"  # gate

slot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
slot.mkdir(parents=True, exist_ok=True)
(slot / "entry.txt").write_text(word, encoding="utf-8")

import json
print(json.dumps({"staged": True, "chars": len(word)}))
