"""One-time E1 metadata export for the approved, pinned inputs (no deployment)."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import zipfile
from lxml import etree

RUN = Path(__file__).resolve().parents[1]
REPO = RUN.parents[1]
PIN = "137c0c044ae9f19e3e29f16dabe02a7a863d2fce"
DBS = {"wwi-oltp": "WideWorldImporters", "wwi-dw": "WideWorldImportersDW", "wwi-staging": "WideWorldImportersStaging"}
ROOTS = ("wwi-ssdt", "wwi-dw-ssdt", "sqlserver", "ssis", "wwi-ssis", "wwi-ssasmd", "power-bi-dashboards")
Q = """
SET NOCOUNT ON;
SELECT DB_NAME() AS database_name, ORIGINAL_LOGIN() AS principal,
JSON_QUERY((SELECT s.schema_id,s.name FROM sys.schemas s
WHERE s.name NOT IN ('dbo','sys','guest','INFORMATION_SCHEMA') AND s.name NOT LIKE 'db[_]%'
ORDER BY s.name FOR JSON PATH)) AS schemas,
JSON_QUERY((SELECT o.object_id,s.name AS schema_name,o.name,o.type,o.type_desc,
CONVERT(varchar(64),HASHBYTES('SHA2_256',OBJECT_DEFINITION(o.object_id)),2) AS module_sha256,
(SELECT SUM(CONVERT(bigint,p.rows)) FROM sys.partitions p WHERE p.object_id=o.object_id AND p.index_id IN(0,1)) AS partition_row_estimate,
JSON_QUERY((SELECT c.column_id,c.name,t.name AS type_name,c.max_length,c.precision,c.scale,c.is_nullable
FROM sys.columns c JOIN sys.types t ON c.user_type_id=t.user_type_id
WHERE c.object_id=o.object_id ORDER BY c.column_id FOR JSON PATH)) AS columns,
JSON_QUERY((SELECT i.name,i.is_primary_key,i.is_unique,
JSON_QUERY((SELECT c.name,ic.key_ordinal FROM sys.index_columns ic JOIN sys.columns c
ON c.object_id=ic.object_id AND c.column_id=ic.column_id
WHERE ic.object_id=i.object_id AND ic.index_id=i.index_id AND ic.key_ordinal>0
ORDER BY ic.key_ordinal FOR JSON PATH)) AS key_columns
FROM sys.indexes i WHERE i.object_id=o.object_id AND (i.is_primary_key=1 OR i.is_unique_constraint=1)
ORDER BY i.name FOR JSON PATH)) AS keys,
JSON_QUERY((SELECT fk.name,OBJECT_SCHEMA_NAME(fk.referenced_object_id) AS ref_schema,
OBJECT_NAME(fk.referenced_object_id) AS ref_table
FROM sys.foreign_keys fk WHERE fk.parent_object_id=o.object_id ORDER BY fk.name FOR JSON PATH)) AS foreign_keys,
JSON_QUERY((SELECT c.name,c.type
FROM sys.objects c WHERE c.parent_object_id=o.object_id AND c.type IN ('C','D','F','PK','UQ')
ORDER BY c.name FOR JSON PATH)) AS constraints
FROM sys.objects o JOIN sys.schemas s ON o.schema_id=s.schema_id
WHERE o.is_ms_shipped=0 AND o.type IN ('U','V','P','PC','FN','IF','TF','FS','FT','SQ','SO','TR','TA','SN','ET')
ORDER BY s.name,o.name FOR JSON PATH)) AS objects
FOR JSON PATH, WITHOUT_ARRAY_WRAPPER;
"""

def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha(b):
    return hashlib.sha256(b).hexdigest()

def writelines(path, rows):
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows), encoding="utf-8")

def lname(tag):
    return etree.QName(tag).localname

def xml(path):
    return etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()

def manifest():
    return subprocess.check_output(["git", "ls-tree", "-r", "-z", "--name-only", PIN, "--", *ROOTS],
                                   cwd=REPO).decode().rstrip("\0").split("\0")

def source():
    paths = manifest()
    refs = {}
    declared = []
    for path in paths:
        p = REPO / path
        if p.suffix not in (".sqlproj", ".dtproj", ".dwproj"):
            continue
        elements = xml(p)
        for el in elements.iter():
            if not isinstance(el.tag, str):
                continue
            tag = lname(el.tag)
            at = {lname(k): v for k, v in el.attrib.items()}
            value = at.get("Include") if tag == "Build" else at.get("Name") if tag == "Package" else el.text if tag == "FullPath" else None
            if not value or Path(value.replace("\\", "/")).suffix not in (".sql", ".dtsx", ".cube", ".dim", ".dsv", ".ds", ".partitions", ".database"):
                continue
            member = (Path(path).parent / value.replace("\\", "/")).as_posix()
            declared.append({"manifest": path, "line": el.sourceline, "member": member, "exists_in_pin": member in paths})
            refs.setdefault(member, []).append(path)
    for path in paths:
        p = Path(path)
        raw = (REPO / p).read_bytes()
        prefix = p.parts[0]
        status = "manifest_member" if path in refs else "context_only"
        if prefix == "sqlserver" and p.suffix == ".sql":
            status = "stage_definition"
        if prefix == "power-bi-dashboards" and p.suffix == ".pbix":
            status = "report_metadata_only"
        if path == "ssis/orchestration-plan.json":
            status = "declared_plan"
        if p.suffix in (".sqlproj", ".dtproj", ".dwproj"):
            status = "project_manifest"
        if prefix in ("ssis", "wwi-ssis") and p.suffix == ".conmgr":
            status = "alias_definition"
        row = {"path": path, "sha256": sha(raw), "classification": status, "manifest_paths": refs.get(path, [])}
        if status == "report_metadata_only":
            with zipfile.ZipFile(REPO / p) as z:
                row["has_embedded_model"] = "DataModel" in z.namelist()
                row["report_sections"] = len(json.loads(z.read("Report/Layout").decode("utf-16-le"))["sections"])
        yield row
    writelines(RUN / "exports/source/project-members.jsonl", sorted(declared, key=lambda x: (x["manifest"], x["line"])))

def live():
    defaults = os.environ.copy()
    defaults["SQLCMDPASSWORD"] = defaults.pop("E1_READER_PASSWORD")
    for system, db in DBS.items():
        args = ["docker", "exec", "-i", "-e", "SQLCMDPASSWORD", "e1-wwi-nonprod",
                "/opt/mssql-tools18/bin/sqlcmd", "-S", "localhost", "-U", "e1_metadata_reader",
                "-C", "-b", "-d", db, "-y", "0", "-w", "65535", "-f", "65001"]
        p = subprocess.run(args, input=Q.encode(), env=defaults, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
        if p.returncode:
            raise SystemExit(f"{db}: SQL metadata export failed ({p.returncode}): {p.stderr.decode(errors='replace').strip()}")
        raw = b"".join(p.stdout.splitlines()).strip()
        data = json.loads(raw[raw.index(b"{"):])
        assert data["database_name"] == db and data["principal"] == "e1_metadata_reader"
        rows = [{"record_type": "schema", **x} for x in data.get("schemas", [])]
        rows.extend({"record_type": "object", **x} for x in data.get("objects", []))
        keys = {(r["record_type"], r.get("schema_name"), r["name"]) for r in rows}
        assert len(rows) == len(keys)
        output = RUN / f"exports/sqlserver/{system}.jsonl"
        writelines(output, rows)
        print(system, len(rows), "records", sha(output.read_bytes()))

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("mode", choices=("source", "sql"))
    mode = cli.parse_args().mode
    if mode == "sql":
        live()
    else:
        rows = list(source())
        assert len({r["path"] for r in rows}) == len(rows)
        output = RUN / "exports/source/pinned-files.jsonl"
        writelines(output, rows)
        print("pinned source", len(rows), dict(Counter(r["classification"] for r in rows)), sha(output.read_bytes()))
