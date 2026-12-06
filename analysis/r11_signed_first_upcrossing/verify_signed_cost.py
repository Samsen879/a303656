from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from functools import cache
from math import ceil, floor, isqrt

Z, ROOT_CUT = 10**6, 10**4
Q = 1 << 160
ALPHA, GAMMA, BETA = F(13,25), F(51,100), F(2,3)
GAMMA_REAL = F(66,125)
D = 1 - 2*ALPHA*GAMMA
KAPPA = BETA*(GAMMA_REAL*F(11,20)-(GAMMA_REAL-GAMMA)/3)
T = F(6147,1000)
MU = F(1,2)-3/T
OSC = F(1,8)+8/T**2
RES = {1:(7,11), -1:(1,5)}
M = {1:F(83,1000), -1:F(6,125)}


def ceildiv(a, b):
    return -(-a//b)


def decimal(x, digits=12, upper=False):
    rounded = (ceil if upper else floor)(x*10**digits)
    a,b = divmod(abs(rounded), 10**digits)
    return f"{'-' if rounded<0 else ''}{a}.{b:0{digits}d}"


def normalized_log(n,k):
    d,v = n+(1<<k),n-(1<<k)
    zl,zh = Q*v//d,ceildiv(Q*v,d)
    z2l,z2h = zl*zl//Q,ceildiv(zh*zh,Q)
    pl,ph,lo,hi = zl,zh,0,0
    for j in range(60):
        lo += 2*pl//(2*j+1)
        hi += ceildiv(2*ph,2*j+1)
        pl,ph = pl*z2l//Q,ceildiv(ph*z2h,Q)
    return lo,hi+1


assert 9*Q < 4*121*3**121
L2 = normalized_log(2,0)


def log_bounds(n):
    k = n.bit_length()-1
    a,b = normalized_log(n,k)
    return a+k*L2[0],b+k*L2[1]


def prime_list(n):
    sieve = bytearray(b'\1')*(n+1)
    sieve[:2] = b'\0\0'
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p:n+1:p] = b'\0'*len(range(p*p,n+1,p))
    return [p for p in range(7,n+1,4) if sieve[p]]


def prime_kernels():
    primes = prime_list(2*Z)
    logs = [log_bounds(p) for p in primes]
    zlo = log_bounds(Z)[0]
    zzlo = log_bounds(2*Z)[0]
    zidx = bisect_left(primes,Z)
    eps = F(3,125)
    a = F(Q,zlo)
    assert F(1,2)+eps*(4*a+4*a*a) < GAMMA
    assert (1+a)*(F(1,2)+3*eps*a) < F(11,20)

    prefix_lo,prefix_hi = [],[]
    lo=hi=0
    for p,(ll,lh) in zip(primes,logs):
        lo += Q*Q//(p*lh)
        hi += ceildiv(Q*Q,p*ll)
        prefix_lo.append(lo)
        prefix_hi.append(hi)

    far = (prefix_hi[zidx-1]+ceil(GAMMA*Q*Q/zlo)+
           ceil((ALPHA-GAMMA)*Q*Q/zzlo))
    suffix = [far]*(len(primes)+1)
    for j in range(len(primes)-1,-1,-1):
        suffix[j] = max(suffix[j+1],
                        prefix_hi[j]+ceil(ALPHA*Q*Q/logs[j][0]))
    interval_margin = Q
    for j,p in enumerate(primes[:zidx]):
        left = 49*p
        if left <= 2*Z:
            k = bisect_left(primes,left)
            start = prefix_hi[k-1]+ceil(ALPHA*Q*Q/log_bounds(left)[0])
            upper = max(start,suffix[k])
        else:
            upper = far
        lower = prefix_lo[j]+floor(ALPHA*Q*Q/logs[j][1])
        interval_margin = min(interval_margin,lower-upper)
    assert interval_margin>0

    logtail = ceil(GAMMA*Q*Q/zzlo)
    squaretail = ceil(F(11,20)*Q*Q/(2*Z*zzlo))
    log_margin=real_margin=large_margin=square_margin=Q
    for p,(ll,lh) in reversed(list(zip(primes,logs))):
        if p<Z:
            log_margin = min(log_margin,floor(GAMMA*Q*Q/lh)-logtail)
        logtail += ceildiv(Q*Q,p*ll)
        squaretail += ceildiv(Q*(ll+Q),p*p*ll)
        if 7<p<Z:
            real_margin = min(real_margin,floor(GAMMA_REAL*Q*Q/lh)-logtail)
        if ROOT_CUT<p<Z:
            large_margin = min(large_margin,floor(GAMMA*Q*Q/lh)-logtail)
        if 539<=p<Z:
            square_margin = min(square_margin,floor(BETA*Q*Q/(p*lh))-squaretail)
    assert min(log_margin,real_margin,large_margin,square_margin)>0

    xlo=log_bounds(18)[0]
    fend=prefix_lo[-1]-prefix_hi[bisect_right(primes,18)-1]
    fend+=floor(F(49,100)*Q*Q/log_bounds(2*Z)[1])
    assert F(fend*xlo,Q*Q)>GAMMA
    print("kernel margins / 2^160",interval_margin,log_margin,real_margin,
          large_margin,square_margin)
    print("real-start countercontrol x=18, scaled lower",decimal(F(fend*xlo,Q*Q)))
    print("kernel primes",len(primes),
          "retained roots largest primes",bisect_right(primes,ROOT_CUT))
    return primes,logs


