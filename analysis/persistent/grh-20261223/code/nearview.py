"""Here: python3 -I -B -S code/nearview.py 4096 | cmp - code/receipts/nearprice4096.txt"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from collections import defaultdict
from math import gcd,lcm,ceil
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagcheck import exact,charge,inflate,gamma16,root

def read(n,h):
    rows,peaks=exact(n)
    d=defaultdict(list)
    raw=(root/f'nearview{n}.txt').read_text().splitlines()
    assert len(raw)==40
    for i,x in enumerate(raw[:5*h]):
        a=list(map(int,x.split()))
        s,u,c,b,z,r,p,t,O,Y,V,W=a
        assert 0<=c<=120000000
        assert (s,u)==divmod(i,5)
        assert c==charge(rows,[s],range(5),n//512-2)['n']
        assert 0<=r<=b<=z<=p*b and 0<=t<=z and p<=4096**2
        assert z-b>=r and (r>0)==(p>1)
        assert O>=V>=0 and Y>=16*z and W==16*b
        assert t==0 or u>=3
        if u==0:assert z>=c>=b
        if u==2:assert p<=4
        if u>=3:assert b%2==z%2==r%2==t%2==0
        d[u].append(a[2:])
    for s in range(h):
        for u in (1,2):
            assert all(x<=y for x,y in zip(d[u][s],d[u-1][s]))
    return d
def direct(n,d):
    a=Path(f'.work/selplus_{n}_3_13.rows.csv')
    assert sha256(a.read_bytes()).hexdigest()==(root/f'selplus_{n}.txt').read_text().splitlines()[0].split()[-1]
    by=defaultdict(list)
    for z in a.read_text().splitlines():
        p,q,h,g=map(int,z.split(','))
        if p<=1<<41:continue
        D=lcm(h,g);r=D
        while r%q==0:r//=q
        by[D].append((p,q,h,g,r,gamma16(D,h,g)))
    I=lru_cache(None)(inflate)
    def t(p,e):
        _,_,h,g,_,_=p
        return lcm(h,g)//e//max(h//gcd(h,e),g//gcd(g,e))
    cnt=sum(map(len,by.values()))
    for k in range(5):
        out=[cnt]+[0]*9
        v=(1,1,1,3,5)[k]
        for D,gp in by.items():
            if k and D<1<<(40 if k==2 else 24):continue
            if D<(1<<24)*v**6 and k>=3:continue
            if D*v not in by:continue
            hp=by[D*v]
            if gp[0][1]!=hp[0][1]:continue
            c=len(gp)*len(hp)
            s=1+int(v>1)
            out[1]+=s;out[2]+=s*c;out[3]+=s*int(c>1);out[4]=max(out[4],c)
            for p in gp:
                for z in hp:
                    e=gcd(p[4],z[4])
                    fee=min(p[5]*t(z,e),z[5]*t(p,e),F(p[5]*z[5],16))
                    assert fee==int(fee)
                    fee=int(fee)
                    out[5]+=s*int(fee>min(p[5],z[5]))
                    K=F(4,3)*I(lcm(p[4],z[4]))*e/(D*D*v)
                    out[6]+=int(K*(1<<68))*s*fee;out[7]+=s*fee
            out[8]+=int(K*(1<<68))*s*16;out[9]+=s*16
        assert out==[sum(t) for t in zip(*d[k][:2])][:4]+[max(x[4] for x in d[k][:2])]+[sum(t) for t in zip(*d[k][:2])][5:]
    print('q<=31 exact D and e prices PASS',cnt,len(by))
def sums(h,d):
    print('class #labels ordered cells pairs repeated cells peak raised, price discount residual x1e18 lo hi')
    def down(x):return x*10**18>>72
    def up(x):return ceil(F(x*10**18,1<<72))
    for k in [(0,),(1,),(2,),(3,),(4,),(1,3,4)]:
        a=[x for i in k for x in d[i][:h]]
        _,b,z,r,p,t,O,Y,V,W=[sum(x) for x in zip(*a)]
        print(''.join(map(str,k)),sum(x[0] for x in d[0][:h]),b,z,r,max(x[4] for x in a),t,down(O),up(O+Y),down(V),up(V+W),down(O-V),up(O-V+Y-W))
        assert O>=V and Y>=W
        if k==(2,) and h==8:assert V*10000>9918*(O+Y)
        if k==(2,):print('first unit share down x1e9',V*10**9//(O+Y))
if __name__=='__main__':
    n=int(sys.argv[1]);assert n in (3072,4096)
    d=read(n,8)
    direct(n,d)
    sums(8,d)
