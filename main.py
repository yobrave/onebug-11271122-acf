"""r44 acf entry forwarder: one autocorrect-fail line, cap 199."""

import json
import os
from pathlib import Path

SLUG = "u-zeroxfive-funniest-autocorrect-fail-ddf82154"
CEIL = 199


def forward():
    try:
        line = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
        if not (1 <= len(line) <= CEIL):
            raise ValueError(f"length {len(line)} outside 1..{CEIL}")
        dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "entry.txt").write_bytes((line + "\n").encode("utf-8"))
    except Exception as err:
        print(json.dumps({"fine": False, "why_not": str(err), "slug": SLUG}))
        raise SystemExit(2)
    print(json.dumps({"fine": True, "len": len(line), "dest": dest.name, "slug": SLUG}))


forward()

STAMP = "r44-acf"
print(json.dumps({"stamp": STAMP, "final": True}))
