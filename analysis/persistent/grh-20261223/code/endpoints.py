"""Here (after profile): python3 -I -B -S code/endpoints.py 8"""
import csv
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
import fibrekit as fk
n=int(sys.argv[1])
rows=[tuple(map(int,row)) for row in csv.reader(open('.work/endpoints.csv' if len(sys.argv)==2 else sys.argv[2]))]
expected=[]
for i in range(0,n+1):
    b=i*2**31 or 10**7
    for p in range(max(10**7,b-4000)+3,min(n*2**31,b+4000),4):
        if fk.is_inert(p):
            expected.append((p,fk.top_prime(p),*fk.periods(p)))
assert sorted(rows)==expected
print('boundary samples vs fibrekit',len(rows),'PASS')
