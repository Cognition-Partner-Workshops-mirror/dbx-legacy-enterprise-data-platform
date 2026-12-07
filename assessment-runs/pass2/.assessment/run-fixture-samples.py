"""Run bounded, aggregate-only SQL Server and Databricks fixture comparisons."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

R = Path(__file__).resolve().parents[1]
WAREHOUSE = "6dc4b80538621b7b"
NAMESPACE = "devin_dev.assess_e1_wwi_pass2"

def clock():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")


def val(rows):
    return ",\n".join("(" + ",".join(row) + ")" for row in rows)


def query(sample, spark, deployed=False):
    nv = "STRING" if spark else "NVARCHAR(80)"
    boolean = "BOOLEAN" if spark else "BIT"
    cast_date=lambda d:f"CAST('{d}' AS DATE)"
    cn=lambda n:f"{'CHAR' if spark else 'NCHAR'}({n})"
    extra = "CAST(0 AS BIGINT)"
    if sample=="S-01":
        names="case_id, v, upper_flag"
        rows=[
            ("1",f"CAST(NULL AS {nv})","0"),("2","''","0"),("3","'n/a'","0"),
            ("4","'  a   b  '","0"),("5",f"CONCAT('x',{cn(160)},'y')","0"),
            ("6",f"CONCAT('a',{cn(9)},'b')","0"),
            ("7",f"CONCAT('a',{cn(13)},{cn(10)},'b')","0"),
            ("8","'miXeD'","1"),("9","' UNKNOWN '","1"),("10","'?'","0"),
            ("11","' spaced '","0"),("12",f"CONCAT('a',{cn(0)},'b')","0"),
        ]
        value="v"
        for c in (9,10,13,160):
            value=f"REPLACE({value},{cn(c)},' ')"
        value=f"TRIM(REPLACE(REPLACE(REPLACE({value},' ','<~>'),'><',''),'<~>',' '))"
        transform=f"CAST(CASE WHEN UPPER(clean) IN ('','NULL','N/A','NA','?','-','UNKNOWN','.') THEN NULL WHEN upper_flag=1 THEN UPPER(clean) ELSE clean END AS {nv})"
        if deployed:
            transform="CAST(stg.ufn_CleanString(v,CAST(upper_flag AS BIT)) AS NVARCHAR(80))"
        input_value="v," if deployed else ""
        ctes=f""",
 cleaned AS (SELECT case_id,{input_value}upper_flag,{value} AS clean FROM input),
 results AS (SELECT case_id,{transform} AS clean_value FROM cleaned WHERE case_id<>12)"""
        columns=["case_id","clean_value"]
        keys=["case_id"]
        extra=f"(SELECT COUNT(*) FROM input WHERE case_id=12 AND REPLACE(v,{cn(0)},'')='ab')"
    elif sample=="S-02":
        names="order_id,order_date,expected_delivery_date,undersupply,backorder_id"
        rows=[(str(i),cast_date(d),cast_date("2024-01-04"),f"CAST({bit} AS {boolean})",back)
              for i,d,bit,back in [(1,"2023-12-31",0,"NULL"),(2,"2024-01-01",0,"NULL"),
                                  (3,"2024-01-02",1,"2"),(4,"2024-01-03",1,"NULL")]]
        ctes=f""",
 results AS (SELECT order_id,order_date,expected_delivery_date,undersupply,backorder_id
             FROM input WHERE order_date>={cast_date("2024-01-01")} AND order_date<{cast_date("2024-01-03")})"""
        columns=names.split(",")
        keys=["order_id"]
    elif sample=="S-03":
        names="natural_key_hash,source_row_version,sale_amount"
        rows=[(f"'{k}'",str(v),f"CAST({a} AS DECIMAL(12,2))") for k,v,a in
              [("a",1,"4.00"),("a",2,"5.00"),("b",1,"NULL"),("c",4,"1.00"),("c",4,"2.00"),("d",3,"3.25")]]
        ctes=""",
 ranked AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY natural_key_hash ORDER BY source_row_version DESC) AS rn,
                   COUNT(*) OVER(PARTITION BY natural_key_hash,source_row_version) AS ties FROM input),
 results AS (SELECT natural_key_hash,source_row_version,sale_amount FROM ranked WHERE rn=1 AND ties=1)"""
        columns=names.split(",")
        keys=["natural_key_hash"]
        extra="(SELECT COUNT(*) FROM ranked WHERE rn=1 AND ties>1)"
    else:
        names="sales_date,region_code,territory_key,channel_key,net_sales,discount,promotion,margin"
        rows=[(cast_date(f"2024-01-{d:02}"),"'R'",str(tr),"1",*(f"CAST({v} AS DECIMAL(12,2))" for v in vals))
              for d,tr,*vals in [(1,1,10,1,"NULL",4),(1,1,5,2,1,1),(2,1,0,0,0,0),(3,1,30,1,0,15),
                                  (5,1,9,1,0,2),(6,1,10,1,0,3),(7,1,7,1,0,2),(8,1,8,0,0,4),
                                  (9,1,11,1,1,6),(3,2,20,1,0,12)]]
        ctes=f""",
 rolled AS (SELECT sales_date,region_code,territory_key,channel_key,
                   SUM(net_sales) AS net_sales,SUM(discount)+COALESCE(SUM(promotion),0) AS total_discount,SUM(margin) AS margin
            FROM input WHERE sales_date>={cast_date("2024-01-01")} AND sales_date<{cast_date("2024-01-11")}
            GROUP BY sales_date,region_code,territory_key,channel_key),
 results AS (SELECT sales_date,region_code,territory_key,channel_key,
              CAST(net_sales AS DECIMAL(18,2)) AS net_sales,CAST(total_discount AS DECIMAL(18,2)) AS total_discount,
              CAST(ROUND(100.0*margin/NULLIF(net_sales,0),2) AS DECIMAL(18,2)) AS margin_pct,
              CAST(AVG(net_sales) OVER(PARTITION BY territory_key,channel_key ORDER BY sales_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS DECIMAL(38,6)) AS rolling_net_sales
              FROM rolled)"""
        keys=["sales_date","region_code","territory_key","channel_key"]
        columns=keys+["net_sales","total_discount","margin_pct","rolling_net_sales"]
        extra="(SELECT COUNT(*) FROM (SELECT sales_date,territory_key,channel_key FROM rolled GROUP BY sales_date,territory_key,channel_key HAVING COUNT(*)>1) peers)"
    source=f"SELECT * FROM (VALUES {val(rows)}) AS v({names})" if not spark else f"SELECT * FROM VALUES {val(rows)} AS v({names})"
    base=f"WITH input AS ({source}){ctes}"
    primary = "CONCAT_WS('|'," + ",".join(keys) + ")" if len(keys)>1 else keys[0]
    checks = ["COUNT(*)","COUNT(DISTINCT "+primary+")","COALESCE(SUM(CASE WHEN "+
              " OR ".join(x+" IS NULL" for x in keys)+" THEN 1 ELSE 0 END),0)",extra]
    strings=[]
    for c in columns:
        checks.extend([f"COUNT(*)-COUNT({c})",f"COUNT(DISTINCT {c})"])
        if c=="undersupply":
            cv=f"CASE WHEN {c} IS NULL THEN NULL WHEN {c}={'TRUE' if spark else '1'} THEN '1' ELSE '0' END"
        else:
            cv=f"CAST({c} AS STRING)" if spark else (f"CONVERT(varchar(10),{c},23)" if c.endswith("date") else f"CAST({c} AS nvarchar(100))")
        strings.append(f"COALESCE({cv},'~NULL~')")
    ordered = [c for c in columns if c not in ("clean_value","undersupply","natural_key_hash","region_code")]
    summary = []
    for c in ordered:
        summary.extend([f"MIN({c})",f"MAX({c})"])
        if not c.endswith("date"):
            summary.append(f"SUM({c})")
    summary = [f"COALESCE(CAST({v} AS STRING),'~NULL~')" if spark else
               f"COALESCE(CONVERT(varchar(100),{v},23),'~NULL~')" for v in summary]
    checks.append("CONCAT_WS(',',"+",".join(summary)+")" if summary else "'not_applicable'")
    payload="CONCAT_WS('|',"+",".join(strings)+")"
    if spark:
        hashes=f"sha2(concat_ws(',',array_sort(collect_list(sha2({payload},256)))),256)"
        agg=checks+[f"lower({hashes})"]
    else:
        hashes=f"LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',CONVERT(varchar(max),{payload} COLLATE Latin1_General_100_BIN2_UTF8)),2))"
        hashes=f"LOWER(CONVERT(varchar(64),HASHBYTES('SHA2_256',STRING_AGG({hashes},',') WITHIN GROUP (ORDER BY {hashes})),2))"
        agg=checks+[hashes]
    agg=",".join(f"{v} AS m{i}" for i,v in enumerate(agg))
    return base+"\nSELECT "+agg+" FROM results",base+"\nSELECT "+",".join(columns)+" FROM results"


def sqlserver(statement, database):
    env=os.environ.copy()
    env["SQLCMDPASSWORD"]=env["E1_READER_PASSWORD"]
    proc=subprocess.run(["docker","exec","-i","-e","SQLCMDPASSWORD","e1-wwi-nonprod",
                         "/opt/mssql-tools18/bin/sqlcmd","-S","localhost","-U","e1_metadata_reader","-C","-b",
                         "-W","-h","-1","-s","|","-d",database],input="SET NOCOUNT ON;\n"+statement+";\nGO\n",
                        env=env,text=True,capture_output=True,timeout=45)
    if proc.returncode:
        match=re.search(r"Msg (\d+)",proc.stderr+proc.stdout)
        raise RuntimeError("SQL Server error "+(match[1] if match else str(proc.returncode)))
    return [x.split("|") for x in proc.stdout.strip().splitlines() if x.strip()]


def databricks(statement):
    payload=dict(warehouse_id=WAREHOUSE,catalog="devin_dev",statement=statement,
                 wait_timeout="30s",on_wait_timeout="CONTINUE",disposition="INLINE")
    def api(args):
        proc=subprocess.run(["databricks","api",*args],text=True,capture_output=True,timeout=70)
        if proc.returncode:
            raise RuntimeError("Databricks CLI error "+str(proc.returncode))
        return json.loads(proc.stdout)
    out=api(["post","/api/2.0/sql/statements","--json",json.dumps(payload)])
    sid=out["statement_id"]
    for _ in range(6):
        state=out["status"]["state"]
        if state=="SUCCEEDED":
            return sid,out["result"]["data_array"]
        if state not in ("PENDING","RUNNING"):
            raise RuntimeError("Databricks "+state+" "+out["status"].get("error",{}).get("error_code","UNKNOWN")+" "+sid)
        out=api(["get",f"/api/2.0/sql/statements/{sid}"])
    api(["post",f"/api/2.0/sql/statements/{sid}/cancel"])
    raise RuntimeError("Databricks statement exceeded bounded wait "+sid)


def canon_type(t):
    t=t.lower().replace(" ","")
    if t.startswith(("varchar","nvarchar","char","nchar")):
        return "string"
    return {"bit":"boolean","integer":"int"}.get(t,t)


def source(sample, deployed=False):
    q,desc=query(sample,False,deployed)
    db={"S-01":"WideWorldImportersStaging","S-02":"WideWorldImporters","S-03":"WideWorldImportersDW","S-04":"WideWorldImportersDW"}[sample]
    describe="SELECT name,system_type_name FROM sys.dm_exec_describe_first_result_set(N'"+desc.replace("'","''")+"',NULL,0) ORDER BY column_ordinal"
    meta = sqlserver(describe,db)
    [result] = sqlserver(q,db)
    return [[c,canon_type(t)] for c,t in meta],result


def target(sample):
    q,desc=query(sample,True)
    schema_id,meta=databricks("DESCRIBE QUERY "+desc)
    agg_id,[result]=databricks(q)
    return [[c,canon_type(t)] for c,t,*_ in meta],result,[schema_id,agg_id]


def timed(task, sample):
    start=time.monotonic()
    result=task(sample)
    return result,round(time.monotonic()-start,3)


def main():
    start=clock()
    ids=["S-01","S-02","S-03","S-04"]
    selected = set(sys.argv[1:] or ids)
    assert selected <= set(ids)
    receipt_path=R/"reports/sample-evidence.json"
    previous=json.loads(receipt_path.read_text()) if receipt_path.exists() else {}
    old_samples={row["id"]:row for row in previous.get("samples",[])}
    proof={}
    for sample in ids:
        if sample not in selected:
            continue
        for platform,spark in (("sqlserver",False),("databricks",True)):
            query_text, schema_query=query(sample,spark)
            templates = query_text + ";\n\n-- Projection used for schema-only description (do not execute directly):\n"
            templates += "\n".join("-- "+line for line in schema_query.splitlines())+";\n"
            name=f"reports/sample-sql/{sample}-{platform}.sql"
            (R/name).write_text(templates)
            proof[sample,platform]={"path":name,"sha256":hashlib.sha256(templates.encode()).hexdigest()}
    document=json.loads((R/"inventory/verification-spec.json").read_text())
    plan=json.loads((R/"inventory/work-packages.json").read_text())
    assert len(document["specs"])==4
    assert all(any(w["is_sample"] and s["asset"] in w["assets"] for w in plan["packages"]) for s in document["specs"])
    receipt=[]
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs={x:(pool.submit(timed,source,x),pool.submit(timed,target,x)) for x in ids if x in selected}
        for sample,spec in zip(ids,document["specs"]):
            spec["target"]=f"Query-local result only, no UC object ({NAMESPACE} approved write boundary)"
            if sample not in selected:
                receipt.append(old_samples[sample])
                continue
            row=dict(id=sample,asset=spec["asset"],result="not_run",basis="synthetic_fixture",run_at=clock(),templates=[proof[sample,x] for x in ("sqlserver","databricks")])
            local,remote=jobs[sample]
            errors={}
            for platform,future in (("sqlserver",local),("databricks",remote)):
                try:
                    (schema, metrics, *meta), elapsed=future.result()
                    row[platform]={"schema":schema,"row_count":int(metrics[0]),"distinct_keys":int(metrics[1]),
                                   "null_keys":int(metrics[2]),"diagnostic_count":int(metrics[3]),
                                   "column_null_and_distinct_counts":list(map(int,metrics[4:-2])),
                                   "ordered_numeric_and_date_aggregates":metrics[-2],
                                   "elapsed_seconds":elapsed,
                                   "keyed_hash":metrics[-1]}
                    if meta:
                        row[platform]["statement_ids"]=meta[0]
                except (RuntimeError,ValueError,TypeError,subprocess.TimeoutExpired) as exc:
                    errors[platform]=str(exc) if isinstance(exc,RuntimeError) else type(exc).__name__
            if errors:
                row["errors"]=errors
            else:
                l,r=row["sqlserver"],row["databricks"]
                fields=("schema","row_count","distinct_keys","null_keys","column_null_and_distinct_counts",
                        "ordered_numeric_and_date_aggregates","keyed_hash")
                row["checks"]={field:l[field]==r[field] for field in fields}
                row["checks"]["valid_keys"]=all(x["row_count"]==x["distinct_keys"] and x["null_keys"]==0 for x in (l,r))
                if sample in ("S-03","S-04"):
                    row["checks"]["expected_diagnostic"]=l["diagnostic_count"]==r["diagnostic_count"]==(1 if sample=="S-03" else 0)
                row["result"]="pass" if all(row["checks"].values()) else "fail"
            spec["result"]=dict(status=row["result"],run_at=row["run_at"],details_ref="reports/sample-evidence.json")
            if sample=="S-04":
                spec.pop("tolerances",None)
            receipt.append(row)
            print(sample,row["result"],row.get("errors") or [k for k,v in row["checks"].items() if not v],flush=True)
    doc=dict(run_id=document["run_id"],basis="synthetic_fixture",started_utc=start,ended_utc=clock(),
             warehouse=WAREHOUSE,real_data_parity="not_run",materialized_objects=0,production_queries_tested=0,samples=receipt)
    doc["started_utc"]=previous.get("started_utc",start)
    doc["retry_utc"]=start
    receipt_path.write_text(json.dumps(doc,indent=2,sort_keys=True)+"\n")
    document["generated_at"]=doc["ended_utc"]
    (R/"inventory/verification-spec.json").write_text(json.dumps(document,indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    main()
