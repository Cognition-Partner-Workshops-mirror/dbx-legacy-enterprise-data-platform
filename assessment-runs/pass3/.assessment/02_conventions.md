# 02 Conventions

- **Purpose**: File layout, ledger paths, encoding, citation format, artifact naming, and sort order for run `e1-wwi-pass3`.
- **Owner**: Assessment orchestrator (`e1-wwi-pass3`).
- **Update format**: Append-only when conventions are added or refined.

## Assessment Root and File Layout

All assessment outputs live strictly under `assessment-runs/pass3/` on branch `run/e1-wwi-pass3`:

- `.assessment/00_context.md` — scope, contacts, revisions, budget
- `.assessment/01_target_profile.md` — Databricks target conventions & proposals
- `.assessment/02_conventions.md` — this file
- `.assessment/03_glossary.md` — domain terms and canonical system IDs
- `.assessment/04_edge_register.md` — append-only edge / dependency findings register
- `.assessment/05_progress.md` — append-only phase & unit progress ledger (UTC timestamps, ACU tracking)
- `.assessment/06_decisions.md` — append-only decisions log
- `.assessment/07_runbook.md` — append-only log of commands actually executed (never planned commands, never secrets)
- `estate.yaml` — intake agreement
- `inventory/` — the seven published JSON documents (`assets.json`, `lineage.json`, `orchestration-map.json`, `target-map.json`, `work-packages.json`, `verification-spec.json`, `open-questions.json`)
- `inventory/_state/run.json` and `inventory/_state/units/*.json` — resume state (ignored by validator)
- `inventory/_staging/` — intermediate/staging artifacts and safe copies (ignored by validator)
- `exports/` — sanitized metadata exports from live non-prod SQL Server and static source manifests
- `prod-pack/` — DBA-run production pack scripts (`scripts/`) and received outputs (`received/`)
- `reports/` — human-readable gate worksheets, checkpoint summaries, final readout, and independent audit report

## Encoding, Timestamps, Citations, and Sort Order

- **Encoding**: UTF-8 without BOM, LF line endings.
- **Timestamps**: UTC ISO-8601 ending in `Z` (`YYYY-MM-DDTHH:MM:SSZ`).
- **JSON Envelope**: `schema_version: "0.1"`, `run_id: "e1-wwi-pass3"`, `generated_at: "<UTC ISO-8601 Z>"`, `generator: "estate-assess@0.3.0"`.
- **Evidence Citations**: Relative paths from the assessment root (`assessment-runs/pass3/`). For read-only source files outside `assessment-runs/pass3/`, stage sanitized excerpts/manifests under `exports/` or cite repo-relative paths consistently as required by `validate.py` (to be verified with `validate.py`).
- **Sort Order**: Deterministic ascending lexicographical sort by `asset_id`, `edge_id`, `package_id`, `question_id`, `sample_id`.
- **Null/Unknown Semantics**: Keep `unknown` distinct from empty (`[]`), `false`, and `0`.
- **Secrets**: Never write credentials or passwords into any file. Use placeholders (e.g., `$E1_READER_PASSWORD`) in runbooks.
