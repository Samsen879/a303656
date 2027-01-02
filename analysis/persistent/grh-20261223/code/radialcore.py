"""Here: python3 -I -B -S code/radialcore.py | cmp - code/receipts/radialcore.txt"""
from collections import defaultdict,Counter
from functools import cache
from itertools import combinations_with_replacement
from math import lcm,gcd,prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import both,fac,invI,logs,active,fk,ds,psi
from radialgrid import price,hi,proj
@cache
def ker(e,c):
    assert e%c==0 and e>1
    x=F()
    for d in ds(e):
        f=e//d
        if f==1 or gcd(f,d)>1:continue
        x+=both(d)[0]*both(f)[1]*prod(int(c%(l**j)==0)-F(1,psi(l**j)) for l,j in fac(f).items())
    y=price(e)-both(e)[0]
    assert abs(x)<=y and (c!=e or x==y)
    return x,y*int(c==e),y
def check():
    proj()
    x,y,z=ker(15,1)
    assert x==F(1,32) and y==0 and z>0
    print('cross coefficient of e=15,c=1 in X and Y',x,y,'PASS')
    groups=defaultdict(list)
    rows=Counter()
    for p in fk.inert_primes(257,30000):
        M=(p-1)//2;q=fk.top_prime(p)
        if q<7 or q>97 or max(fac(M))!=q:continue
        h,g=fk.periods(p);D=lcm(h,g);r=D
        while r%q==0:r//=q
        a,b=logs(p,D)
        rows['labels']+=1;rows['C>1']+=D!=M
        for s in (1,2,3):
            if active(s,M):groups[q,s].append((M,r,a,b,F(1,M)/invI(r)))
    # Shrunk thresholds for a check of the actual cuts and both full kernels.
    cfg=[(19,1,16,32,8192,1),(31,3,64,16,16384,3),(67,5,128,64,4096,5),(97,3,256,32,8192,7)]
    sums=defaultdict(Counter)
    for (q,s),parts in groups.items():
        for P,T in combinations_with_replacement(parts,2):
            M,r,a,b,w=P;N,t,h,k,v=T
            u=M;l=N
            while u%q==0:u//=q
            while l%q==0:l//=q
            big=max(u,l)//gcd(u,l)
            m=gcd(r,t);c=gcd(a*k-b*h,m)
            pay=w*v*(1+(M!=N))
            A=c*invI(m)*prod(1+F(2,j)for j in fac(m) if j>31 and c%j)
            rows['pairs with self']+=1
            tx=ty=0
            for e in ds(m)[1:]:
                x,y,z=ker(e,gcd(e,c));tx+=x;ty+=y
                rows['contact pairs']+=1
                for spec in cfg:
                    Q,Z,H,B,J,K=spec
                    d=sums[s,spec]
                    d['total']+=pay*x
                    if q>Q:d['top']+=pay*z;continue
                    if e>=H:d['H']+=pay*z;continue
                    if e<=Z:d['small']+=pay*z;continue
                    large1=M>=q*e*B;large2=N>=q*e*B
                    if large1 and large2:d['T']+=pay*z
                    if min(M,N)>=J:d['J']+=pay*z
                    if large1 or large2 or max(M,N)>=J:continue
                    d['x']+=pay*x;d['y']+=pay*y
                    if big>K:d['far']+=pay*y
            assert tx==A-sum(both(e)[0]for e in ds(m)) and ty>=tx
            for spec in cfg:
                if big<=spec[-1]:sums[s,spec]['near']+=pay*m*invI(m)
    for d in sums.values():
        assert 0<=d['y']<=d['far']+d['near'] and d['x']>=0
        small=d['top']+d['H']+d['small']
        upper=small+(hi(min(d['x'],d['y']))+hi(d['T'])+hi(d['J']))**2
        assert 0<=d['total']<=upper
    for k in ['top','H','J','T','x','y','far','near','small']:
        assert sum(d[k]for d in sums.values())>0,k
    print('restricted sums',sorted(rows.items()),len(sums),'PASS')
if __name__=='__main__':check()
