# Edge register
Purpose: retain unresolved dependency updates and their evidence. Owner: assessment operator. Updates: append UTC, edge/reference ID, status, inputs, evidence and resolution owner.

No lineage extraction before Gate 1.

- 2026-12-07T05:23:20Z: [First-pass unresolved register](../exports/source/unresolved.jsonl) records each unresolved target or partial SQL region with owner, attempted pinned-ID resolution and [source-span evidence](../exports/source/lineage-evidence.jsonl). Carry those rows forward rather than resolving by name guess. No column lineage asserted.

- 2026-12-07 — Post-pack: added one DBA-declared Agent schedule relationship, one containment edge, and one explicit unresolved dependency because the DBA recipe withheld command text. Added verified sequence/history dependencies from the pinned People definition and removed two false calls to AS identified in the priority review; distinct parser gaps remain. See [priority lineage review](../reports/priority-lineage-review.md) and Q-008.
