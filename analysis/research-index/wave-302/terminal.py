"""Independent odd-only sieve and directed primitive subpanel ledger."""
from array import array
from bisect import bisect_right
from fractions import Fraction as F
from math import gcd, isqrt, lcm

Q=2**24
S=10**24
Z,W=2**60,2**48
p,h=1152921504606843299,576460752303421649
u,v=1440276711961887148,109237978373232374
U=(594*2**62//1000-2)//2
V=(396*2**62//1000-1)//18


def up(x):
    return -(-x.numerator//x.denominator)


def sqrt_up(x):
    return F(isqrt(x.numerator*S*S//x.denominator)+1,S)


def eta(p0,U,V,a,b,u,v):
    amp=sqrt_up(F(45*42,U*V))*sqrt_up(sqrt_up(u*v))
    return (p0*(amp+sqrt_up(v)/a+sqrt_up(u)/b))**2


def log_interval(x):
    t=F(x-1,x+1)
    n=100
    lo=2*sum(t**(2*j+1)/(2*j+1) for j in range(n))
    return lo,lo+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def main():
    lo2,hi2=log_interval(2)
    for b,offset,stride,exact in ((3,0,2,u),(5,4,18,v)):
        lo,hi=log_interval(b)
        T=F(99,100)*2**62-2
        low,high=T*lo2//hi,T*hi2//lo
        assert low==high and (low-offset)//stride+1==exact
    assert 1+(2*U).bit_length()*hi2<45
    assert 1+(2*V).bit_length()*hi2<42
    gg=2771445924535681
    small=(2,3,5,7,17,97,241,257,673)
    assert all(q%d for q in small for d in range(2,isqrt(q)+1))
    assert gg-1==2**7*3**2*5*7*17*97*241*257*673
    assert h-1==208*gg and p-1==2*h
    for n,a,sub in ((gg,11,small),(h,3,(gg,)),(p,2,(h,))):
        assert pow(a,n-1,n)==1
        assert all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q in sub)
    assert gg*gg>h and h*h>p and 2**50<p<Z
    assert pow(9,h,p)==pow(5**18,h,p)==1 and 9%p!=1 and 5**18%p!=1

    # Odd-only Eratosthenes table, unlike the primary full table.
    spf=array("I",[0])*(Q//2)
    for r in range(3,isqrt(Q)+1,2):
        if not spf[r//2]:
            for n in range(r*r,Q,2*r):
                if spf[n//2]==0:
                    spf[n//2]=r

    def distinct(n):
        while n>1:
            r=spf[n//2] or n
            yield r
            while n%r==0:
                n//=r

    def clock(b,q):
        r=(q-1)//2
        for f in reversed(tuple(distinct(r))):
            while r%f==0 and pow(b,r//f,q)==1:
                r//=f
        assert pow(b,r,q)==1 and all(pow(b,r//f,q)!=1 for f in distinct(r))
        return r

    panel,small_panel=[],[]
    selected=0
    high_charges=[]
    base_eta=eta(Z,U,V,W*65537,W*61441,F(1,U),F(1,V))
    assert up(S*base_eta)==48608412712
    for q in range(35803,Q,4):
        if spf[q//2]:
            continue
        a,b=clock(9,q),clock(5**18,q)
        cost=up(F(S*q*q,(q-1)**2))
        if q<=2**32//35803:
            small_panel.append((q,a,b,cost))
        if a>65536 and b>61440:
            panel.append(cost)
        if 2**21<q<=2**22 and a>=2**19 and b>=2**17:
            n3,n5=lcm(h,a),lcm(h,b)
            assert (n3,n5)==(h*a,h*b) and n3>u and n5>v
            selected+=1
            band=eta(p,u,v,n3,n5,F(1,u)-F(1,n3),F(1,v)-F(1,n5))
            high_charges.append(up(S*band*F(q*q,(q-1)**2)))
    assert selected==len(high_charges)==52494 and len(panel)==502000
    t0=sum(high_charges)
    t1=up(base_eta*sum(panel))
    # Select the last index by the exact product cutoff before scanning pairs.
    keys=[row[0] for row in small_panel]
    pair_mass=pcnt=0
    for i,(q,a,b,cost) in enumerate(small_panel):
        last=bisect_right(keys,2**32//q)
        for j in range(i+1,last):
            r,c,d,w=small_panel[j]
            if a*c//gcd(a,c)>65536 and b*d//gcd(b,d)>61440:
                pair_mass+=cost*w
                pcnt+=1
    t2=up(base_eta*F(pair_mass,S))
    assert (t0,t1,t2,pcnt)==(2113204309140394,24401435809777028,110588325840801657,2274915)
    print("independent odd-only panel counts",selected,len(panel),pcnt)
    print("directed new charges",t0,t1,t2)


if __name__=="__main__":
    main()
