"""HEURISTIC. Here: python3 -I -B -S code/probeshare.py | cmp - code/receipts/probeshare.txt"""
import csv
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
r=Path(__file__).resolve().parent/'receipts'
rows={}
for group in ('0_3','4_4','5_5','6_7','8_8'):
    with (r/f'rangeprobe_3094132_45000_32_{group}.csv').open() as f:
        for line in csv.reader(f):
            if line[0]=='sum' and line[5]=='4095' and int(line[6]) in (7,8):
                key=tuple(map(int,[line[6],*line[1:4]]))
                assert key not in rows
                rows[key]=F(line[8])
assert len(rows)==2*9*2*32
def info(vals):
    a=sum(vals)/32
    assert a>=0
    return a,sqrt(a),sqrt(sum((x-a)**2 for x in vals)/(31*32))
t=(r/'probetotal.txt').read_text().splitlines()
for query in (7,8):
    def read(ids):
        return info([sum(rows[query,i,o,j] for i in ids for o in (0,1)) for j in range(32)])
    allval=read(range(9))[0]
    check,=[line.split()[4] for line in t if line.startswith(f'range {query} 4095 ')]
    assert abs(F(check)-allval)<allval/10**10
    print('range',query,'bands mean root SE fraction')
    for L,R in [(i,i) for i in range(9)]+[(0,2),(3,5),(6,8),(0,8)]:
        a,s,e=read(range(L,R+1))
        if query==7 and L==R:
            row,=[line for line in t if line.startswith(f'top 4095 {L} ')]
            assert abs(F(row.split()[3])-a)<a/10**10
        print(f'{L}-{R}',*(f'{float(x):.12g}'for x in (a,s,e,a/allval)))
print('PASS',len(rows))
