#!/usr/bin/env python3
"""web-attack-ledger query tool. Append-only JSONL in, filtered views out.

Usage:
  python3 query.py --kind failure
  python3 query.py --atom A04
  python3 query.py --pattern W02-*
  python3 query.py --lessons          # just the lessons, newest first
  python3 query.py --add '{...}'      # append one record (validated)
"""
import json, sys, pathlib, argparse, datetime

LEDGER = pathlib.Path(__file__).resolve().parent / "ledger.jsonl"
REQUIRED = ["ts", "kind", "claim", "verdict"]
KINDS = ["finding", "failure", "oracle_fp", "oracle_fn",
         "mutation_discovered", "scope_note"]
VERDICTS = ["SOUND", "OVERSTATED", "REFUTED"]

def load():
    if not LEDGER.exists():
        return []
    out = []
    for i, line in enumerate(LEDGER.read_text().splitlines()):
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except Exception as e:
            print("WARNING: bad record line", i + 1, e, file=sys.stderr)
    return out

def add(rec):
    for k in REQUIRED:
        if k not in rec:
            sys.exit("missing required field: " + k)
    if rec["kind"] not in KINDS:
        sys.exit("kind must be one of " + str(KINDS))
    if rec["verdict"] not in VERDICTS:
        sys.exit("verdict must be one of " + str(VERDICTS))
    if not rec.get("ts"):
        rec["ts"] = datetime.datetime.now().isoformat(timespec="seconds")
    with LEDGER.open("a") as f:
        f.write(json.dumps(rec, sort_keys=True) + "\n")
    print("appended:", rec["kind"], rec["verdict"], "-", rec["claim"][:60])

def fmt(rec):
    base = "[{ts}] {kind} {verdict} ({atom}) {claim}".format(
        ts=rec.get("ts", "?"), kind=rec.get("kind", "?"),
        verdict=rec.get("verdict", "?"),
        atom=rec.get("atom", "-"), claim=rec.get("claim", ""))
    lines = [base]
    if rec.get("lesson"):
        lines.append("    lesson: " + rec["lesson"])
    if rec.get("evidence"):
        lines.append("    evidence: " + str(rec["evidence"]))
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--kind"); p.add_argument("--atom"); p.add_argument("--pattern")
    p.add_argument("--lessons", action="store_true"); p.add_argument("--add")
    a = p.parse_args()

    if a.add:
        add(json.loads(a.add)); return
    recs = load()
    if a.lessons:
        for r in recs:
            if r.get("lesson"):
                print("- " + r["lesson"], "(" + r.get("kind", "?") + ")")
        return
    if a.kind:  recs = [r for r in recs if r.get("kind") == a.kind]
    if a.atom:  recs = [r for r in recs if r.get("atom") == a.atom]
    if a.pattern: recs = [r for r in recs if fnmatch(r.get("pattern", ""), a.pattern)]
    for r in recs:
        print(fmt(r))
        print()

import fnmatch
main()
