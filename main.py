# acf autocorrect pipeline r45 — guarded dict style
import hashlib
import json
import os
from pathlib import Path

BODY = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
TARGET = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")


def ship() -> dict:
    TARGET.mkdir(parents=True, exist_ok=True)
    (TARGET / "entry.txt").write_text(BODY, encoding="utf-8")
    return {
        "stamp": hashlib.sha1(BODY.encode("utf-8")).hexdigest()[:10],
        "chars": len(BODY),
        "target": str(TARGET),
    }


if __name__ == "__main__":
    print(json.dumps(ship()))
