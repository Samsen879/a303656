from pathlib import Path
from math import isqrt
import json
n,rem=divmod(3**540+5**270+7986363-3**113-5**200,441)
assert rem==0 and n%39929==0
F=5**81
M=F*F
# Independent lifting: try all five new digits, rather than reuse modular inverse.
r,m=1,5
for _ in range(161):
    mm=5*m
    roots=[r+i*m for i in range(5) if ((r+i*m)**2-n)%mm==0]
    assert len(roots)==1
    r,m=roots[0],mm
assert m==M
overall=[0,0,0]
for root,z in enumerate((r,M-r)):
    width=(isqrt(n)-z)//M+1
    assert (z+M*(width-1))**2<=n<(z+M*width)**2
    V=0
    for j in range(4):
        lines=Path(f"root{root}_shard{j}.out").read_text().splitlines()
        assert len(lines)==2,lines
        c,s=[x.split() for x in lines]
        assert c[0]=="count" and s[0]=="scan"
        assert len(c)==len(s)==9
        beg,end,queries,visits,tests,hits=map(int,s[1:7])
        assert list(map(int,c[1:7]))==[beg,end,queries,visits,0,0]
        assert beg==V==j*width//4 and end==(j+1)*width//4-1
        assert 0<=hits<=tests<=visits<=end-beg+1 and queries>0
        V=end+1
        assert hits==0
        overall[1]+=visits; overall[2]+=tests
    assert V==width
    overall[0]+=width
assert overall[0]==370176438568939
print(json.dumps({"orig_addresses":overall[0],"CRT_visits":overall[1],"final_exact_squares":overall[2],"roots":0,"scanned_full_classes":2,"completed_shards":8},sort_keys=True))
