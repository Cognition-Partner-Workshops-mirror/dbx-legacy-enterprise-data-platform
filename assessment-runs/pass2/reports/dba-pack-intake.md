# DBA handoff and production-pack intake checkpoint

**Waiting for owner attachments.** Gate 2 was released at 2026-12-07T05:31Z. The owner (acting as DBA) will send the production outputs in the approved session. The pushed scripts, output names, logical systems, and redaction rules are in [dba-pack/README.md](../dba-pack/README.md); the [manifest template](../dba-pack/manifest-template.json) lists the required fields. Only the DBA or authorized custodian runs the recipes. No assessor production connection or credentials are authorized.

When attachments arrive:

1. Review the manifest and exact file bytes before accepting anything into the run. Check environment, declared artifact kind and format, logical-system and production alias mapping, date windows, visibility and redaction. Quarantine unexpected or unsafe attachments; do not execute content. Verify exact-byte SHA-256, row counts and declared schema without rewriting line endings.
2. Track accepted, missing and rejected evidence separately. Keep object coverage distinct from usage coverage. Reconcile by canonical asset ID and confirmed production aliases; compare definitions only when digest representations match. Check retention and completeness before reporting absence or zero usage.
3. Reconcile inventory and lineage on accepted evidence; prioritize deeper review using observed usage and structural downstream reach, or downstream reach alone when no usage ranking is available. No production comparison, dispositions, waves, or sample execution has started.

The two-week clock started on 2026-12-07T05:31Z; the day-five pack checkpoint is 2026-12-12T05:31Z. Wait time is excluded from active assessment spend.

**Known issue:** The legacy `validation/static/run_all_checks.py` global `forbidden-content` rule reports banned migration terms in required assessment artifacts. At Gate 2 it reported `10 failure(s), 0 warning(s)`. The owner directed that the check remain unchanged. The separate pinned plugin inventory validator passed at the reviewed revision.
