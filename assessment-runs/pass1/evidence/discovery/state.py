import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
path = root / "inventory/_state/run.json"
run = json.loads(path.read_text())
gate1_path = "inventory/_state/units/gate1-attempt-2.json"
gate1 = json.loads((root / gate1_path).read_text())
run["phases"] = run["phases"][:2]

def phase(name, unit, start, end, inputs, outputs, exceptions):
    run["phases"].append(dict(id=name, unit=unit, status="done", started_at=start, ended_at=end,
                              input_refs=inputs, output_refs=outputs, exceptions=exceptions,
                              acu_start=None, acu_end=None, meter_source=run["meter_source"]))

phase("gate1:attempt-2", "assess-access-verify", gate1["started_at"], gate1["ended_at"],
      gate1["input_refs"], [gate1_path, *gate1["output_refs"]], [gate1["rescope"]])
phase("discover", "assess-discover", "2026-12-07T04:35:20Z", "2026-12-07T04:38:46Z",
      ["estate.yaml", ".assessment/gate1-approval.md"], ["exports/discovery/manifest.json"],
      ["Bulk SQL dependencies denied; live history and Power BI model unavailable."])
phase("analyze_breadth", ["assess-inventory", "assess-lineage", "assess-disposition-waves"],
      "2026-12-07T04:38:46Z", "2026-12-07T04:42:25Z", ["exports/discovery/manifest.json"],
      ["inventory/assets.json", "inventory/lineage.json", "inventory/orchestration-map.json",
       "inventory/_staging/breadth/summary.json"], ["Production denominator unknown; parsing partial and explicitly accounted."])
phase("plan:prod-pack-preparation", "assess-prod-pack", "2026-12-07T04:41:28Z", "2026-12-07T04:42:05Z",
      ["estate.yaml", "exports/discovery/manifest.json"], ["exports/prod-pack/README.md"],
      ["DBA recipes only; no collection, intake, or execution."])
phase("plan:sample-picks-and-gate2", "assess-sample-verify", "2026-12-07T04:42:05Z", "2026-12-07T04:44:43Z",
      ["inventory/assets.json", "inventory/lineage.json", ".assessment/01_target_profile"],
      ["reports/gate2-plan.md", "inventory/target-map.json", "inventory/work-packages.json",
       "inventory/verification-spec.json", "inventory/open-questions.json"],
      ["No sample conversion, transport, key validation, target grants or write tested."])

run["status"] = "waiting_gate2"
run["wait_started_utc"] = "2026-12-07T04:44:43Z"
run["planned_units"] = list(dict.fromkeys(run["planned_units"] + ["gate2:approval"]))
run["approvals"] = dict(gate1=dict(ref=gate1["approval_ref"], approved_at="2026-12-07T04:47Z",
                                   approved_matrix_prefix_sha256=gate1["approved_matrix_prefix_sha256"]),
                        gate2=None, prod_pack=None)
inputs = set(run["output_checksums"]) | {".assessment/05_progress", ".assessment/06_decisions",
                                         ".assessment/07_runbook", "reports/open-questions.md"}
for item in run["phases"][2:]:
    inputs.update(item["input_refs"] + item["output_refs"])
inputs.update(str(p.relative_to(root)) for glob in ("exports/prod-pack/*", "inventory/_staging/breadth/*")
              for p in root.glob(glob))
run["output_checksums"] = {ref: hashlib.sha256((root / ref).read_bytes()).hexdigest() for ref in sorted(inputs)}
path.write_text(json.dumps(run, indent=2) + "\n")
print(f"State ready to resume: {run['status']}, {len(run['output_checksums'])} checksummed references; gate2 and clock unset.")