def atan_interval(z):
    lo = sum((-1)**j*z**(2*j+1)/(2*j+1) for j in range(28))
    return lo, lo+z**57/57


def log_interval_rational(x):
    k=0
    while x>=2:
        x/=2
        k+=1
    assert x>=1
    z=(x-1)/(x+1)
    series=2*sum(z**(2*j+1)/(2*j+1) for j in range(28))
    return (series+k*F(L2[0],Q),
            series+2*z**57/(57*(1-z*z))+k*F(L2[1],Q))


a,b=atan_interval(F(1,5))
c,d=atan_interval(F(1,239))
PI=(16*a-4*d,16*b-4*c)
a,b=log_interval_rational(2*T)
c,d=log_interval_rational(F(3))
LOGS=(a+c/2,b+d/2)


@cache
def harmonic(n):
    return sum(F(1,j) for j in range(1,n+1))


def phi(sign,H):
    u=H/T
    ns=[ceil((H-r)/12) for r in RES[sign]]
    nc=sum(ns)
    rec=sum(F(1,r+12*j) for r,n in zip(RES[sign],ns) for j in range(n))
    if sign==1:
        lead=6*nc/T-floor(u)
        c=harmonic(floor(u))-6*rec
        return lead+u*(c-PI[1]+LOGS[0]),lead+u*(c-PI[0]+LOGS[1])
    lead=ceil(u)-6*nc/T
    c=-harmonic(ceil(u)-1)+6*rec
    return lead+u*(c-PI[1]-LOGS[1]),lead+u*(c-PI[0]-LOGS[0])


def phase_bounds(sign):
    start,end = (7 if sign==1 else 1),100
    points=sorted({F(start),F(end),*(T*j for j in range(1,ceil(end/T))
                    if T*j>=start),*(F(r+12*j) for r in RES[sign]
                    for j in range(9) if start<=r+12*j<=end)})
    upper=[phi(sign,H)[1] for H in points]
    assert max(upper+[MU+T*OSC/end])<M[sign]
    if sign==-1:
        assert max([phi(-1,F(5))[1]]+
                   [b for H,b in zip(points,upper) if H<=5])<0
    return points,upper


def upper_phase(H,sign,chart):
    points,upper = chart
    if H>=points[-1]:
        return MU+T*OSC/H
    j=bisect_right(points,H)
    assert j>0
    return upper[j-1]+(upper[j]-upper[j-1])*(H-points[j-1])/(points[j]-points[j-1])


def first_crossing_terms(phase_upper, ceiling, inverse_a, regular, crossing):
    baseline=max(0,phase_upper)
    assert baseline<=ceiling
    return (min(0,phase_upper)*inverse_a,baseline*regular,
            (ceiling-baseline)*crossing)


def root_sum(primes,logs):
    charts={s:phase_bounds(s) for s in RES}
    assert log_interval_rational(F(3))[1] < F(11,10)
    assert KAPPA<D
    totals={s:[0,0,0] for s in RES}
    count=bisect_right(primes,ROOT_CUT)
    for i,(q,(ll,_)) in enumerate(zip(primes[:count],logs[:count])):
        v=F(ll,Q)
        regular=(1+1/v)/(q*q*D)
        crossing=KAPPA/(q*q*v*D*D)
        for s,phases in ((1,[F(q)]),(-1,(F(q,p) for p in primes[:i]))):
            for H in phases:
                b=upper_phase(H,s,charts[s])
                terms=first_crossing_terms(b,M[s],F(1,q*q),regular,crossing)
                for j,x in enumerate(terms):
                    totals[s][j]+=ceil(Q*x)
    for s in sorted(totals):
        print("finite root terms",s,[decimal(F(x,Q),upper=True) for x in totals[s]])
    return sum(F(x,Q) for row in totals.values() for x in row)


