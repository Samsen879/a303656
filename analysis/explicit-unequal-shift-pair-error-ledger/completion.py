"""Exact arithmetic for the pinned graph completion inequality."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt


def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                e+=1
                n//=p
            yield p,e
        p+=1
    if n>1:
        yield n,1


def phi(n):
    answer=n
    for p,_ in factors(n):
        answer-=answer//p
    return answer


def divisors(n):
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            yield d
            if n!=d*d:
                yield n//d


def floor(x):
    return x.__floor__()


def ceil(x):
    return x.__ceil__()


def progression(lo,hi,step=1,residue=0,left_closed=True,right_closed=True):
    """Finite integer progression from exact rational endpoints and closure flags."""
    assert lo<=hi and step>0
    lower,upper=(F(lo)-residue)/step,(F(hi)-residue)/step
    first=ceil(lower) if left_closed else floor(lower)+1
    last=floor(upper) if right_closed else ceil(upper)-1
    return range(residue+step*first,residue+step*(last+1),step)


def pinned_count(Q,e,pin,k,left,right):
    assert Q>=1 and e>0 and Q%e==0 and gcd(pin,e)==1
    if Q==1:
        return len(left)*len(right)
    target=Counter(y%Q for y in right)
    return sum(target[k*pow(x,-1,Q)%Q] for x in left if (x-pin)%e==0 and gcd(x,Q)==1)


def density(Q,e):
    assert e>0 and Q%e==0
    return F(phi(Q),phi(e)*Q**2)


def ceil_fourth(n):
    f=isqrt(isqrt(n))
    return f+(f**4<n)


def completion_bound_fourth(Q,e,k,M,N):
    """A rational fourth power upper bound for |count - G*M*N/Q^2|."""
    if Q==1:
        return F(0)
    c=2**(len(tuple(factors(Q)))+(Q%2==0))
    H1=H2=F(0)
    for d in divisors(Q):
        u=Q//(2*d)
        if u==0:
            continue
        h=1+(u-1).bit_length()
        D=ceil_fourth(d)
        H1+=F(D*h,d)
        H2+=F(D*h*h,d*d)
    return c**4*Q**3*e*gcd(k,Q)*(H2+F(M+N,Q)*H1)**4


def check_box(Q,e,pin,k,left,right):
    assert gcd(left.step,Q)==gcd(right.step,Q)==1
    n=pinned_count(Q,e,pin,k,left,right)
    main=density(Q,e)*len(left)*len(right)
    error=abs(n-main)
    assert error**4<=completion_bound_fourth(Q,e,k,len(left),len(right))
    return n,error
