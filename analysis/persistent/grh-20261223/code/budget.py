"""Here: python3 -I -B -S code/budget.py 128"""
import csv
import sys
from pathlib import Path
path=Path(f'.work/profile{int(sys.argv[1])}.csv')
rows=list(csv.DictReader(path.read_text().splitlines()))
total={key:sum(int(a[key]) for a in rows) for key in ('labels','ordered','groups','probes','direct')}
print(total)
print('index start end peak conservative CPU-s at 190/300/800 ns per probe/direct/label')
acc=0
for row in rows:
    k,lo,hi,z,c,a,b=map(int,(row[q] for q in ('slice','q_min','q_end','peak','labels','probes','direct')))
    s=(190*a+300*b+800*c+999999999)//10**9
    acc+=s
    print(k,lo,hi,z,s)
print('total CPU-s',acc)
