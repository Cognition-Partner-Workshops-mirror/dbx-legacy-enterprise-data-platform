# Conventions
Purpose: keep workspace names and artifacts reproducible. Owner: assessment operator. Updates: append versioned UTC entries; put decisions in 06_decisions.

- Use UTF-8, ISO-8601 UTC, stable lowercase logical system IDs and paths relative to the run root. Cite revision plus pinned path for source provenance and stage allowed sanitized evidence beneath the assessment root for validator citations.
- Published JSON: `inventory/assets.json`, `lineage.json`, `open-questions.json`, `orchestration-map.json`, `target-map.json`, `verification-spec.json`, `work-packages.json`. Use schema version `0.1`, generator `estate-assess@0.2.0`, run `e1-wwi-pass2`. Use stable ID sort order where order has no semantics. Keep `_state/` for resume and `_staging/` for intermediates.
- Reserve `reports/` for human docs and `exports/` for approved redacted evidence. Never store credentials, raw logs containing credentials, or production row data. Keep unknown, absent, false and zero distinct.
