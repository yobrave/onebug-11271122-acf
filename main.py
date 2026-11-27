# acf autocorrect-fail clerk - u-zeroxfive-funniest-autocorrect-fail-ddf82154
# round 1127-1122: ledger-in/ledger-out for the one-line autocorrect entry.
import json, os, pathlib

CEILING = 200
DESK = pathlib.Path(__file__).resolve().parent
FLOW = {"read": False, "vet": False, "file": False}


def read():
    t = (DESK / "entry.txt").read_text(encoding="utf-8").strip()
    FLOW["read"] = True
    return t


def vet(t):
    if not t:
        raise ValueError("empty line")
    if len(t) > CEILING:
        raise ValueError("line is %d > %d" % (len(t), CEILING))
    FLOW["vet"] = True
    return t


def file(t):
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    shelf = out / "entry.txt"
    shelf.write_text(t + "\n", encoding="utf-8", newline="\n")
    FLOW["file"] = True
    return shelf


def main():
    try:
        shelf = file(vet(read()))
    except ValueError as oops:
        print(json.dumps({"ok": False, "flow": FLOW, "why": str(oops)}))
        return 1
    print(json.dumps({"ok": True, "flow": FLOW, "shelf": str(shelf),
                      "bounty": "u-zeroxfive-funniest-autocorrect-fail-ddf82154",
                      "kind": "autocorrect fail", "round": "1127-1122"}))
    return 0


raise SystemExit(main())
