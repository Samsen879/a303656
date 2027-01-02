"""Here: python3 -I -B -S code/powerboxes.py | cmp - code/receipts/powerboxes.txt"""
from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_right
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roughorder import fk,ln,B,lh,up,lnscaledhi,cbrt,C
from complement import loglo,loghi,ehi

def constants():
    assert F('2.7')**17>4*1200*42**2
    assert F('.12')*144>17 and F('.08')*12*96>17
    assert 1+loghi(F('6.5'))<F('2.88')
    assert 1+loghi(F('7.6'))<F('3.03')
    assert loglo(F('1.1'))>F('.095')
    assert 1+(F('1.125')+loghi(4)/loglo(96))/F('.095')<24
    assert 1+loghi(96)+42+4*loghi(96)<96
    assert loghi(4)<F('1.387')
    assert 167*loghi(3)/32<6
    u=F('13.8')
    assert loglo(2)*20>u
    assert (1+F('1.5')/u)*(1+2*ehi(-u))+F(1,8)+10*u*u*ehi(-2*u)<F('1.24')
    assert F('1.44')*(1+F('1.5')/u)*(1+1/u)/4<1
    assert F('1.387')+F('2.88')+F('1.5')+F('1.24')+4/u+F('1.5')*(F('4.267')-loglo(u))/u<F('7.5')
    assert F('.02')+F('1.44')*(1+(F('7.5')-loglo(u))/u)+4*u*ehi(-u)<F('1.98')
    assert loghi(720*u)+40+4*u<10*u and 10*u*ehi(-u)<F('.01')
    assert 21**3*F('1.44')**2*ehi(-u)<F('.30')**3
    u=F(48)
    assert 1+F(1,8)+(F('7.5')-loglo(u))/u<F('1.25')
    assert 2/(1-ehi(F('-8.5')))<F('2.01')
    assert (1+F('1.5')/u)*F('2.01')<F('2.08')
    assert F('.75')+(12+F('2.08')*loghi(1+F('2.52')*u))/u+4*u*ehi(-u)<F('1.22')
    assert (1+F('1.5')/u)*(1+2*ehi(-u))+10*u*u*ehi(-2*u)<F('1.04')
    assert F('2.08')*(1+1/u)/4<1
    assert F('4.417')+F('1.5')+F('1.04')+F('1.5')*(F(1,8)+(F('4.417')+1/u-loglo(u))/u)+5/u<F('7.30')
    assert 4*u*u*ehi(-u)<F('.01')
    assert 10*u*u*ehi(-u)<F('.05')
    assert u*u*ehi(-u)<1
    assert F(6,2**44)+F(1,2**55)+F(1,2**79)+F(1,2**48)+F(1,2**54)<F('.000000000000650')
    print("two boxes, parameter rounding, prime estimates, total PASS")

def windows():
    table=[(96,18),(128,33),(192,53),(256,66),(512,87),(1024,102),
           (2048,114),(4096,123),(8192,130),(16384,135),(65536,144),(2**20,0)]
    pset=[];A=[0];V=[0];Z=[0]
    for p in fk.primes_upto(2**20*144//100)[1:]:
        pset.append(p);c=16 if p<=31 else 36
        lo,hi=ln(p)
        A.append(A[-1]+lh(c)-ln(9)[0]-ln(lo)[0]+64*C)
        V.append(V[-1]+up(9*hi,c))
        x=up(B*(1<<16)*c,9*(cbrt(p)-(1<<16)))
        Z.append(Z[-1]+lnscaledhi(B+x))
    print("odd primes",len(pset))
    print("s endpoints; kappa*100; groups; log slack*1000 rounded down (zero, nonzero)")
    for (a,k),(b,_) in zip(table,table[1:]):
        m=a;groups=0;s0=s1=2**21*B
        while m<b:
            n=min(b-1,m+m//200)
            L=lh(n);j=bisect_right(pset,k*n//100)
            R=up(n*n*B**2,8*ln(m)[0]);r=up(n*B,50)
            T=(n+2)*j*B+R+lnscaledhi(B+R)+42*B+4*L
            J=r+3*lnscaledhi(B+r)+up(T,m)+j*L+A[j]+up(V[j],m)+up(288*j*B,100)
            v0=lnscaledhi(720*L)+up(J,2)
            v1=lh(32)+4*lh(1+n)+Z[j]+up((2*m+3)*r,3*m)
            goal=(m-40)*B-4*L
            assert max(v0,v1)<goal,(a,m,n,goal-v0,goal-v1)
            s0=min(s0,goal-v0);s1=min(s1,goal-v1)
            m=n+1;groups+=1
        print(a,b-1,k,groups,s0*1000//B,s1*1000//B)
def groups():
    from collections import Counter,defaultdict
    from math import lcm,gcd,prod
    ps=fk.inert_primes(7,2**17)
    rows=Counter(lcm(*fk.periods(p)) for p in ps)
    powers={D:fk.factorize(D) for D in rows}
    tests=total=multi=0
    for k in (5,6):
        for z in (7,17,43):
            Y=fk.primes_upto(z)[1:];N=len(Y)
            P=defaultdict(list)
            for D,c in rows.items():
                V=prod(p**v for p,v in powers[D].items() if p>z)
                a=ln(D)[0]//B
                if a==0:continue
                key=tuple((k*N*powers[D].get(p,0)*ln(p)[0])//(a*B) for p in Y)
                P[a,key].append((D//V,V,D,c))
            for (a,key),items in P.items():
                tests+=1
                L=gcd(*(u for u,_,_,_ in items))
                R=[D//L for _,_,D,_ in items]
                assert len(R)==len(set(R))
                assert sum(x*x for x in R)<=max(R)**3
                for H,V,D,c in items:
                    assert V*(H//L)*L==D and H%L==0
                    assert k*lh(H//L)<a*B
                    total+=c
                    if len(items)>1:multi+=c
    print("sample primes, groups, labels incl repetitions, of which in multi-order groups",
          len(ps),tests,total,multi)
if __name__=="__main__":constants();groups();windows()
