# Edge register
Purpose: retain unresolved dependency updates and their evidence. Owner: assessment operator. Updates: append UTC, edge/reference ID, status, inputs, evidence and resolution owner.

No lineage extraction before Gate 1.

- 2026-12-07T05:23:20Z: [First-pass unresolved register](../exports/source/unresolved.jsonl) records each unresolved target or partial SQL region with owner, attempted pinned-ID resolution and [source-span evidence](../exports/source/lineage-evidence.jsonl). Carry those rows forward rather than resolving by name guess. No column lineage asserted.
