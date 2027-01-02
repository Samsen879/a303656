"""Here: python3 -I -B -S code/loosereal.py after the two axisflow.sh batches."""
import sys,hashlib
from pathlib import Path
from math import prod,ceil
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from axischeck import check,fac,phi,root,Q
def data():
    D={}
    for l,h in [(0,32),(32,256)]:
        f=f'axisflow_{l}_{h}'
        receipt=(root/(f+'.sha256')).read_text().split()[0]
        assert hashlib.sha256(Path(f'.work/{f}.gz').read_bytes()).hexdigest()==receipt
        D.update(check(l,h))
    return D
def test(D):
    assert sum(map(len,D.values()))==129164
    for a,g in [('5.5',21),('5.5',8),('3.1',4),('2.01',4)]:
        u,v=F(a).as_integer_ratio()
        cases=[];wins=0;total=0
        for j,L in D.items():
            A=Counter();B=Counter()
            for p,r,c,extra,lo,hi in L:
                arr=[1]
                for t,k in sorted(fac(r).items()):
                    if t**g>1<<j:break
                    arr=[d*t**s for d in arr for s in range(k+1) if (d*t**s)**u<=2**(v*j)]
                for d in arr:
                    A[d]+=hi;B[d]+=lo
            vals=[]
            for d,h in A.items():
                w=F(phi(d)*j*j,Q)
                b=F(11,10)**sum(t<=31 for t in fac(d))
                total+=b>1
                assert max(fac(d),default=1)<2**40
                t,y,l=w*h,w*h/b,w*B[d]/b
                cases.append((t,y,l,j,d))
                vals.append((y,d))
            r=max(vals)
            wins+=r[0]<max(w for w,y,l,k,d in cases if k==j)
        assert all(y<=1 or l>1 for t,y,l,j,d in cases)
        p=max(cases)
        q=max(cases,key=lambda row:row[1])
        print('result',a,g,len(cases),'changed',total,wins,'fail',
              sum(t>1 for t,y,l,j,d in cases),sum(y>1 for t,y,l,j,d in cases),
              'peak x1e8',p[3],p[4],ceil(p[0]*10**8),q[3],q[4],ceil(q[1]*10**8))
if __name__=='__main__':test(data())
