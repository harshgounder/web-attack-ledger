# web-attack-ledger

Memory layer: what worked, what failed, what false-positived, and why.

Every driver run appends here. Every lab appends here. The atlas reads from
here. Static docs rot; this file is the running memory of the system.

## Schema (append-only JSONL, one record per event)

{
  "ts":            ISO timestamp,
  "kind":          finding | failure | oracle_fp | oracle_fn | mutation_discovered | scope_note,
  "engagement":    engagement name,
  "pattern":       atlas pattern id or "unmapped",
  "atom":          A01..A16,
  "claim":         one falsifiable sentence,
  "evidence":      path(s) on disk,
  "oracle":        which oracle fired or failed,
  "control":       negative control result,
  "verdict":       SOUND | OVERSTATED | REFUTED,
  "lesson":        one sentence a future run should read first
}

## Queries (scripts/query.py)

  --kind failure          everything that failed and why
  --atom A04              all state-confusion history
  --pattern W02-*         one wave's track record
  --lesson                just the lessons, newest first (the good stuff)
