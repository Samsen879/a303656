"""Here: python3 -I -B -S code/logread.py | cmp - code/receipts/logread.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import up
from feeaudit import old,R
from logcaps import den,unit
def data(a,b,name='logcash'):
    head={};tab=defaultdict(dict)
    for row in (R/f'{name}_{a}_{b}_0.txt').read_text().splitlines():
        p=row.split()
        if p[0]=='window':
            j,n,r,z=map(int,p[1:])
            assert j not in head and 0<r<n
            head[j]=n,r,z;continue
        i,k,v,h,x,l,u,g,y,m,w,t=map(int,p)
        assert i==j and 0<=k<=(5*j-1)//12 and k not in tab[j] and 0<v<=h
        assert 0<x<=y and 0<u<w<=u+2*den*h and 0<g<t
        assert y-x<=h*(1<<(k+1))
        assert l%2 and m%2 and l.bit_length()==m.bit_length()==k+1
        assert g<=x*u and t<=y*w
        if k==0:
            assert (v,h,x,y,l,m)==(1,r,z,z+r,1,1)
            assert (u,g,w,t)==(2*den*x,2*den*x*x,2*den*y,2*den*y*y)
        tab[j][k]=(v,h,x,l,u,g,y,m,w,t)
    assert list(head)==list(tab)
    return head,tab
def log2():
    lo=2*sum(F(1,3**k*k) for k in range(1,71,2))
    hi=lo+F(9,4*71*3**71)
    assert F('.693')<lo<hi<F('.694')
    return lo,hi
def full(part,narrow):
    groups=[(0,32)]+([] if part else [(32,256)])
    oldprice=old()
    nsum=rsum=items=nd=0;amount=[]
    count={int(p[0]):int(p[1]) for p in map(str.split,(R/'ordmoment.txt').read_text().splitlines()) if p[0].isdigit()}
    print('j all rare dcount items dmax (S1 phiSmax first-fee Q Q*X^(1/3) phiSmax*V^3 S1*V^3) x1e10 lo,hi')
    for a,b in groups:
        H,T=data(a,b,'commoncash' if narrow else 'logcash')
        if narrow:
            head,rows=data(a,b)
            assert head==H
            for j,tab in T.items():
                for k,x in tab.items():
                    assert all(x[u]<=rows[j][k][u] for u in (0,1,2,4,5,6,8,9))
        for j,(n,r,z) in H.items():
            assert count.pop(j)==n and r==oldprice[j,1][0]
            nsum+=n;rsum+=r
            rows=list(T[j].values())
            d=sum(v[0] for v in rows);w=sum(v[1] for v in rows)
            items+=w;nd+=d
            out=[]
            for k,l in enumerate(log2()):
                W=(j*l)**3
                V=F(z+k*r,unit)
                p,q=max((v[2+4*k],-v[3+4*k]) for v in rows)
                f=F(p,unit)
                ac=F(5*sum(v[4+4*k] for v in rows),den*unit)
                Q=W*F(sum(v[5+4*k] for v in rows),den*unit**2)
                sc=up(j,3) if k else 1/up(-j,3)
                assert V<=f and Q>0 and f>0
                # Direct bound from true d=1 part of the fee sums and the grouped maxima.
                assert Q>=2*W*V*V and Q<=W*f*ac/5
                out.append([V,f,ac,Q,sc*Q,W*f,W*V])
                if k==0:loc=-q
                else:
                    assert -q==loc
                    assert oldprice[j,1][2]<=ac*(1<<64)
            lo,hi=out
            assert all(0<x<y for x,y in zip(lo,hi))
            amount.append((j,lo,hi))
            print(j,n,r,d,w,loc,*(y for x,z in zip(lo,hi) for y in (int(10**10*x),ceil(10**10*z))))
    print('totals',nsum,rsum,nd,items)
    for i in range(7):
        z,j=max((y[i],j) for j,x,y in amount)
        print('maximum',i,j,ceil(10**10*z))
    if not part:assert nsum==10575634156 and not count
    print('PASS',len(amount))
if __name__=='__main__':full('part' in sys.argv,'common' in sys.argv)
