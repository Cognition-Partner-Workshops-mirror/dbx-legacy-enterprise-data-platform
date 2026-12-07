"""Record the delivered snapshot without promoting missing checks to passes."""
import hashlib
import json
from pathlib import Path

root=Path(__file__).resolve().parents[2]
path=root/"inventory/_state/run.json"
run=json.loads(path.read_text())
pack="exports/prod-pack/accepted"
summary=json.loads((root/pack/"intake-summary.json").read_text())
run["status"]="delivered_with_open_checks"
run["wait_started_utc"]=None
run["acu_used"]=10
run["meter_source"]="Owner-reported approximate cumulative ACUs at pack return; not a final meter reading."
run["approvals"]["prod_pack"]=dict(ref=f"{pack}/manifest.json",
                                  manifest_sha256=summary["manifest_sha256"],
                                  decision="Owner-attested fixture metadata accepted with scoped exclusions.")
def phase(ident,unit,start,end,inputs,outputs,exceptions,*,status="done",acu=None):
    row=dict(id=ident,unit=unit,status=status,started_at=start,ended_at=end,
             input_refs=inputs,output_refs=outputs,exceptions=exceptions,
             acu_start=acu,acu_end=None,meter_source=run["meter_source"] if acu else "unmetered")
    run["phases"]=[p for p in run["phases"] if p["id"]!=ident]+[row]
phase("intake:prod-pack","assess-prod-pack","2026-12-07T04:52:49Z","2026-12-07T04:54:12Z",
      [f"{pack}/manifest.json"],[f"{pack}/intake-summary.json","inventory/assets.json","inventory/orchestration-map.json"],
      ["830 scoped fixture IDs only; incomplete observed usage."],acu=10)
phase("depth-and-waves",["assess-lineage","assess-disposition-waves"],"2026-12-07T04:54:12Z","2026-12-07T04:56:12Z",
      [f"{pack}/intake-summary.json","evidence/discovery/depth.md"],
      ["inventory/lineage.json","inventory/target-map.json","inventory/work-packages.json","inventory/open-questions.json"],
      ["Partial depth and no validated source-to-report path; no calibrated forecasts."])
phase("samples:approved","assess-sample-verify","2026-12-07T04:54:42Z","2026-12-07T04:56:54Z",
      [".assessment/gate2-approval.md"],["inventory/verification-spec.json","evidence/samples/results.md"],
      ["Only component checks completed, full parity not_run for all four."])
phase("close:readout","assess-readout","2026-12-07T04:57:09Z","2026-12-07T04:58:12Z",
      ["inventory/assets.json","inventory/lineage.json","inventory/work-packages.json"],
      ["reports/estate-overview.md","reports/migration-plan.md","reports/open-questions.md","reports/run-evaluation.md"],
      ["Provisional publication, not a fully verified run."])
phase("close:audit","assess-readout",None,None,["reports/run-evaluation.md"],["reports/independent-audit.md"],
      ["Fresh independent reviewer unavailable; outstanding."],status="not_run")
refs=set(run["output_checksums"])
for pattern in (f"{pack}/**/*","evidence/discovery/*","evidence/samples/*","reports/**/*.md","inventory/*.json"):
    refs.update(str(p.relative_to(root)) for p in root.glob(pattern) if p.is_file())
run["output_checksums"]={ref:hashlib.sha256((root/ref).read_bytes()).hexdigest() for ref in sorted(refs)}
path.write_text(json.dumps(run,indent=2)+"\n")
print(f"Closeout state: {run['status']}; {len(refs)} checksums; independent review not_run.")
