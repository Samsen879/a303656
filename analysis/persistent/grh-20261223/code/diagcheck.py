"""Here: python3 -I -B -S code/diagcheck.py 3072 | cmp - code/receipts/diag3072.txt"""
import sys,csv
from fractions import Fraction as F
from math import lcm,prod,ceil,isqrt
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import inflate,root,S,cuts,fk
from needle import gamma16

def entry(p):
    assert fk.is_inert(p)
    q=fk.top_prime(p)
    h,g=fk.periods(p)
    D=lcm(h,g)
    r=D
    while r%q==0:r//=q
    Q=D//r
    v=inflate(r)/(D*Q)
    G=gamma16(D,h,g)
    return q,h,g,D,(p//2)//D,v,G

def exact(n):
    rows=defaultdict(Counter)
    peaks={}
    for a,b in zip([1024,3072,4096],[3072,4096,4608]):
        if n<b:break
        with open(root/f'diagcheck_{a}_{b}_0_8.txt') as f:
            for s in range(8):
                for j in range(a//512-2,b//512-2):
                    for c in range(5):
                        x,y,z,t,k,u,v,w,fmax,p,q,h,g,G=map(int,next(f).split())
                        assert (x,y,z)==(s,j,c)
                        assert t>=k>=0 and u>=v>=t and u>=w>=k and u-w>=t-k
                        assert u>=fmax and u<=t*fmax and w<=k*fmax
                        if k==0:assert w==0 and u==v
                        assert bool(t)==bool(p)==bool(q)==bool(h)==bool(g)==bool(G)==bool(fmax)
                        if p:
                            q1,h1,g1,d,C,v1,G1=entry(p)
                            assert (q1,p//2//h1,p//2//g1,G1)==(q,h,g,G)
                            assert cuts[s]<=q<cuts[s+1] and d>300001 and p>>40==j+2
                            assert sum(C>i for i in (1,31,511,4095))==c
                            assert fmax==int(S*v1*F(G,16)**2)+1
                            peaks[s,j,c]=fmax,p
                        rows[s,j,c].update(n=t,k=k,up=u,unit=v,plus=w)
            assert next(f,None)==None
    return rows,peaks

def norm3():
    # Outward rational grid for l^(-153/200). Tighten the product at each step.
    T=2**80
    def dwn(t):return F(int(t*T),T)
    def up(t):return F(ceil(t*T),T)
    def bracket(q,a,b):
        t=T**b
        x=q**a
        # Newton inversion from above, then exact check.
        r=1<<((t.bit_length()-x.bit_length())//b+1)
        while True:
            z=((b-1)*r+t//(x*r**(b-1)))//b
            if z>=r:break
            r=z
        assert x*r**b<=t<x*(r+1)**b
        return F(r,T),F(r+1,T)
    lo=hi=F(1)
    L=H=F(0)
    for q in range(3,998,2):
        if not fk.is_prime(q):continue
        l,h=bracket(q,153,200)
        if q>=101:
            L+=dwn(lo*l/(q-l))
            H+=up(hi*h/(q-h))
        lo=dwn(lo*(1+inflate(q)*l/(1-l)))
        hi=up(hi*(1+inflate(q)*h/(1-h)))
    p=2353433795591
    q,h,g,D,C,v,G=entry(p)
    assert (q,h,g,D,C,G)==(331,803035,7326685,61932468305,19,16*487)
    a=v*487**2
    t,u=bracket(D,47,200)
    P0=v/(4*u*H)
    P1=v/(4*t*L)
    n=10080000
    print('key p q h g D C G v a',p,q,h,g,D,C,G//16,v,a)
    def show(tag,l,h,m):
        assert 0<l<h and int(l*m)+2>=ceil(h*m)
        print(tag,'scale',m,int(l*m),ceil(h*m))
    show('Z',L,H,10**17)
    show('P',P0,P1,10**25)
    show('nP',n*P0,n*P1,10**18)
    return a,P1,n

def charge(E,s,c,m):
    a=Counter()
    for k in s:
        for j in range(m):
            for z in c:
                a.update(E[k,j,z])
    return a
def main(n):
    assert n in (3072,4096,4608)
    rows,peaks=exact(n)
    m=n//512-2
    groups=[(0,1),(2,),(3,4,5,6,7)]
    print('checked extrema',len(peaks))
    for k,s in enumerate(groups,1):
        f=(F(4,3) if k==1 else F(1))/S
        for c in range(5):
            a=charge(rows,s,[c],m)
            x,p=max((peaks.get((r,j,c),(0,0)) for r in s for j in range(m)))
            print('row',k,c,a['n'],a['k'],*(ceil(f*a[r]*10**15) for r in ('up','unit','plus')),ceil(x*f*10**15),p)
    if n<=4096:
        seen=set()
        for s in range(8):
            a=charge(rows,[s],range(5),m)
            den=(F(4,3) if s<=1 else F(1))/S
            b=charge(rows,[s],range(4),m)
            E=list(sorted(root.glob(f'rangesquare_{n}_{s}_*.csv')))
            vals=Counter()
            for path in E:
                for row in csv.reader(path.open()):
                    if row[0]!='group':continue
                    j,t,w,k,h,c,d,e=map(int,row[1:])
                    vals.update(n=t,k=k,h=h,u=d,v=d-e)
            assert (a['n'],a['k'],a['n']-b['n'])==(vals['n'],vals['k'],vals['h']) and E
            for z,key in [(a,'u'),(b,'v')]:
                # remove the common kappa. Simultaneous enclosure with grouped weights.
                y=F(vals[key],S*(1<<20))
                assert y>=z['up']-z['n'] and y<=z['up']*(1+F(1,1<<22))**2
            seen.add(s)
        print('square comparison',len(seen),'PASS')
    for cut in (range(5),range(4)):
        t=Counter()
        for k,s in enumerate(groups,1):
            f=(F(4,3) if k==1 else F(1))/S
            a=charge(rows,s,cut,m)
            t.update({'n':a['n'],'k':a['k'],'lo':(a['up']-a['n'])*f,'up':a['up']*f,
                      'unit':a['unit']*f,'extra':(a['up']-a['unit'])*f})
        print('total',len(cut),t['n'],t['k'],int(t['lo']*10**15),*(ceil(t[x]*10**15) for x in ('up','unit','extra')))
    a,P,nr=norm3()
    mu=t['up']
    assert a>mu*P and P<1
    se2=(a-mu*P)**2/(nr*P)
    print('SE lower, units 1e-15',isqrt(int(se2*10**30)))
    assert se2>F(643,10**8)**2
if __name__=='__main__':main(int(sys.argv[1]))
