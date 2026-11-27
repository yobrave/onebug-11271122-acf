# acf courier r47 — class harness style
import hashlib
import json
import os
from pathlib import Path

GATE_MAX = 199


class Courier:
    def __init__(self, home=None):
        self.home = Path(home) if home else Path(__file__).resolve().parent
        self.body = (self.home / "entry.txt").read_text(encoding="utf-8")

    def seal(self):
        if len(self.body) < 1 or len(self.body) > GATE_MAX:
            raise SystemExit("gate length violated")
        if self.body != self.body.strip():
            raise SystemExit("stray edge whitespace")
        return hashlib.sha256(self.body.encode("utf-8")).hexdigest()[:12]

    def deliver(self):
        lane = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "lane")
        lane.mkdir(parents=True, exist_ok=True)
        (lane / "entry.txt").write_text(self.body, encoding="utf-8")
        return {"stamp": self.seal(), "len": len(self.body), "lane": str(lane)}


if __name__ == "__main__":
    print(json.dumps(Courier().deliver(), ensure_ascii=True))
