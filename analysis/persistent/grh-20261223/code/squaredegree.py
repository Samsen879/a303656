"""Here: python3 -I -B -S code/squaredegree.py | cmp - code/receipts/squaredegree.txt"""
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import combinations
from math import prod,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftpower import fk,ds

def check():
    B=2**2048; loss=F(1,10**7)
    assert 200+(2**1900*7+16)*2050+1000<B*loss
    assert F(4,3)*25*4*2<2**11 and 6*6*2<F(69,100)**2*16**2
    assert F(".000001096261885")+F(2,2**34)+F(2,2**40)+F(1,2**42)<F(".0000011")
    ell=240
    assert 4*30*(108+2**ell+2*4**ell)<B and 1600*30**2<B
    assert (124+22*2048)*18<B
    assert F(4,5)+F(1,30)==F(5,6) and F(16,21)+F(1,30)<F(4,5)
    small=F(".000001")
    for t,u,m,v,c,r in [
        (3,F(1,5),"0.086","0.090","0.532","0.198"),
        (4,F(".199"),"0.007","0.088","0.534","0.204"),
        (21,F(1,6),"0.006","0.0193","0.569","0.415")]:
        w=u+loss
        T=w/1900+loss;Z=7*T+loss
        S=Z+F(19,6)*w-F(1,2);f=(1-w)/2
        L=w-2*S/3;H=f-S;G=2*S/3+3*T
        A=F(3,4)-F(13,12)*w-Z/2
        P=F(3,2)-F(13,2)*w-2*Z
        b=f-(1+F(2*(t-1),3))*S-2*(t-1)*T
        assert min(b-F(m),F(v)-G,A-F(c),P-F(r),
            w-F(3,4)*S-G,L-F(3,4)*S-T-F(".009"),L-F(".110"),H-F(".265"),F(".068")-S/2)>small
        print("t, floor(A,H,L,P,b) and ceil(G) exponents x1e6",t,
              *[int(i*10**6) for i in (A,H,L,P,b)],-(-G*10**6//1))
    print("constants PASS")

def peel(Z,dl,dr):
    L=set();H=set();z=set(Z)
    while z:
        low=Counter((q,x,x//gcd(x,y)) for q,x,y in z)
        hi=Counter((x,y) for q,x,y in z)
        for q,x,y in sorted(z):
            if low[q,x,x//gcd(x,y)]<=dl:
                a={t for t in z if t[0]==q and t[1]==x and gcd(x,t[2])==gcd(x,y)};L|=a;z-=a;break
            if hi[x,y]<=dr:
                a={t for t in z if t[1:]==(x,y)};H|=a;z-=a;break
        else:break
    assert L|H|z==Z and len(L)+len(H)+len(z)==len(Z)
    assert max(Counter((q,x,x//gcd(x,y)) for q,x,y in L).values(),default=0)<=dl
    assert max(Counter(t[1:] for t in H).values(),default=0)<=dr
    if z:assert min(low.values())>dl and min(hi.values())>dr
    return [len(L),len(H),len(z)]

def real():
    groups=defaultdict(set);n=full=gone=0;orig=0;near=0;proj=0
    N=2000000
    for p in fk.primes_upto(N):
        if p<=5 or p%4!=3:continue
        h,g=fk.periods(p);D=lcm(h,g);q=max(fk.factorize(D))
        if fk.factorize(D)[q]!=2:continue
        orig+=1
        r=D//(q*q)
        if r>q*q:continue
        if min(h%q,g%q)==0 and max(h%q,g%q)>0:gone+=1;continue
        if h%(q*q)==g%(q*q)==0:full+=1;continue
        a,b=(h,g) if h%(q*q)==0 else (g,h)
        x,y=a//(q*q),b//q
        assert gcd(q,x*y)==1 and lcm(x,y)==r
        w=gcd(x,y);xi=x//w;z=y//w;k=xi*z
        assert r==w*k and gcd(h,g)==q*w
        assert k*q==D//gcd(h,g) and xi==r//y and z==r//x
        for d in ds(r):
            assert d%gcd(w,d)==0 and k%(d//gcd(w,d))==0
            assert q**3*(q*k)**2>=D and q**6*(q*k)**4>=D**2*k**3
            proj+=1
        groups[(D.bit_length(),r.bit_length(),k.bit_length(),x.bit_length(), a==h)].add((q,x,y))
        n+=1;near+=q**2>=r**4
    cuts=[peel(z,1,1) for z in groups.values()]
    print("actual q^2, Q>=r full/gone/minus-one, of last Q>=D^.8, projections",orig,full,gone,n,near,proj)
    print("graphs, cut left/right/leftover",len(groups),*map(sum,zip(*cuts)))

def dynamic():
    from random import Random
    rand=Random(2102)
    stats=Counter()
    for t in (3,4,5):
        for case in range(40):
            a=[11,13,15,17,19,21,23,25,27,29]
            b=list(range(14));E={(q,z) for q in b for z in a if rand.randrange(10)<3+case%6}
            L=2*(t-2);H=1;threshold=2+(case%4)
            charges=Counter();deleted=0
            # Unit test of the last deletion rule only, without the arithmetic
            # size assumptions. Check the cumulative per-tuple account directly.
            while E:
                v=defaultdict(set);u=defaultdict(set)
                for q,z in E:v[z].add(q);u[q].add(z)
                for q,z in sorted(E):
                    if len(u[q])<=L:
                        E.difference_update((q,w) for w in u[q]);stats['l']+=len(u[q]);break
                    if len(v[z])<=H:
                        E.difference_update((p,z) for p in v[z]);stats['r']+=len(v[z]);break
                    # Enumerate unordered completions in this test
                    candidates=[(z,)+o for o in combinations(sorted(u[q]-{z}),t-1)
                                if all(gcd(a,b)<=4 for a,b in combinations((z,)+o,2))]
                    if not candidates:
                        E.remove((q,z));stats['empty']+=1;break
                    dense=False
                    for T in candidates:
                        if len(set.intersection(*(v[s] for s in T)))>threshold:
                            dense=True;break
                    if not dense:
                        charges.update(candidates)
                        deleted+=len(candidates)
                        E.remove((q,z));stats['edge']+=1;break
                else:break
            assert deleted==sum(charges.values()) and max(charges.values(),default=0)<=threshold
            stats['charges']+=deleted
            stats['remaining']+=len(E)
    assert all(stats[k]>0 for k in ('edge','l','r','remaining'))
    print("dynamic tests left/right/no tuple/light tuple deletions, charges, remaining",
           *(stats[k] for k in ('l','r','empty','edge','charges','remaining')))

def design():
    # Synthetic graph with a fully shared 21-set and duplicated prime factors.
    A=[p for p in fk.primes_upto(255) if p>=128 and p!=131][:21]
    assert len(A)==21
    Q=[p for p in fk.primes_upto(557) if p>257]
    Z={(q,1,y) for q in Q for y in A}
    Z.update((Q[0],x,y) for x,y in ((1,135),(3,45),(7,21)))
    Z.update((q,1,135) for q in (563,569))
    L,H,R=peel(Z,2,2);assert R==len(A)*len(Q)
    for t in (3,4,21):
        good=0
        for C in combinations(A,t):
            if all(gcd(x,y)<=10 for x,y in combinations(C,2)):
                assert sum(all((q,1,y) in Z for y in C) for q in Q)==len(Q)
                good+=1
        print("test graph t, good subsets, common q, peeled L/H",t,good,len(Q),L,H)
    for R in (8,21,96,181,250):
        for r in range(R,2*R):
            for G in (2,9,30):
                ct=sum(gcd(t,r)>G for t in range(R,2*R))
                assert ct*G<=2*R*len(ds(r))
    print('PASS')
if __name__=='__main__':check();real();dynamic();design()
