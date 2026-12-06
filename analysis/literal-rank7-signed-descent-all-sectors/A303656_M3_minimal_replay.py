"""M3 standalone exact certificate. Python 3 standard library; do not use -O.
For all integers p,q,rprime,e: p²-Tq²=r*rprime*e²,
0<|rprime|<r, 1<=e<=2^97 imply |q|>=2^40334.
Both signs, every real sector, no primitivity assumption. C remains UNKNOWN.
See the report for the all-integer proof linking this finite certificate.
"""
from hashlib import sha256
from math import gcd,isqrt,prod

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()=='1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
T=39929*C
r,rem=divmod(25000**2*(3**113-7986363)+8*5**70+1,9)
assert rem==0
P=114399845016951322909879911366867541743002035181
p99=426470542843260637225950707197
p34,p46=10027833173,37227880075679
proved=set()
for n in {2,7,17029,21031,547,659,3301,15643,3,37,41,1627,67362697}:
    assert n>=2 and all(n%j for j in range(2,isqrt(n)+1))
    proved.add(n)
for n,w,fs in ((p34,2,[2,2,7,17029,21031]),
               (p46,13,[2,547,659,3301,15643]),
               (p99,2,[p34,p46]),(P,2,[p99])):
    F=prod(fs)
    assert set(fs)<=proved and (n-1)%F==0 and F*F>n
    assert pow(w,n-1,n)==1
    assert all(gcd(pow(w,(n-1)//f,n)-1,n)==1 for f in set(fs))
    proved.add(n)
primes=[3,37,41,1627,67362697,P]
roots=[1,22,14,554,57403127,62116241460059386400502626236697586857177715760]
assert len(set(primes))==6 and set(primes)<=proved and prod(primes)==r
E,H=1<<97,1<<40334
s=isqrt(T)
assert s*s<T<(s+1)**2 and 2*r*E*E<s and T-r*r>r*r*E*E
cases=[(1,0)]
for p,R in zip(primes,roots):
    assert 0<R<p and (R*R-T)%p==0 and gcd(T,p)==1
    cases=cases+[(D*p,a+D*((b-a)*pow(D,-1,p)%p))
                 for D,a in cases for b in [R,(-R)%p]]
assert len(cases)==len(set(cases))==729
assert len(set(D for D,R in cases))==64
total=0;least_margin=None
for D,R in sorted(cases,reverse=True):
    assert r%D==0 and 0<=R<D and (R*R-T)%D==0
    m,d=-R,D
    a=(s+m)//d
    q0,q1=1,0
    threshold=D*E*E
    local_min=None
    for k in range(50000):
        q=a*q1+q0
        mn=d*a-m
        dn,rem=divmod(T-mn*mn,d)
        assert rem==0 and dn>0 and mn>=0
        an=(s+mn)//dn
        if q>=H:break
        assert dn>=threshold
        local_min=dn if local_min is None else min(local_min,dn)
        q0,q1=q1,q
        m,d,a=mn,dn,an
    else: raise AssertionError('fixed per-case cap reached before H')
    assert q1<H<=q
    total+=k
    margin=local_min//threshold
    least_margin=margin if least_margin is None else min(least_margin,margin)
assert total==17177783 and least_margin==2
print('Original 832-bit C: UNKNOWN. No original-C factor or coordinates asserted.')
print('PASS: e<=2^97 and 0<|rprime|<r and p^2-T*q^2=r*rprime*e^2 imply |q|>=2^40334.')
print('Certified divisor cases: 64; orientations: 729; convergents:',total)
