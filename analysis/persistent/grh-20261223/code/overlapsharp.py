"""Here: python3 -I -B -S code/overlapsharp.py | cmp - code/receipts/overlapsharp.txt"""
from fractions import Fraction as F
from math import comb,prod,gcd,factorial
from itertools import product,combinations
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anglealgebra import pieces,I
from moments import divisors,logbounds

def constants():
    for a in (2**60,2**70,10**48):
        A,B=logbounds(a)
        assert a**3>10**16*B**8
        assert F(a,4)**40/factorial(40)>a**20
        assert 2*a**19>6*(8*a**4+2*a*a)
        assert 40*(a+B)<50*a and a>10**4*B**2
        assert (1-F(3,a*a))*(1-F(10,2*a))>F(169,200)
        # (2433), h=nu*n/(2a)-1, |h|<=2/a, the x coefficient of eta cancels.
        err=F(3,2)*B/(a*a)+F(3,a*a)+F(8,a*a)
        assert err<10*B/a**2
        assert (1+F(3,a*a))*(1-F(1,2*a)+F(3,a**3))<(1-F(1,8*a))**2
        assert a>3*(2*B+10)
    for b in range(1,100):
        # (2430) upon raising positive bases to the 100th power.
        l=100-b
        assert F(100,l)**l*F(b,100)**b*F(l,100)**(2*l)==F(b,100)**b*F(l,100)**l
        P=F(l,100+l);R=1-P
        assert P+R==1 and (100+l)*P==l
        assert 2*F(100+l,200)==F(100+l,100)
    print("constants 3 endpoints, 99 beta values PASS")

def triple():
    ps=(37,41,43,47,53,59)
    c=0
    for h in (1,2,3):
        w=[F(1+h,2),F(2+h,3),F(2+h,3)]
        weights={p:[2*u/p for u in w] for p in ps}
        Z=prod(1+sum(weights[p]) for p in ps)
        chk=0;direct=lift=0
        moments=[0]*3;seconds=[0]*3
        for assignment in product(range(4),repeat=len(ps)):
            val=prod((weights[p][z-1] if z else 1) for z,p in zip(assignment,ps))
            prob=val/Z
            chk+=prob
            ns=[assignment.count(i+1) for i in range(3)]
            for i in range(3):
                moments[i]+=prob*ns[i];seconds[i]+=prob*ns[i]**2
            if not min(ns):continue
            u,v,t=[prod(p for p,z in zip(ps,assignment) if z==i+1) for i in range(3)]
            assert gcd(u*v,u*t)==u
            direct+=I(u)*I(v)*I(t)/(u*v*t)
            lift+=val/prod(w[i]**ns[i] for i in range(3))
            c+=1
        assert chk==1 and direct==lift
        for i in range(3):
            p0=[u[i]/(1+sum(u)) for u in weights.values()]
            assert moments[i]==sum(p0) and seconds[i]-moments[i]**2==sum(x*(1-x) for x in p0)
    print("disjoint triples with positive counts",c,"PASS")

def mark():
    q=97;ps=(37,41,43,47,53)
    nmarks=nt=assignments=0
    for k,j in ((2,1),(3,1),(3,2)):
        J=comb(k,j)
        p=F(1,4*J)
        elems=[frozenset(a) for a in combinations(ps,k)]
        fs=[frozenset(a) for a in combinations(ps,j)]
        allsets={A:{a for a in fs if a<=A} for A in elems}
        assert all(len(x)==J for x in allsets.values())
        valid=[]
        alpha=F(j,k)
        assert J*alpha**j*(1-alpha)**(k-j)<=1
        for A,B in product(elems,repeat=2):
            if len(A&B)!=j:continue
            u=prod(A&B);a=prod(A);b=prod(B)
            assert sum(pieces(x)[0] for x in divisors(u))==u/I(u)
            assert I(a)*I(b)*u/(I(u)*a*b)==I(u)*I(a//u)*I(b//u)*u/(a*b)
            valid.append((A,B,A&B))
        mass=defaultdict(F)
        for mask in range(1<<len(fs)):
            f={u for i,u in enumerate(fs) if mask>>i&1}
            w=p**len(f)*(1-p)**(len(fs)-len(f))
            chosen={A:next(iter(t)) for A,v in allsets.items() if len(t:=v&f)==1}
            def slope(A,i,l):
                return 1 if l in chosen[A] else i
            for A,u in chosen.items():
                for i,t in combinations(range(1,5),2):
                    b=prod(l for l in A if slope(A,i,l)==slope(A,t,l))
                    assert b==prod(u)*gcd(prod(A-u),t-i)
                    assignments+=1
            for A,B,u in valid:
                if chosen.get(A)!=u or chosen.get(B)!=u: continue
                assert all(slope(A,i,l)==slope(B,t,l) for i,t,l in product(range(1,5),range(1,5),u))
                mass[A,B]+=w
            nmarks+=1
        assert len(mass)==len(valid)>0
        expected=p*(1-p)**(2*J-2)
        assert min(mass.values())==max(mass.values())==expected>=F(1,8*J)
        nt+=len(valid)
    print("common marking patterns, ordered triples, distinct slopes",nmarks,nt,assignments,"PASS")

if __name__=="__main__":
    constants();triple();mark();print("PASS")
