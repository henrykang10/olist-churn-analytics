"""Build an offline Power BI project with the four aggregate rows embedded."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPORT = "RFM.Report/definition/"
PAGE = "acfba1184b08c619e70a"
BASE = "https://developer.microsoft.com/json-schemas/fabric/item/"


def save(path, obj, schema=None):
    path = ROOT / path
    path.parent.mkdir(exist_ok=True, parents=True)
    if schema:
        obj = {"$schema": BASE + schema + "/schema.json", **obj}
    path.write_text(json.dumps(obj, indent=2), encoding="utf8")


def report(path, item, schema_version, **obj):
    save(REPORT + path, obj, "report/definition/" + item + "/" + schema_version)


def visual(i, x, y, w, h, kind, roles=None, **props):
    name = f"{i:020x}"
    if roles:
        states = {role: {"projections": [project(f) for f in fields]}
                  for role, fields in roles.items()}
        props["query"] = {"queryState": states}
    report(f"pages/{PAGE}/visuals/{name}/visual.json", "visualContainer", "2.1.0",
           name=name, position=dict(x=x, y=y, width=w, height=h, z=i, tabOrder=i),
           visual=dict(visualType=kind, **props))


def project(field):
    col = {"Column": {"Expression": {"SourceRef": {"Entity": "Segments"}}, "Property": field}}
    return dict(field=col, queryRef="Segments." + field, nativeQueryRef=field,
                displayName=labels.get(field, field))


def note(i, x, y, w, h, title, size):
    run = dict(value=title, textStyle=dict(fontSize=f"{size}pt", color="#173853", fontWeight="bold"))
    visual(i, x, y, w, h, "textbox", objects={"general": [
        {"properties": {"paragraphs": [{"textRuns": [run]}]}}]})


with (ROOT / "segments.csv").open() as stream:
    fields, *rows = csv.reader(stream)
assert len(rows) == 4
decimals = {"MedianDays", "MeanOrders", "MedianBRL", "Payments"}
columns, types = [], []
for f in fields:
    dtype, mtype = ("string", "text") if f == "Segment" else (
        ("double", "number") if f in decimals else ("int64", "Int64.Type"))
    col = dict(name=f, sourceColumn=f, dataType=dtype, summarizeBy="none")
    if dtype != "string":
        col["formatString"] = "#,0.00" if f in decimals else "#,0"
    columns.append(col)
    types.append(f"{f} = {mtype}")
records = [json.dumps([row[0]] + [float(x) if '.' in x else int(x) for x in row[1:]])
           .replace("[", "{").replace("]", "}") for row in rows]
m = "#table(type table [" + ", ".join(types) + "], {" + ", ".join(records) + "})"
table = dict(name="Segments", columns=columns, partitions=[
    dict(name="Segments", mode="import", source=dict(type="m", expression=m))])
save("RFM.SemanticModel/model.bim", dict(compatibilityLevel=1567,
     model=dict(culture="en-US", defaultPowerBIDataSourceVersion="powerBI_V3", tables=[table])))
save("RFM.SemanticModel/definition.pbism", dict(version="1.0", settings={}),
     "semanticModel/definitionProperties/1.0.0")
save("RFM.Report/definition.pbir", dict(version="4.0", datasetReference={
    "byPath": {"path": "../RFM.SemanticModel"}}), "report/definitionProperties/2.0.0")
save("RFM.pbip", dict(version="1.0", artifacts=[dict(report=dict(path="RFM.Report"))],
                       settings={"enableAutoRecovery": True}))
report("version.json", "versionMetadata", "1.0.0", **{"version":"2.0.0"})
report("report.json", "report", "2.1.0", themeCollection={})
report("pages/pages.json", "pagesMetadata", "1.0.0", pageOrder=[PAGE], activePageName=PAGE)
report(f"pages/{PAGE}/page.json", "page", "1.4.0", name=PAGE, displayName="Buyer segments",
       displayOption="FitToPage", width=1360, height=800)
labels = dict(MedianBRL="Median spend (BRL)", MedianDays="Median days since purchase",
              MeanOrders="Orders per buyer", Payments="Payments (BRL)")
note(1, 24, 10, 1290, 58, "Olist   /   Customer segments      •      29 August 2018", 26)
note(2, 24, 73, 1290, 48, "Only 3% ordered twice or more. Older higher spenders account for 62% of payments.", 17)
visual(3, 24, 135, 1310, 192, "tableEx", {"Values": fields[:6]})
for j, (metric, title, names) in enumerate([
    ("R", "Recency  /  days", ["181+", "91–180", "0–90"]),
    ("F", "Frequency  /  orders", ["1 order", "2 orders", "3+ orders"]),
    ("M", "Spend  /  BRL", ["≤100", ">100 to 200", ">200"])]):
    x = 24 + 444*j
    note(4+j, x, 330, 420, 48, title, 16)
    scores = [metric + str(k) for k in range(1, 4)]
    labels.update(zip(scores, names))
    visual(7+j, x, 380, 425, 340, "hundredPercentStackedBarChart",
           {"Category": ["Segment"], "Y": scores}, visualContainerObjects={
               "title": [{"properties": {"show": {"expr": {"Literal": {"Value": "false"}}}}}]})
note(10, 24, 739, 1320, 48, "Each bar covers one segment. Scores increase from 1 to 3. Delivered orders only. Source: Olist.", 13)
