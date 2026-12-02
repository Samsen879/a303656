"""Check the pair coefficient by finite fibers and reconstruct the exact window budgets."""
from fractions import Fraction as F
from itertools import product
from math import ceil,gcd,isqrt,prod
from pathlib import Path
from re import findall
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'sources/2847'))
import ledger
from frozen_input import frozen_score

def divisors(n):
    return [j for j in range(1,n+1) if n%j==0]

def tau(n):
    return len(divisors(n))

def valuation(n,p):
    e=0
    while n%p==0:
        e+=1
        n//=p
    return e

def inverse(a,b,c,d,p,odd):
    if odd:
        return tuple(z*pow(2,-1,p)%p for z in (a+b+d-c,a-b+d+c,-a-b+d-c,-a+b+d+c))
    return (a+d)%p,(b-c)%p,(d-a)%p,(-b-c)%p

def local_direct(p,s,t,j,odd):
    gap=t-s
    J=gap//(2 if odd else 4)
    e=valuation(J,p)
    result=F()
    for i in range(e+1):
        power=p**i
        for (a,b),(c,d) in product(product(range(p),repeat=2),repeat=2):
            if (a,b)==(0,0) or (a*d-b*c-J//power)%p:
                continue
            x,y,z,w=inverse(power*a,power*b,c,d,p,odd)
            if (x*x+y*y+s-j)%p==0 and (z*z+w*w+t-j)%p==0:
                result+=F(1,power)
    return result/(p*(p*p-1))

def v2_weight(v,r):
    def odd_modulus(k):
        return (F(1,8) if k==0 else F(1,16) if k==1 else
                F(1,16)+F(3,32)*sum(F(1,2**i) for i in range(k-1)))
    if v==1:
        return F(r in (0,2),32)
    f0,f1,f2=(odd_modulus(v-i)/2**i for i in range(3))
    return (f2,f0-f1,f1-f2,F())[r]

def coefficient_controls():
    cases=0
    for h in (2,8,10,12,18,32,50,72,162,250,360,900):
        s,t=2,2+h
        v=valuation(h,2)
        removed=prod(p**valuation(h,p) for p in (2,3,5))
        divisor_sum=sum(F(1,d) for d in divisors(h//removed))
        local={}
        for p in (3,5):
            for j in range(p):
                local[p,j]=local_direct(p,s,t,j,True)
                if h%4==0:
                    assert local_direct(p,s,t,j,False)==local[p,j]
            assert sum(local[p,j] for j in range(p))==sum(F(1,p**i) for i in range(valuation(h,p)+1))
        for j in range(60):
            assert ledger.coefficient60(s,t,j)==v2_weight(v,(j-t)%4)*divisor_sum*local[3,j%3]*local[5,j%5]
            cases+=1
    for a,beta in ((0,1),(1,3),(3,1),(5,3)):
        det=()
        for A,B,C,D in product(range(4),repeat=4):
            if (A*D-B*C-beta)%4:
                continue
            if A%2 and D%2 and not B%2 and not C%2 or B%2 and C%2 and not A%2 and not D%2:
                # Multiplication by any fixed odd g preserves the class's squared residue.
                det+=(((2*a+1)*A)**2+((2*a+1)*B)**2+C*C+D*D)%8,
        assert (det.count(2),det.count(6))==(8,8)
    print(f'PASS #2847 {cases} coefficient slots from direct determinant fibers, divisor strata and signed dyadic reductions')

def representations(n):
    if n<0: return ()
    return [(x,isqrt(n-x*x)) for x in range(isqrt(n//2)+1) if isqrt(n-x*x)**2==n-x*x]

def ceilroot(n,p):
    lo,hi=0,1
    while hi**p<n: hi*=2
    while hi-lo>1:
        m=(hi+lo)//2
        if m**p<n: lo=m
        else: hi=m
    return hi

def windows(n):
    X,Y=F(n)+F(3,4),F(n,2)+F(1,4)
    return [(0,int(X)),(int(X),int(2*X)),(int(Y),int(2*Y))]

def chart_checks():
    for s,t,n in ((4,14,248),(2,652,2828),(4,8,8),(6,86,248),(6,128,1928),(4,32,68)):
        for L,U in windows(n):
            actual=sum(len(representations(k-s))*len(representations(k-t))
                       for k in range(L+1,U+1) if k%60==8)
            available=max(0,U-max(L,t-1))
            length=max(0,U-max(L,t))
            C=ledger.coefficient60(s,t,8)
            bounds=ledger.pair_ledger(s,t,L,U)
            assert len(bounds.as_tuple())==6 and min(bounds.as_tuple())>=0
            assert bounds.availability==(available-length)*C
            assert abs(actual-available*C)<=bounds.total()
    # Unit and nonunit conductors at authentic strict odd pivots.
    for s,t,n,u,v,want in ((4,14,248,(10,12),(3,15),(1,20,5,400,5)),
                          (2,652,2828,(15,51),(24,40),(13,5,325,25,5))):
        X,Y=(u[i]+v[i] for i in range(2))
        x,y=(u[i]-v[i] for i in range(2))
        a,b,c,d=(X+Y)//2,(X-Y)//2,(y-x)//2,(x+y)//2
        assert n%60==8 and sum(k*k for k in u)==n-s and sum(k*k for k in v)==n-t
        g,J=gcd(a,b),a*d-b*c
        assert J==(t-s)//2 and a>max(abs(b),abs(c),abs(d))
        A=a//g
        Q=(1 if A%2 else 4)*gcd(A,15)*A
        d0=gcd(A,J//g)
        assert (g,A,J,Q,d0)==want and (Q//A)<=60 and 60%(Q//A)==0
        paid=5*g+3240*g*tau(Q)**2*(1+Q.bit_length())**2*ceilroot(A**3*d0,4)
        assert ledger.rectangle_bound(g,A,J,True,True)==paid
    assert tau(25)==3>tau(5)==2
    assert 60**5<180**4 and 2*180*9==3240
    print('PASS #2847 both real endpoint cuts, exact integer availability, and singular Q=400 and Q=25 rectangle controls')

def prime_mass():
    primes=[]
    composite=set()
    for n in range(2,1482):
        if n not in composite:
            primes.append(n)
            composite.update(range(n*n,1482,n))
    core=primes[:-1]
    assert len(core)==233 and primes[-1]==1481
    assert prod(core)<=2**2048<prod(primes)
    den=10**16
    def directed(p):
        lo,hi=0,den
        b=p**3
        while lo+1<hi:
            x=(lo+hi)//2
            if x**4*b>den**4: hi=x
            else: lo=x
        assert lo**4*b<=den**4<hi**4*b
        return F(hi,den)
    D=prod((1+x)/(1-x)**4 for x in map(directed,core))
    R=prod(F(p,p-1) for p in core)
    assert D<2**39 and R<16
    assert 2*5**3>6**3 and 2**24*(2**683)==2**707
    for p in (2,3,5,7):
        for e in range(18):
            for n in (1,p**e):
                assert (e+1)**3 <= 64**3*p**e and n<=p**e
    check=sum(F(tau(d)**2,g*d) for g in divisors(325) for d in divisors(325//g))
    assert check==sum(F(sum(tau(d)**2 for d in divisors(k)),k) for k in divisors(325))==F(1152,325)
    print('PASS #2849 independent sieve and directed divisor product for 233 primes, cutoff 1481, envelopes 2^39 and 16')

def label_counts(U):
    # Sweep monotonically from the largest possible 5-power as c grows.
    fives=[1]
    while 5*fives[-1]<U: fives.append(5*fives[-1])
    counts={}
    c,a,d=0,1,len(fives)-1
    while a<U:
        while d>=0 and a+fives[d]>U: d-=1
        if d<0: break
        for i in range(2):
            tag=(pow(3,4 if c%4==0 else c%4,120)+pow(5,2 if i==0 else i,120))%120
            counts[tag]=counts.get(tag,0)+(d+2-i)//2
        c,a=c+1,a*3
    return tuple(counts[k] for k in sorted(counts))

def allowance(U,initial):
    K,Jcap,D=2**77,8*16*2880,2**707
    marks=min(K*K,100*K+64)
    cover=F(4*marks,K*K)
    ell,k=(1,12) if initial else (2,20)
    R=ceilroot(2*U,2)
    P=ceilroot(R**7,4)
    assert U//2<=2**2048 and U-2<=2**2049
    assert sum(F(3,4)**j/factorial(j) for j in range(4))>2
    def log_bound(N):
        return F(4+3*(N-1).bit_length(),4)
    return (
        ell*Jcap*(K+marks)*P*2**39*(5+3240*144*log_bound(60*R)**2*log_bound(R)**3),
        ell*Jcap*cover*(2*U)*16,
        Jcap*k*R*(2*log_bound(R)+1)*D,
        128*R*D,
        2+6*ceilroot(U-2,2),
        F(D,4),
    )

def factorial(n):
    return prod(range(1,n+1))

def finite_windows():
    _,_,score=frozen_score()
    B=max(abs(x) for row in score for x in row)
    assert B>1
    Z=2**2048
    cuts=((0,Z),(Z,2*Z+1))
    expected=((142443,142443,142766,142443,142765,142765,142883,143207),
              (142443,142443,142766,142443,142766,142766,142884,143208))
    assert sum(expected[0])==1141715 and sum(expected[1])==1141719
    assert 3+5**2==3**3+1==28 and (3+5**2)%120!=(3**3+5**2)%120
    for i,(L,U) in enumerate(cuts):
        counts=label_counts(U)
        assert counts==expected[i]
        N,W=sum(counts),U-L
        assert W==Z+i
        weighted=sum(abs(score[x][y])*counts[x]*counts[y] for x,y in product(range(8),repeat=2))
        assert 0<weighted<=B*N*N
        cost=sum(allowance(U,i==0))*weighted/(W*N*N)
        tick=ceil(10**23*cost)
        assert (1333108930,5261015298)[i]==tick
        assert cost<F('0.000031255556441')
        print(f'PASS #2849 independent exact physical cut {i+1}: N={N}, W=2^2048+{i}, directed unequal-shift cap ticks {tick} at 10^-23')
    assert 2048*F(31,32)-2049==-65
    active=(HERE/'sources/2849/sources/ACTIVE_TAIL_REPLAY.txt').read_text()
    lower=[F(x) for x in findall(r'New harmonic allowance: \[([0-9.]+),',active)]
    assert lower==[F('0.000797124884'),F('0.000797250074')]
    assert min(lower)>F('0.000031255556442')
    print('PASS #2847/#2849 separate signed-tail allowance remains above the square-drop margin')

if __name__=='__main__':
    assert __debug__
    coefficient_controls()
    chart_checks()
    prime_mass()
    finite_windows()