def omitted_roots():
    v=F(log_bounds(ROOT_CUT)[0],Q)
    f=F(log_bounds(5)[1],Q)
    assert F(log_bounds(ROOT_CUT//5)[0],Q)>F(15,2)
    assert F(1,2)+F(5,4)/v<F(16,25)
    odd=M[1]/ROOT_CUT*((1+1/v)/D+KAPPA/(D*D*v))
    even_regular=M[-1]*(1+1/v)/D*F(2,3)/(5*(1-f/v))*GAMMA/v
    even_cross=M[-1]*KAPPA/D**2*F(16,25)*GAMMA/v**2
    print("omitted root bounds",*[decimal(x,upper=True)
                                  for x in (odd,even_regular,even_cross)])
    return odd+even_regular+even_cross


def controls(primes):
    low=F(11,7)
    high=F(43,7)
    assert phi(-1,low)[1]<0<phi(-1,high)[0]
    parent_m,parent_a=77,121
    p,q=19,8999
    assert q in primes and q>parent_a*p
    late=F(q,parent_m*p)
    assert phi(-1,late)[0]>0
    assert max(q*q,p*q*parent_a)==q*q
    ordered=(q,p,11,7)
    assert max(ordered[0]**2,ordered[0]*ordered[1]*ordered[2]**2)==q*q
    print("negative, positive, and crossed phases",low,high,late,
          decimal(phi(-1,low)[1],upper=True),
          decimal(phi(-1,high)[0]),decimal(phi(-1,late)[0]))


def calibrate_moment():
    v=F(log_bounds(7)[0],Q)
    assert F(33,25)**4>3
    assert F(13,10)**4<3
    assert 2*ALPHA*(GAMMA_REAL*(F(4,3)+F(8,25))-
                    (GAMMA_REAL-GAMMA)*F(13,10)) < F(89,100)
    assert (1+F(9,8)/v+F(1,4)/v**2)**4 < 8
    assert (2*F(63,50)*(F(1,7)+F(4,3)*GAMMA_REAL)*F(3,4))**4 < v**3
    assert F(4,1)/(1-F(89,100))<37<57
    print("full logarithmic moment < 37 < 57")
    assert 2*ALPHA*GAMMA+BETA*GAMMA/(3*(v+1))<F(59,100)
    k=F(63,50)
    assert (1+1/v)*(F(1,28)+F(1,3))<1
    assert (1+1/v)*k*F(7,3)*(F(1,7)+GAMMA)/v<2
    assert F(9,1)/(1-F(59,100))<22


def absolute_mass(primes,logs):
    cut=bisect_right(primes,ROOT_CUT)
    finite=sum(ceildiv((i+1)*Q*(ll+Q),p*p*ll)
               for i,(p,(ll,_)) in enumerate(zip(primes[:cut],logs[:cut])))
    v=F(log_bounds(ROOT_CUT)[0],Q)
    tail=F(16,25)*(1+1/v)*GAMMA/v
    assert (F(finite,Q)+tail)/D<F(5,8)


def effective_error(k,ea,eb,et):
    L=10**k
    assert ea**32*L**7>1 and eb**6*L>1 and et**8*L>1
    return 13*(37*ea+22*eb)+54*et+1000*eb+F(1,10**6)


if __name__=="__main__":
    primes,logs=prime_kernels()
    calibrate_moment()
    absolute_mass(primes,logs)
    controls(primes)
    total=root_sum(primes,logs)+omitted_roots()
    base=T/2-T*phi(-1,F(1))[1]/2
    lower=base-T*total/2
    print("signed mass upper",decimal(total,upper=True))
    print("base lower",decimal(base))
    print("K lower",decimal(lower))
    assert lower>F(15401,5000)
    for k,ea,eb,et,goal in (
        (39,F(4,10**9),F(317,10**9),F(134,10**7),F(77,25)),
        (49,F(2,10**10),F(7,10**9),F(3,4*10**6),F(30811,10**4)),
    ):
        err=effective_error(k,ea,eb,et)
        assert lower-err>goal
        print("log J >=",f"10^{k}","loss upper",decimal(err,upper=True),
              "cost lower",decimal(lower-err))
