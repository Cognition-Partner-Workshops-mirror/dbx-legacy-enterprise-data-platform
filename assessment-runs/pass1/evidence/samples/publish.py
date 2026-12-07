"""Publish aggregate-only sample execution evidence and inventory results."""
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

root = Path(__file__).resolve().parents[2]
logs = Path(sys.argv[1])
samples = root / "evidence/samples"
run_at = "2026-12-07T04:54:59Z"
source = {k:[tuple(map(int,line.split(","))) for line in (logs/f"sample-{k}-source.log").read_text().splitlines()
             if re.fullmatch(r"\d+(,\d+)+",line)] for k in ("01-02","03","04")}
assert source["01-02"] == [(1,1,1),(1,1,1)]
dbx = json.loads((logs/"samples-dbx.json").read_text())
expected = [(2,1,2),(2,1,Decimal("13.25"),Decimal("10.250")),*source["03"],*source["04"]]
assert len(dbx) == len(expected) == 4
for found,want in zip(dbx,expected):
    assert found["state"] == "SUCCEEDED" and found.get("error") is None
    assert [tuple(map(Decimal,row)) for row in found["rows"]] == [want]

spec_path = root/"inventory/verification-spec.json"
spec = json.loads(spec_path.read_text())
spec["generated_at"]=run_at
assert len(spec["specs"]) == 4
summaries = [
    ("Sales.Orders", "01-02", "Source window, unique/non-null OrderID; target synthetic boundary and BOOLEAN checks met expected aggregates (2, 1, 2).",
     "No certified no-log transport; target fixture was not the actual source snapshot. No table/schema comparator, keyed hash diff or full parity."),
    ("Fact.Sale", "01-02", "Source window and composite key guards passed; target synthetic delivery null and exact-decimal checks met expected aggregates (2, 1, 13.25, 10.250).",
     "No certified no-log transport or shared source snapshot. No table/schema comparator, keyed hash diff or full parity."),
    ("Integration.GetCustomerUpdates", "03", "Synthetic aggregate parity: source and target (3, 1, 1, 2) for retained changes, optional group, temporal boundary and tied changes.",
     "Only fixture slice; no real customer records or source procedure execution. Current/archive union, category propagation and next-valid-to behavior are unverified."),
    ("Integration.usp_LoadFactStockHolding", "04", "Synthetic aggregate parity: source and target (3, 21, 1, 1) for staged rows, total quantity, unknown item and unknown site.",
     "Only fixture projection; no persisted transaction, partition fallback, rollback, repeat-run, procedure invocation or full parity."),
]
for i,row in enumerate(spec["specs"],1):
    row["result"]=dict(status="not_run",run_at=run_at,details_ref=f"evidence/samples/results.md#wp-{i:03}")
spec_path.write_text(json.dumps(spec,indent=2)+"\n")
body=[
    "# E1 sample execution — aggregate-only evidence", "",
    "Run e1-wwi-pass1; approved plan 66318ec915930d783e763eb8e517a9857958b1e5.",
    "Execution host: 2026-12-07 04:54:42Z–04:54:59Z. Per-query target latency below; no phase-specific ACU meter. "
    "The approved operator used the already approved DEFAULT profile and explicit serverless warehouse. Work was limited to an aggregate source bound/key preflight and four CTE-based target smoke/fixture checks. No SQL Server or Databricks persisted changes.",
    "",
    "Owner-approved devin_dev.e1_wwi_pass1_s01 through s04 were not created. No data copy or retry with live row values; "
    "the tooling did not establish that an in-memory transport would keep SQL bound parameter values out of all service logs. "
    "The 24-hour TTL and cleanup by Mason's delegate therefore never triggered. Neither reusable data, raw rows, query IDs nor personal data are included here.",
    "",
    "Initial attempt: multi-file Databricks CLI required explicit --output json; SQL Server required return to the original DB before REVERT after the DW check. "
    "The corrected invocations executed all checks. The source harness used the bootstrap custodian to enter the existing read-only login context; no role or grant changes.",
]
for i,(item,db) in enumerate(zip(summaries,dbx),1):
    name,source_id,check,limit=item
    body += ["",f"## WP-{i:03}","",f"{name} — **full parity: not_run**. {check}",
             f"SQL: [{source_id}-source]({source_id}-source.sql) and [{i:02}-target]({i:02}-target.sql); target state {db['state']}, elapsed {db['elapsed_ms']} ms.",
             limit]
body += ["","No approved observed top query templates were available. Synthetic fixture successes do not calibrate full conversion or verification ACU. "
              "All four end-to-end samples are not_run; do not extrapolate these component checks."]
(samples/"results.md").write_text("\n".join(body)+"\n")
print("Sample evidence: 2 bounded source key guards; 4 successful Databricks SQL checks; 2 matching cross-engine synthetic aggregate slices; 0 full parity passes.")
