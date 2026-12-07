import io
import json
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile


REVISION = "137c0c044ae9f19e3e29f16dabe02a7a863d2fce"


def blob(path):
    return subprocess.check_output(["git", "show", f"{REVISION}:{path}"])


def element_name(element):
    return element.tag.rsplit("}", 1)[-1]


resolved = subprocess.check_output(["git", "rev-parse", f"{REVISION}^{{commit}}"], text=True).strip()
assert resolved == REVISION
print(f"legacy source revision: {resolved}")

for system, project, expected_file in [
    ("sql-wwi-oltp", "wwi-ssdt/wwi-ssdt/WideWorldImporters.sqlproj", "Sales/Tables/Orders.sql"),
    ("sql-wwi-dw", "wwi-dw-ssdt/wwi-dw-ssdt/WideWorldImportersDW.sqlproj", "Fact/Tables/Sale.sql"),
]:
    build = ET.fromstring(blob(project))
    found = any(node.get("Include", "").replace("\\", "/") == expected_file for node in build.iter())
    print(f"{system}: SQL project manifest parsed; {expected_file} listed={found}")

for system, base, project, package in [
    ("ssis-wwi-stock", "wwi-ssis/wwi-ssis", "Daily ETL.dtproj", "DailyETLMain.dtsx"),
    ("ssis-wwi-custom", "ssis/00_orchestration", "WWI_Orchestration.dtproj", "Master_Daily_ETL.dtsx"),
]:
    manifest = ET.fromstring(blob(f"{base}/{project}"))
    in_manifest = any(
        element_name(node) == "Package" and package in node.attrib.values()
        for node in manifest.iter()
    )
    definition = ET.fromstring(blob(f"{base}/{package}"))
    print(f"{system}: {project} parsed; {package} listed={in_manifest}; definition root={element_name(definition)}")

agent = blob("sqlserver/agent/10_job_WWI_Daily_ETL.sql").decode("utf-8-sig")
job = bool(re.search(r"DECLARE @JobName SYSNAME\s*=\s*N'WWI - Daily ETL'", agent))
schedule = bool(re.search(r"sp_attach_schedule[^;]+N'WWI - Nightly 0130'", agent))
steps = len(re.findall(r"\bsp_add_jobstep\b", agent))
print(f"agent-wwi: WWI - Daily ETL job={job}; WWI - Nightly 0130 attached={schedule}; step definitions={steps}")

base = "wwi-ssasmd/wwi-ssasmd"
ssas_project = ET.fromstring(blob(f"{base}/WideWorldImportersMultidimensionalCube.dwproj"))
cube_name = "Wide World Importers.cube"
in_project = any(node.text == cube_name for node in ssas_project.iter())
cube = ET.fromstring(blob(f"{base}/{cube_name}"))
print(f"ssas-wwi: project XML parsed; {cube_name} listed={in_project}; definition root={element_name(cube)}")

for report in ["WWI-SalesOrders.pbix", "WWIDW-Sales.pbix"]:
    with zipfile.ZipFile(io.BytesIO(blob(f"power-bi-dashboards/{report}"))) as archive:
        # Restrict entry reads to report metadata. Never read or extract DataModel.
        layout = json.loads(archive.read("Report/Layout").decode("utf-16-le").lstrip("\ufeff"))
        print(f"pbi-wwi: {report} layout parsed; report sections={len(layout['sections'])}; DataModel entry present={'DataModel' in archive.namelist()}, not read")
