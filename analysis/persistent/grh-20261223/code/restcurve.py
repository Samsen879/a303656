"""After bash code/rest.sh, from here
python3 -I -B -S code/restcurve.py build >.work/bonus.txt
python3 -I -B -S code/restcurve.py check code/receipts/bonus.txt
"""
from bisect import bisect_right
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slopecert import read,source
K=5
active=[29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
path=Path('.work/rest.txt')
def limits():
    profile=[0]*17;rows=[]
    for j,line in enumerate(path.read_text().splitlines()):
        p,h,m,*arr=map(int,line.split())
        assert len(arr)==136 and 0<=min(arr)<=max(arr)<2**58
        for k in range(1,17):
            t=sorted(arr[k*(k-1)//2:k*(k+1)//2])
            total=0
            for i,w in enumerate(t,1):
                total+=w
                profile[k-i]=max(profile[k-i],total)
        rows.append((p,h,m,tuple(profile)))
    assert len(rows)==942 and rows[-1][0]==10007 and rows[0][1]==16777213
    return rows
def build(rows,K=K):
    # Split intervals coarsely to avoid unnecessary breakpoints in the dynamic program.
    edges=[];r=0
    for p,h,m,u in reversed(rows):
        if not edges or (p>=5*edges[-1]//4 if p<=150000 else p>=2*edges[-1]) or p>=12000000 and p>=edges[-1]+900000:
            edges.append(p)
    prices={};mass=cum=0;v=450
    for p,h,m,u in rows:
        mass+=m
        cap=min(500*K*u[s]//(K-s) for s in range(K))
        v=min(v,(cap-cum)//mass)
        if p in edges:
            assert 0<=v<=450
            prices[p]=v
            cum+=v*mass;mass=0;v=450
    assert mass==0
    return {p:prices[p] for p in edges}
def parse(name):
    lines=Path(name).read_text().splitlines()
    assert lines[0]==f'K {K}'
    g=dict(tuple(map(int,line.split())) for line in lines[1:])
    assert list(g)==sorted(g) and len(g)+1==len(lines)
    assert min(g)==10007 and min(g.values())>=0 and max(g.values())<=450
    return g
def verify(rows,g):
    assert g==build(rows)
    assert len(g)>1
    print('rest',sha256(path.read_bytes()).hexdigest(),len(rows),len(g),K)
    slope=list(read(source))
    cum=n=mass=0;edges=list(g)
    for i,(p,h,m,u) in enumerate(rows):
        assert slope[i][:3]==(p,h,m)
        at=bisect_right(edges,p)-1
        assert at>=0 and bisect_right(edges,h)-1==at
        cum+=g[edges[at]]*m;mass+=m
        for s in range(17):
            assert (K-s)*cum<=500*K*u[s]
            n+=1
        if p in g:
            print(p,g[p],*(x*10**6//(2*mass) for x in u[:5]),cum*1000//mass)
    assert slope[len(rows)][1]<10007
    print('checked',n,'upper',mass,'extra x1000',cum,'PASS')
if __name__=='__main__':
    t=limits()
    if sys.argv[1]=='build':
        print('K',K)
        for i,h in build(t).items():print(i,h)
    else:
        assert sys.argv[1]=='check'
        verify(t,parse(sys.argv[2]))
