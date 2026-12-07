# Gate 1 export-only evidence

2026-12-07T04:29:01Z: `python3 assessment-runs/pass1/evidence/gate1/probe_git.py` exited 0 when run at the legacy checkout. All reads use Git revision `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`.

- OLTP and DW SSDT SQL project manifests parsed; Sales/Tables/Orders.sql and Fact/Tables/Sale.sql listed, respectively.
- wwi-ssis/wwi-ssis/Daily ETL.dtproj listed DailyETLMain.dtsx; ssis/00_orchestration/WWI_Orchestration.dtproj listed Master_Daily_ETL.dtsx. Both DTSX roots parsed as Executable.
- sqlserver/agent/10_job_WWI_Daily_ETL.sql contains WWI - Daily ETL, six job-step declarations and the WWI - Nightly 0130 attachment. No history inferred.
- wwi-ssasmd/wwi-ssasmd/WideWorldImportersMultidimensionalCube.dwproj lists Wide World Importers.cube; the definition parsed as Cube.
- WWI-SalesOrders.pbix and WWIDW-Sales.pbix each expose one parsed section in Report/Layout. Embedded DataModel entries were not opened; no separate metadata-only model definitions were verified. No PBIX or cache contents were copied into the assessment.
- No live usage, deployment, job history or BI refresh was probed.
