# Synthetic sample execution history

All runs used query-local fixture inputs; no persistent target object was created.

| UTC (2026-12-07) | Round | Evidence |
| --- | --- | --- |
| 05:37:56–05:38:03 | Original schema, keys and hashes | Operator output: 4 passes. Auditor independently saw 4 DESCRIBE and 4 SELECT statements, all SUCCEEDED. Individual IDs from this round were not retained in the assessment. |
| 05:39:13–05:39:16 | Added ordered aggregates | Intermediate pipe delimiter collided with sqlcmd output framing. Operator results: S-01 fail on aggregate parsing; S-02–S-04 metrics could not be read. The auditor found all 8 Databricks statements succeeded; Databricks execution success is not parity. IDs were not retained. |
| 05:39:28–05:39:30 | Delimiter corrected | 4 passes under old checks, including rounded S-04. See the [immutable candidate receipt and statement IDs](https://github.com/Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform/blob/9a5d5ae656a5903d9257ebf1b1868d3f15c2edb5/assessment-runs/pass2/reports/sample-evidence.json). |
| 05:56:08 | Same VALUES input against deployed S-01 | Local staging reader returned SQL Server error 229; no escalation or retry with a privileged identity. S-04 reader SELECT permission probe returned 1, but the deployed view is not parameterized and reads its fixed backing relations. No substitute fixture rows were inserted. |
| 05:56:15–05:56:22 | S-04 exact six-decimal AVG | Both engines ran; schema/key/count checks agreed. Rolling AVG aggregate and keyed hashes differ; SQL Server and Spark treat the final decimal digit differently on this slice. No tolerance was used and the sample is a fail. See [current receipt](sample-evidence.json). |

The original three rounds' independent statement counts and timing are in [F-08 and the audit's check table](audit-findings.md). S-01–S-03 retain their original successful attempt receipts; S-04 retains the later precision-sensitive result. The three passes compare two inline implementations, not the deployed legacy objects. This is not real-data parity.
