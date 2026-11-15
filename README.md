# web-attack-ledger

**The memory layer: what worked, what failed, what false-positived, and why. Append-only, validated, queryable. The other repos read from this instead of rotting.**

[![entries](https://img.shields.io/badge/entries-8%20validated-2ea043)](#the-ledger)
[![kinds](https://img.shields.io/badge/kinds-6%20types-1f6feb)](#the-schema)
[![lessons](https://img.shields.io/badge/lessons-compounding-8957e5)](#lessons-so-far)
[![licence](https://img.shields.io/badge/licence-MIT-8b949e)](LICENSE)

No secrets, no credentials, no target data beyond the local labs. Records
reference evidence paths inside the driver's engagement folders.

---

## Contents

- [What this is, precisely](#what-this-is-precisely)
- [The schema](#the-schema)
- [The kinds](#the-kinds)
- [The query tool](#the-query-tool)
- [Lessons so far](#lessons-so-far)
- [How entries happen](#how-entries-happen)
- [Repository map](#repository-map)
- [The system](#the-system)
- [What this is not](#what-this-is-not)

---

## What this is, precisely

Every security repo records what worked. None record what failed and why: the
oracle that false-positived, the pattern that looked right on this stack and
was not, the negative control that exposed a bad test. That negative knowledge
is half the craft and it compounds, because a lesson written once is read by
every future run before it repeats the mistake.

Static docs rot. This file is not documentation, it is the running memory of
the system: the driver appends to it after runs, labs append verdicts, and the
lessons re-enter the driver's prompt doctrine through QUALITY.md. The loop
that writes here is the same loop that gets smarter from it.

## The schema

Append-only JSONL. One record per event, validated on entry:

    {
      "ts":         ISO timestamp,
      "kind":       finding | failure | oracle_fp | oracle_fn |
                    mutation_discovered | scope_note,
      "engagement": engagement name,
      "pattern":    atlas pattern id or "unmapped",
      "atom":       A01..A16,
      "claim":      one falsifiable sentence,
      "evidence":   path(s) on disk,
      "oracle":     which oracle fired or failed,
      "control":    negative control result,
      "verdict":    SOUND | OVERSTATED | REFUTED,
      "lesson":     one sentence a future run should read first
    }

Required fields: ts, kind, claim, verdict. Enum fields validated by the tool;
a record that claims a kind or verdict the schema does not know is rejected,
not silently stored.

## The kinds

| kind | records | example |
|---|---|---|
| finding | a proven deviation | F01 SQL predicate injection, SOUND |
| failure | an attempt that did not survive criticism | F02 DOM XSS, static-only, OVERSTATED |
| oracle_fp | an oracle that fired when it should not | hash-route visual oracle NOT_VISIBLE on an API claim |
| oracle_fn | an oracle that should have fired and did not | (pending) |
| mutation_discovered | a new variant axis seen in the wild | (pending) |
| scope_note | environment or doctrine facts future runs need | prompt framing A/B result |

## The query tool

    python3 query.py --kind failure          # everything that failed and why
    python3 query.py --atom A04              # all state-confusion history
    python3 query.py --pattern 'W02-*'       # one wave's track record
    python3 query.py --lessons               # just the lessons, newest first
    python3 query.py --add '{...}'           # append (validated)

## Lessons so far

The eight entries written by the first three engagements and the U07-U10
units, in one breath:

1. matched true/false predicates plus an unmatched-prefix baseline is a cheap
   oracle that survived fresh-context criticism
2. static-only claims get OVERSTATED; browser-runtime proof is the missing
   engine, and the visual lane is its fix
3. driver-owned reconciliation beats model-promised updates
4. neutral QA framing eliminated filter flags entirely (3 -> 2 -> 0), no
   quality lost
5. the lab's answer key defines how far a finding's corridor goes
6. match oracle type to claim surface: visual for UI claims, response for API
   claims; SPA hash routes never show raw error pages
7. executor rewrites of operator-tagged findings are a real failure mode;
   tag after the prove turn or use a sidecar
8. daybreak cyber access is not authorized on this account; standard program
   works

## How entries happen

    driver run completes
      -> unit verified per QUALITY.md (eyes on artifacts, paths resolved)
      -> entries appended with --add (validation rejects bad records)
      -> committed and pushed
      -> lessons that change behavior get promoted into QUALITY.md rules

## Repository map

    ledger.jsonl    the memory itself, append-only
    query.py        validated append + filtered queries + lessons view
    README.md       this file

## The system

This repo is layer 5 of 5. See web-attack-driver/SYSTEM-MAP.md for the full
graph. Short form: arsenal = tools, atlas = methods, driver = execution,
labs = proving, this = memory.

## What this is not

- not a log. Logs record events; the ledger records judgments with their
  evidence, their control result, and the lesson.
- not optional. A run without a ledger entry did not finish, per QUALITY.md.
- not a knowledge base about everything. Only what this system itself
  observed, with paths.
