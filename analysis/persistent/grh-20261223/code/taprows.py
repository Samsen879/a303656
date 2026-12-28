"""Here: python3 -I -B -S code/taprows.py code/receipts/anchor_0_226_256.rows
Only read .rows tables verified by counttap.py audit.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import ceil
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stoprows import inputs,base,G,Z
from gapcost import New,S,top
from charged import mass,inv,out
from counttap import real
def load(paths):
    seen=set()
    for path in paths:
        for line in Path(path).read_text().splitlines():
            v,L,B,j,x,y=line.split()
            assert v=='row'
            L,B,j,x,y=map(int,(L,B,j,x,y))
            assert 20<=L<56 and 18<=B<=48 and 226<=j<288 and 0<y<=x<=2*y
            assert (L,B,j) not in seen
            seen.add((L,B,j))
            yield (L,B,j),(x,y)
def one(L,B,j,x,y,old,weighted=None):
    # Same normalisation as liftprice.History.row. Compute both rows first.
    l=real(j,L)
    h=l+30
    a,b=mass(l,h)
    if not a:return 0,0
    p,q=old.bounds(j,l,h,B)
    m,n=old.base.bounds(j,l,h,B)
    assert m>=p and n>=q and m<=2*n and m>=n
    def rate(v,w,r):
        f=a*w+b*(v-w)
        if j<288:
            ratio=515*inv(l)
            assert 0<ratio<1000*S
            f=top(f*(1000*S-ratio)+a*r*ratio,1000*S)
        return top(f*1845500*out,j*693147*S*S)
    a0=rate(p,q,m)
    assert a0==old.row(j,l,h,B)
    a1=rate(min(x,p),min(y,q),min(m,x))
    if weighted is not None:
        r,s=weighted
        assert h<=17*G and 0<=b<=a and j<288
        assert (b==0)==(r==0) and (b==a)==(s==0)
        f=min(b*min(p,x),r)+min((a-b)*min(q,y),s)
        ratio=515*inv(l)
        f=top(f*(1000*S-ratio)+a*min(m,x)*ratio,1000*S)
        r1=top(f*1845500*out,j*693147*S*S)
        assert r1<=a1
        a1=r1
    assert a1<=a0
    return a0,a1
def make(paths,weighted=False):
    seen={}
    if weighted:
        for path in paths:
            for row in Path(path).with_suffix('.third').read_text().splitlines():
                v,*t=row.split()
                assert v=='third'
                L,B,j,x,y=map(int,t)
                assert x>=0 and y>=0 and (L,B,j) not in seen
                seen[L,B,j]=x,y
    r=New()
    s=t=n=0
    for (L,B,j),(x,y) in load(paths):
        a,b=one(L,B,j,x,y,r,seen.pop((L,B,j)) if weighted else None)
        print('gain',L,B,j,a,b,a-b)
        s+=a;t+=b;n+=int(a>b)
    assert not seen
    print('old new improved',s,t,n)
@cache
def improvements(files):
    seen=set();data=[]
    for name in files:
        s=t=n=0
        for row in (base/(name+'.txt')).read_text().splitlines():
            if row.startswith('gain '):
                l,b,j,a,c,d=map(int,row.split()[1:])
                assert 0<=d==a-c<=a and (l,b,j) not in seen
                seen.add((l,b,j))
                s+=a;t+=c;n+=int(a>c)
                data.append((l,b,j,d))
            else:assert row==f'old new improved {s} {t} {n}'
    return data
@cache
def better(J,end,files):
    assert end>=288
    Y,B,R,m,late=inputs(J,end)
    P=[v[:] for v in R]
    for l,b,j,d in improvements(files):
        if not J<=j<end:continue
        # L is stored at J=256. The printed plan coordinates, unlike
        # the row positions, shift by (J-256)/10.
        assert 20<=l<56 and (256-J)%10==0
        row=l-20
        assert (Y[row]*G//4+(j-J)*(G//m),Y[row+1]*G//4+(j-J)*(G//m))==(real(j,l),real(j,l)+G//4)
        r=P[row]
        i=B.index(b)
        r[i]-=d
        assert r[i]>=0
    return Y,B,P,m,late
if __name__=='__main__':
    if sys.argv[1]=='both':make(sys.argv[2:],True)
    else:make(sys.argv[1:])
