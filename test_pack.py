import csv, os, re, sys
here=os.path.dirname(os.path.abspath(__file__))
def rows(n): return list(csv.reader(open(f"{here}/files/{n}",encoding="utf-8-sig")))
c=rows("checklist.csv"); assert len(c)==61, len(c)
assert c[0]==["ID","時期","分類","やること","目安・注意","担当","期限","状態"]
ids=[r[0] for r in c[1:]]; assert len(set(ids))==60 and all(r[3] for r in c[1:])
b=rows("budget.csv"); assert len(b)==26 and b[-1][2].startswith("=SUM(") and b[-1][3].startswith("=SUM(")
assert len(rows("box-inventory.csv"))==41
assert len(rows("address-change.csv"))==31
assert "当日表" in open(f"{here}/files/moving-day.md",encoding="utf-8").read()
idx=open(f"{here}/index.html",encoding="utf-8").read()
for href in re.findall(r'href="((?:files/)[^"]+|checklist\.html)"',idx):
    assert os.path.exists(f"{here}/{href}"), href
page=open(f"{here}/checklist.html",encoding="utf-8").read()
assert page.count("☐")==60, page.count("☐")
for n in ("checklist.csv","budget.csv","box-inventory.csv","address-change.csv"):
    assert open(f"{here}/files/{n}","rb").read(3)==b"\xef\xbb\xbf", n  # Excel BOM
print("OK checklist=60 budget=24+total boxes=40 address=30 links+print+BOM verified")
