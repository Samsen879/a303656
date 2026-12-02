from ast import literal_eval
from hashlib import sha256
from itertools import product
from json import loads
from pathlib import Path
import re
import sys

root=Path(__file__).resolve().parent
base=root/"sources/1312"
merge=base/"a303656-k57-merged-audit"
ordinary=base/"a303656-ordinary-transport"
zero=base/"a303656-zero-transport"
old=base/"a303656-second-ordinary/frozen-1257"
digest=lambda items:sha256(repr(sorted(items)).encode()).hexdigest()

for part in (merge,ordinary,zero,old):
    for line in (part/"SHA256SUMS").read_text().splitlines():
        expected,name=line.split(maxsplit=1)
        assert sha256((part/name).read_bytes()).hexdigest()==expected,(part.name,name)

summary=loads((merge/"summary.json").read_text())
charts={v[0]:tuple(v) for v in summary["charts"]}
assert set(charts)==set(range(11))
assert sum(v[1] for v in charts.values())==summary["ordinary_keys"]==146388
assert sum(v[2] for v in charts.values())==summary["zero_keys"]==14551
assert all(v[1:3]==((13288,1241) if k==6 else (13310,1331)) for k,v in charts.items())
assert summary["actual_keys"]==146388+14551==160939
assert summary["ambient_keys"]==11*11**4==161051
assert int(summary["original_roots_mod_11_16"])==11*(20*11**16+11**17)*11**23==341*11**39
assert digest(charts.values())==summary["chart_ledger_sha256_python_repr_sorted_tuples"]

atlas={}
for line in (root/"receipts/atlas-1312.stdout").read_text().splitlines():
    if line.startswith("ATLAS "):
        _,i,point=line.split(" ",2)
        atlas[int(i)]=literal_eval(point)
assert set(atlas)==set(charts) and len(set(atlas.values()))==11
assert digest(atlas.items())==summary["atlas_sha256_python_repr_sorted_entries"]

stored=loads((merge/"holes.json").read_text())
o,z=({tuple(k) for k in stored[side]} for side in ("ordinary","zero"))
assert len(o)==len(stored["ordinary"])==22 and len(z)==len(stored["zero"])==90
assert not o&z and len(o|z)==161051-160939
assert all(tuple(c%121 for c in k)==atlas[6] for k in o|z)
assert digest(o|z)==summary["holes_sha256_python_repr_sorted_keys"]
assert digest(z)=="ab449952fcd9d728b98f9011f742af69ba85ecf5013f599e9c6be1bf62b570fc"
assert digest(o)=="aee8f8f60ee2c9a4d94ef423effefe64c508e05a8e659f945b2b2c3bfcdbcfbe"

# Independent bounded-digit image, preserving common coordinates (not a subgroup closure).
text=(zero/"verify.py").read_text()
centers=literal_eval(text.split("anchors=",1)[1].split("seen=set()",1)[0])
cols=((-1,4),(-1,4),(4,7),(-5,5),(-1,2))
reached={(sum(d*c[0] for d,c in zip(ds,cols))%121,
          sum(d*c[1] for d,c in zip(ds,cols))%11) for ds in product(range(11),repeat=5)}
assert len(reached)==1241 and (35,0) in reached and (36,0) not in reached
def embed(center,i,j):
    return tuple((c+121*a*i+1331*b*j)%14641
                 for c,a,b in zip(center,(64,2,74,6,33),(7,0,4,9,0)))
z_calc={embed(centers[6],i,j) for i,j in product(range(121),range(11)) if (i,j) not in reached}
assert z_calc==z

# Each later ordinary receipt is a separate original input. Its cardinality
# and zero overlap are checked against the merged atlas without re-adding addresses.
for i in range(2,11):
    lines=(ordinary/f"receipts/chart-{i}.txt").read_text().splitlines()
    assert f"OVERLAP {i} 0" in lines
    record=next(row for row in lines if row.startswith(f"CHART {i} "))
    _,_,count,rest=record.split(" ",3)
    table=literal_eval(rest.partition("}")[0]+"}")
    assert int(count)==charts[i][1] and sum(table.values())==int(count)
    assert table==({1:1756,2:11532} if i==6 else {2:13310})
    assert len([s for s in lines if s.startswith(f"ORDINARY {i} ")])==20
assert "ORDINARY_KEYS 13310 " in (old/"REPLAY.txt").read_text()
assert "13,310" in (root/"sources/prior/1278-README.md").read_text()

print("atlas",len(atlas),"ordinary",sum(v[1] for v in charts.values()),
      "zero",sum(v[2] for v in charts.values()),"distinct_holes",len(o|z),
      "holes_digest",digest(o|z))

if sys.argv[1:]==["--constituents-only"]:
    raise SystemExit(0)
assert not sys.argv[1:]
out=(root/"receipts/charts-016.stdout").read_text().splitlines()
selected={}
for row in out:
    if row.startswith("CHART "):
        m=re.fullmatch(r"CHART (\(.*\)) ROOTS16 (\d+) [0-9a-f]+",row)
        assert m
        chart=literal_eval(m[1])
        selected[chart[0]]=chart
        assert chart==charts[chart[0]] and int(m[2])==31*11**39
assert set(selected)=={0,1,6}
assert sum(row.startswith("RAW16 ") for row in out)==6
assert any(row.startswith("UNION 43811 ") and " 112 "+digest(o|z)+" " in row for row in out)
print("selected_merged_replays",sorted(selected),"printed_raw_sentinels",6)
