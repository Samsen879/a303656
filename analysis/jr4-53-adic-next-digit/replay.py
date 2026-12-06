from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from sys import argv

I, T = (1,0,0,1), (4,3,5,4)
def check(test):
    if not test: raise ArithmeticError("certificate failed")
def mul(a,b,m=None):
    v=tuple(sum(a[2*i+t]*b[2*t+j] for t in range(2))
            for i in range(2) for j in range(2))
    return tuple(z%m for z in v) if m else v
def power(j,m=None):
    a,b=T,I
    while j:
        if j&1: b=mul(b,a,m)
        a=mul(a,a,m)
        j//=2
    return b
def crt(r,m,a,n):
    g=gcd(m,n)
    check((a-r)%g==0)
    q=n//g
    return r+m*((a-r)//g*pow(m//g,-1,q)%q),lcm(m,n)
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

P=53
m=P**2
check(1283**2%m==15 and pow(7,26,m)==1+28*P)
for tau, roots, digit in ((34,(-17,4),42),(94,(-47,12),24)):
    for u in (-1283,1283):
        # For τ=34,94 the γ roots are (-τ/2 ± c*sqrt(15))/7,
        # so their product is 1.
        r=(roots[0]+u*roots[1])*pow(7,-1,m)%m
        check((7*r*r+tau*r+7)%m==0)
        rho=r%P
        check(pow(rho,26,P)==P-1)
        b,rem=divmod(pow(r,52,m)-1,P)
        check(rem==0)
        a=-b
        check((-28+a*(26+rho*pow(rho-1,-1,P)))%P==digit)
print("all-layer next digits:",42,24)

rows=((2,3571,3213900,12755612,3329),(6,479,4790,114481,221),
      (10,59,2360,3422,20),(34,67,2010,2211,32))
r,L=0,1
for s,p,j,d,u in rows:
    m=p*p
    check(p%4==3 and prime(p) and power(d,m)==I)
    a,b,_,_=power(j,m)
    check((70*(a+b)**2+4-s)%m==p*u and 0<u<p)
    r,L=crt(r,L,j,d)
check((r,L)==(1932378585632275800,5524251813097840812))
print("fixed four-shift clock:",r,L)

raw=Path(argv[1]).read_bytes()
check(sha256(raw).hexdigest()=='ce05a8e5465c20027ff0a8b17d1e255ffe4483b81e6fe922848ac2e258bd9019')
gates=[{29,53,239}]+[{int(x.split("/")[1]) for x in line.split()}
                     for line in raw.decode().strip().splitlines()]
check(len(gates)==40 and all(len(g)==3 for g in gates) and len(set.union(*gates))==120)
avoid={11,19,29,47,239}
H=[53]+[next(int(x.split("/")[1]) for x in line.split()
             if int(x.split("/")[1]) not in avoid)
        for line in raw.decode().strip().splitlines()]
check(all(h in gate and prime(h) for h,gate in zip(H,gates)))
G=[gcd(*(a-b for a,b in zip(power(h),I))) for h in H]
check(all(g>1 for g in G) and gcd(*(a-b for a,b in zip(T,I)))==1)
k,M=prod(H),lcm(*G)
check(gcd(k,L)==1 and all(power(h,g)==I and tuple(x%g for x in T)!=I for h,g in zip(H,G)))
check(all(any(k%h==0 for h in gate) for gate in gates))
j,D=crt(0,k,r,L)
check(j>0 and j%k==D%k==0 and r%4==0 and L%8==4)
print("actual blocked-gate modulus: all 40 old gates; all 4 new units; bits",M.bit_length())
