"""Independent exact arithmetic controls for Wave 288."""
import ast
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path
import re

root = Path(__file__).resolve().parent

def pell(e,m):
    def mul(A,B):
        a,b=A;c,d=B
        return ((a*c+250*b*d)%m,(a*d+b*c)%m)
    u,v=(1,0),(39480499%m,2496966%m)
    while e:
        if e%2:
            u=mul(u,v)
        v=mul(v,v)
        e//=2
    return u

def trace(e,m):
    return 2*pell(2*e,m)[0]%m

def W(z):
    return 100*z**4+36*z*z+5

def Fpoly(t):
    return t*t+356*t+49284

def divisors(x):
    small={d for d in range(1,isqrt(x)+1) if x%d==0}
    return small|{x//d for d in small}

def native():
    inp = (root/"sources"/"2387"/"frozen.inc").read_text()
    e,s=map(int,re.findall(r'"(\d+)"',inp))
    p,g,m,m0=181,600836544,5824975,44359425
    B=s//g
    assert gcd(e,s)==g and gcd(e//g,B)==1 and B%2 and B%m==B%m0==0
    assert B not in divisors(m)|divisors(m0)
    assert gcd(W(pell(e,10)[1]),10)==1
    assert W(pell(e,s)[1])%s and gcd(W(pell(e,s)[1]),s)==1
    assert Fpoly(trace(e,p*p))%p**2==10000*W(pell(e,p*p)[1])%p**2
    assert (trace(g,p),trace(13*g,p),trace(e,p))==(117,2,117)
    assert pell(26*g,p)==(1,0) and pell(2*g,p)!=(1,0)
    traces=[trace(j*g,p) for j in range(1,13)]
    assert [j for j,t in enumerate(traces,1) if Fpoly(t)%p==0]==[5,8]
    assert traces[:6]==[117,112,136,53,92,32]
    assert (e//g)%13==12 and s%13==0 and e//g%5!=0
    ee=e+6*(s//13)
    assert gcd(ee,s)==g and (ee//g)%13==5
    assert W(pell(ee,p**2)[1])%p**2==176*p
    D,D0=divisors(m),divisors(m0)
    assert (len(D),len(D0),len(D&D0),len(D|D0))==(12,36,6,42)
    assert D-D0=={13,65,325,232999,1164995,5824975}
    assert gcd(m,m0)==448075 and lcm(m,m0) not in D|D0
    assert pow(e//g,-1,m0)==800287
    assert 35041484*266156551-76275559*122274037==1
    assert -373*31250000+609*19140000==10000
    print("period-one controls",traces[:6],176*p,sorted(D-D0),len(D|D0),flush=True)

def literal(s,t,g,c,b,q):
    A=(g*s-b)**2+(g*t+c)**2
    B=(g*s+b)**2+(g*t-c)**2
    assert (B-A)%q==24%q
    return A%q,B%q

def analytic_margins():
    assert F(3,20)-F(11,100)-F(1,200)-F(3,87)==F(3,5800)
    assert F(3,20)-F(7,250)-F(3,25)==F(1,500)
    assert F(1,2)+F(2,5)-F(2,3)==F(7,30)>F(1,5)
    print("power margins",F(3,5800),F(1,500),"flat-top scale",F(7,30),flush=True)

def independent_roots():
    for p in (5,13,17,29,37):
        i=next(z for z in range(p) if z*z%p==p-1)
        events=Counter()
        for g,s,t in product((1,3),range(1,p),range(p)):
            n=6//g
            base=pow(s,-1,p)
            expected = [set(),set()]
            for c in range(p):
                b=(n+t*c)*base%p
                for j,u in enumerate(literal(s,t,g,c,b,p)):
                    if u==0:
                        expected[j].add(c)
            assert expected[0].isdisjoint(expected[1])
            # Solve the two factorizations before combining the c-roots.
            for row,sign in enumerate((1,-1)):
                seen=[]
                for eps in (-1,1):
                    L=(t+eps*i*s)%p
                    R=(sign*g*s*(s-eps*i*t)-n)%p
                    if L==0:
                        assert R==-n%p
                        events["pole"]+=1
                    else:
                        c=R*pow(L,-1,p)%p
                        seen.append(c)
                assert set(seen)==expected[row]
                if len(seen)!=len(set(seen)):
                    events["duplicate"]+=1
                    assert (g*g*(s*s+t*t)-sign*6)%p==0
                assert len(seen)-len(set(seen))<=1
        assert events["pole"]==8*(p-1) and events["duplicate"]>0
        # Negative scope controls: the phase inverse and active CRT disappear.
        assert gcd(3,108*p)>1 and gcd(p,108*p)>1
        print("complete graph audit",p,dict(events),flush=True)

def native_strip():
    source=ast.parse((root/"sources"/"2386"/"verify.py").read_text())
    values={}
    for line in source.body:
        if isinstance(line,ast.Assign) and isinstance(line.targets[0],ast.Name) and line.targets[0].id in ("k","rows","primes"):
            values[line.targets[0].id]=ast.literal_eval(line.value)
    k,rows,ps=values["k"],values["rows"],values["primes"]
    p,q=ps
    f=p*q
    r=108*f
    modulus=(108,p,q)
    for phase,u in rows:
        t_raw,rem=divmod(u*k**4-3,5)
        assert rem==0
        a,b0,c0 = u+t_raw,2*k**4,10+2*k**4
        g=gcd(a,t_raw)
        s,t,n=a//g,t_raw//g,6//g
        M=a*a+t_raw*t_raw
        m=(a-b0)**2+(t_raw+c0)**2
        assert m+24==(a+b0)**2+(t_raw-c0)**2 and m%216==phase
        assert s*b0-t*c0==n and gcd(s,t)==gcd(s,r)==1
        assert a%2==1 and t_raw%2==0
        assert ((3*M)//4)<min(a*a,t_raw*t_raw)*4
        R=F(m+12-M)-F(36,M)
        assert m**4<R**5<32*m**4
        sets=[]
        for q0 in modulus:
            gate=[]
            for c in range(q0):
                b=(n+t*c)*pow(s,-1,q0)%q0
                if q0==108:
                    valid = c%2==b%2==0 and (M+c*c+b*b-12)%216==phase
                else:
                    A,B=literal(s,t,g,c,b,q0)
                    valid=A*B%q0==0
                if valid:
                    gate.append(c)
            sets.append(gate)
        # Garner rather than product-of-idempotents CRT.
        def add(x,mod,second,q0):
            return x+mod*((second-x)*pow(mod,-1,q0)%q0)
        branches=set()
        for cs in product(*sets):
            c,mod=-n*pow(t,-1,s)%s,s
            for res,q0 in zip(cs,modulus):
                c=add(c,mod,res,q0)
                mod*=q0
            b,rem=divmod(n+t*c,s)
            assert rem==0 and c%2==b%2==0
            A,B=literal(s,t,g,c,b,216*f)
            assert A%216==phase and A*B%f==0
            for h in (-991,-101,-1,1,119):
                assert gcd(h,f)==1
                phase_crt=F(-h*n*pow(t*r,-1,s),s)
                phase_crt+=sum(F(h*res*pow((s*r)//q0,-1,q0),q0) for res,q0 in zip(cs,modulus))
                assert (F(h*c,s*r)-phase_crt).denominator==1
            branches.add(c)
        assert len(branches)==32
        # Exact local anomaly support using the physical top norm.
        hits=[j for j in range(5) if (g*g*(s*s+j*j))%5 in (0,1,4)]
        assert len(hits)<=6 and (s%5!=0 or hits)
        print("original strip phase",phase,"branches",len(branches),
              "auxiliary overlap",gcd(s,5),"auxiliary classes",hits,flush=True)

if __name__=="__main__":
    native()
    independent_roots()
    native_strip()
    analytic_margins()
