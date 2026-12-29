"""Here: python3 -I -B -S code/ringthree.py | cmp - code/receipts/ringthree.txt"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fk,divisors

def check():
    assert F(4,3)*F(1,8)*4==F(2,3)
    assert F(1,8)**2*F(3,4)==F(3,256)
    assert F(256,3)**4/F(1,3)**3==F(2**32,3)
    assert F(1,4)**4*F(3,4)==F(3,1024)
    assert F(2**32,3)*F(1024,3)==F(2**42,9)
    graphs=energies=nb=nv=nr=ns=cases=0
    for p,t in ((5,7),(5,11),(7,11),(7,13)):
        v=p*t
        units={i for i in range(v) if gcd(i,v)==1}
        for V in sorted({frozenset(pow(b,i,v) for i in range((p-1)*(t-1))) for b in units}|{frozenset(units)},key=lambda s:(len(s),sorted(s))):
            G=len(V)
            reps=sorted({min(r*x%v for x in V) for r in units})
            for w,f in product(reps,repeat=2):
                W={f*x%v for x in V}
                T={x for x in V if (x-w)%v in W};m=len(T)
                if not m:continue
                graphs+=1
                rho=F(m,G)
                adj={x:{y for y in V if (x-w*y)%v in W} for x in V}
                rhs={x:{x*z%v for z in T} for x in V}
                def r(x,z):return len(adj[x]&adj[z])
                rr={x:sum(F(1,r(x,z)) for z in T) for x in T}
                assert all(r(x,y)==len(rhs[x]&rhs[y]) for x in T for y in T)
                Y={x for x in T if 3*rho*rr[x]<=4}
                n=len(Y);assert 4*n>=m
                da=Counter((x-y)%v for x in Y for y in Y)
                db=Counter((x-y)%v for x in W for y in W)
                assert 3*rho*sum(F(c,db[a]) for a,c in da.items())<=4*n
                E=sum(u*u for u in da.values())
                sums=Counter((x+y)%v for x in Y for y in Y)
                L=[sum(sums[(x+u)%v] for x in Y) for u in Y]
                assert E==sum(L) and E*4*G*G>=3*rho*n**5
                assert 1024*max(L)>=3*rho**5*G*G
                energies+=1
                # All choices when there are at most four multipliers.
                if n<=4:samples=[sorted(Y)]
                else:
                    s=sorted(Y)
                    samples=[s[:4],s[-4:],s[::(n//4)][:4]]
                for Q in samples:
                    B={x for x in T if all(8*r(x,y)>=rho*rho*G for y in Q)}
                    nb+=1
                    assert 3*len(B)>=m
                    for y in Q:
                        C={y*z%v for z in Y}
                        reps={}
                        for x,z in product(sorted(B),sorted(C)):
                            reps.setdefault((z-w*x)%v,(x,z))
                        assert 3*len(reps)*rho**5<=256*G
                        nv+=1
                        for delta,(x,z) in (list(reps.items()) if n<=8 else list(reps.items())[:3]):
                            k=sum(r(z,i) for i in rhs[y]&rhs[x])
                            assert 256*k>=3*rho**5*G*G
                            nr+=1
                            if n<=6:
                                trip=[((z-w*u)%v,(i-w*u)%v,(i-w*x)%v) for i in rhs[x]&rhs[y] for u in adj[i]&adj[z]]
                                assert len(set(trip))==k and all((a-b+c)%v==delta for a,b,c in trip)
                                ns+=len(trip)
                    a,b,c,d=(Q*4)[:4]
                    H={(a*i-b*j)%v for i,j in product(Y,repeat=2)}
                    K={(c*i-d*j)%v for i,j in product(Y,repeat=2)}
                    S={(i+j)%v for i,j in product(H,K)}
                    price=prod(len({(y*z-w*x)%v for z in Y for x in B}) for y in (a,b,c,d))
                    assert len(S)*len(B)**3<=price
                    cases+=1
    print("graphs energies choices multipliers differences explicit-paths four-sets",graphs,energies,nb,nv,nr,ns,cases)
def overlap():
    cells=full=part=small=0
    tbl={}
    for p in fk.primes_upto(300):
        if p<7 or p%4!=3:continue
        h,g=fk.periods(p);tbl[p]=(h,g,lcm(h,g))
    for p,t in combinations(tbl,2):
        h,g,d=tbl[p];a,b,c=tbl[t]
        for e in divisors(gcd(d,c)):
            if e==1:continue
            X={(pow(9,i,p),pow(9,j,t)) for i in range(h) for j in range(a) if (i-j)%gcd(e,h,a)==0}
            Y={(pow(25,i,p),pow(25,j,t)) for i in range(g) for j in range(b) if (i-j)%gcd(e,g,b)==0}
            def line(pr,D):
                return {(x,y) for x,y in product(range(e),repeat=2) if pow(9,x*D//e,pr)==pow(25,y*D//e,pr)}
            deg=len(line(p,d)&line(t,c))
            assert len(X&Y)*d*c==deg*len(X)*len(Y)
            cells+=1;full+=int(X==Y);part+=int(1<deg<e);small+=int(deg==1)
    print('e>1 equal-groups proper-nontrivial-direction unit-only',cells,full,part,small)
if __name__=='__main__':
    check();overlap();print("PASS")
