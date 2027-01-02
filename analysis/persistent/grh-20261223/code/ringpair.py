"""Here: python3 -I -B -S code/ringpair.py | cmp - code/receipts/ringpair.txt"""
from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as F
from math import gcd,lcm
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fk,divisors

def counts():
    assert F(3,5)**3/9==F(3,125)
    assert F(2,3)-F(3,5)==F(1,15)
    assert 4*F(125,3)/F(2,3)==250
    c=225*250**6
    assert c<2**56 and 3*c<2**58
    assert F(1,110)*F(110,111)==F(1,111)
    print("constants PASS",c)

def graph():
    good=paths=coefficients=col=which=made=0
    for p,t in ((5,7),(5,11),(7,11),(7,13)):
        v=p*t
        units={x for x in range(1,v) if gcd(x,v)==1}
        for V in sorted({frozenset(pow(b,i,v) for i in range((p-1)*(t-1))) for b in units}|{frozenset(units)},key=lambda q:(len(q),sorted(q))):
            G=len(V);g=len({x%p for x in V});gp=len({x%t for x in V})
            assert sum(1 for x in V if gcd(x-1,v)!=1)==G//g+G//gp-1
            reps=sorted({min(r*x%v for x in V) for r in units})
            for w,f in product(reps,repeat=2):
                W={f*x%v for x in V}
                T={x for x in V if (x-w)%v in W};m=len(T)
                if not m: continue
                rho=F(m,G);good+=1
                assert m==sum((w*y+f)%v in V for y in V)
                adj={x:{y for y in V if (x-w*y)%v in W} for x in V}
                assert all(len(k)==m for k in adj.values())
                def r(x,z):return len(adj[x]&adj[z])
                rsum={x:sum(F(1,r(x,z)) for z in T) for x in T}
                assert sum(rsum.values())<=G
                A={x for x in T if rho*rsum[x]<=3}
                assert 3*len(A)>=2*m
                Y=set()
                for y in sorted(V):
                    I=T&{y*x%v for x in T}
                    if 5*G*len(I)<3*m*m: continue
                    Y.add(y);coefficients+=1
                    B={y*x%v for x in A}
                    # Exhaust small graphs, sample two endpoint pairs on larger ones.
                    ends=product(sorted(A),sorted(B)) if len(A)<=5 else [(min(A),max(B)),(max(A),min(B))]
                    for x,b in ends:
                        nr=sum(r(x,z)*r(b,z) for z in I)
                        assert 125*nr>=3*rho**8*G**3
                        paths+=1
                    assert 3*len({(x-b)%v for x in A for b in B})*rho**8<=125*G
                assert max(15*sum(a*y%v in A for y in Y) for a in T)>=m
                if len(T)>1: col+=1
                if len(T)>2 and len(T)<16:
                    a0=max(sorted(T),key=lambda a:sum(a*y%v in A for y in Y))
                    Z=A&{a0*y%v for y in Y}
                    D={(x-y)%v for x in Z for y in Z}
                    S={x*pow(y,-1,v)%v for x in D for y in D if gcd(y,v)==1}
                    if not S: assert len(Z)<=G//g+G//gp; continue
                    xi=next((x for x in sorted(S) if (x+1)%v not in S),None)
                    if xi is None:
                        xi=max(range(v),key=lambda b:len({(x+(b+1)*y)%v for x in Z for y in Z}))
                        made+=1
                    den=F(G,g)+F(G,gp)+F(m*m,v)
                    assert len({(x+(xi+1)*y)%v for x in Z for y in Z})*den>=len(Z)**2
                    which+=1
    print("graphs nontrivial coefficients paths pivot full",good,col,coefficients,paths,which,made)

def checked():
    pairs=rows=eunits=egood=tasks=nontrivial=multi=enumerated=0
    tables={}
    for p in fk.primes_upto(68):
        if p<7 or p%4!=3: continue
        h,g=fk.periods(p);d=lcm(h,g)
        X=[pow(9,x,p) for x in range(h)]
        Y=[pow(25,y,p) for y in range(g)]
        tables[p]=(h,g,d,X,Y)
    for p,t in combinations(tables,2):
        h,g,d,X,Y=tables[p];a,b,c,Z,W=tables[t]
        pairs+=1
        for e in divisors(gcd(d,c)):
            U=gcd(e,h,a);V=gcd(e,g,b)
            right=[(x,y) for i,x in enumerate(X) for j,y in enumerate(Z) if (i-j)%U==0]
            left=[(x,y) for i,x in enumerate(Y) for j,y in enumerate(W) if (i-j)%V==0]
            H=len(right);G=len(left)
            assert H==h*a//U and G==g*b//V
            counts=Counter(((x+z)%p,(y+w)%t) for x,y in right for z,w in left)
            assert sum(counts.values())==H*G
            # Compute actual Haar integral by independent conditional histograms.
            def table(e,P,d):
                h,g,_,X,Y=tables[P];A={}
                for i,j in product(range(d),repeat=2):
                    row=A.setdefault((i%e,j%e),Counter())
                    row[(X[i%h]+Y[j%g])%P]+=1
                return A
            A=table(e,p,d);B=table(e,t,c)
            freq=Counter()
            for ij,L in A.items():
                for x,m in L.items():
                    for y,n in B[ij].items():
                        freq[x,y]+=m*n
            assert (H*G)*e**2<=d*d*c*c
            assert all(freq[z]*H*G*e**2==v*d*d*c*c for z,v in counts.items())
            rows+=1
            eunits+=int(e>1)
            egood+=int(e>1 and h==g and a==b)
            multi+=int(H>lcm(h,a) or G>lcm(g,b))
            Lset=set(left)
            for x,y in product(range(1,p),range(1,t)):
                n=counts[x,y];tasks+=1
                assert n<=min(H,G)
                if n<=max(H//h+H//a,G//g+G//b):continue
                J=[(u,v) for u,v in right if ((x-u)%p,(y-v)%t) in Lset]
                assert len(J)==n
                degen=sum(i*i for i in Counter(z for z,r in J).values())+sum(i*i for i in Counter(r for z,r in J).values())-n
                assert 0<=degen<=n*(H//h+H//a-1)
                if e>1 or (x==1 and y==1):
                    byratio=Counter((u*pow(z,-1,p)%p,v*pow(w,-1,t)%t) for u,v in J for z,w in J)
                    assert sum(r for (i,j),r in byratio.items() if i==1 or j==1)==degen
                    assert max(byratio.values())<=G
                    enumerated+=1
                nontrivial+=1
    print("actual pairs cells e>1 full-axes independent-lifts targets rich all-ratios",pairs,rows,eunits,egood,multi,tasks,nontrivial,enumerated)

if __name__=="__main__":
    counts();graph();checked();print("PASS")
