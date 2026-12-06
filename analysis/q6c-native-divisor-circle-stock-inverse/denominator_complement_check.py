#!/usr/bin/env python3
"""Independent exact dual-origin half-angle denominator certificate."""
from pathlib import Path
from ast import literal_eval
from json import loads
from math import gcd, isqrt, prod
from hashlib import sha256
from functools import lru_cache
import sys

if not __debug__:
    raise SystemExit('Run without -O; assertions are required.')

ROOT = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('fixed_inputs')
PINS = {'axes.json':'9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
        'bridge_case.json':'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6'}

def read(name):
    b=(ROOT/name).read_bytes()
    assert sha256(b).hexdigest()==PINS[name]
    return loads(b)

def exact(a,b):
    q,r=divmod(a,b)
    assert r==0
    return q

@lru_cache(None)
def phi(n):
    ds=set()
    for k in range(1,isqrt(n)+1):
        if n%k==0:ds.update((k,n//k))
    return exact(3**n-1,prod(phi(k) for k in ds if k<n))

def angle(origin,target):
    a,b=origin;c,d=target
    C=a*a+b*b
    assert c*c+d*d==C
    dot,cross=a*c+b*d,a*d-b*c
    if C+dot==0:
        assert target==(-a,-b) and cross==0
        p,q=1,0
    else:
        k=gcd(abs(cross),C+dot)
        p,q=cross//k,(C+dot)//k
    h=p*p+q*q
    den=exact(C,gcd(C,gcd(dot,cross)))
    same=(a-c)%2==0 and (b-d)%2==0
    assert h==(den if same else 2*den)
    assert h%2==(1 if same else 0)
    return h,p,q

def verify_pair(seed,target):
    C=seed[0]**2+seed[1]**2
    h,_,_=angle(seed,target)
    hh,_,_=angle((seed[0],-seed[1]),target)
    common=gcd(gcd(*seed),gcd(*target))
    same=(seed[0]-target[0])%2==0
    assert h*hh==(1 if same else 4)*exact(C,common*common)
    if gcd(*seed)==1 and same:
        assert gcd(h,hh)==gcd(*target)
    return h,hh

def valuation(n,p):
    assert n
    e=0
    while n%p==0:n//=p;e+=1
    return e

def least_odd_above(n,d):
    q=n//d
    ans=q+1+(q&1)
    assert ans*d>n and (ans-2)*d<=n
    return ans

# Repeated split-prime powers, primitive/nonprimitive targets, and inert
# content are all included. The theorem is not assuming C squarefree.
seeds=[(1,2),(3,4),(11,2),(7,24),(29,2),(5,10),(15,20),(3,6),(9,18)]
small_count=0
for seed in seeds:
    C=seed[0]**2+seed[1]**2
    for c in range(-isqrt(C),isqrt(C)+1):
        d=isqrt(C-c*c)
        if c*c+d*d!=C:continue
        for dd in ({d,-d} if d else {0}):
            verify_pair(seed,(c,dd))
            small_count+=1
assert verify_pair((3,4),(5,0))==(5,5)
assert verify_pair((11,2),(5,10))==(5,25)
assert verify_pair((5,10),(5,10))==(1,5)
assert verify_pair((5,10),(11,2))==(5,25)
assert verify_pair((1,2),(2,1))==(10,2)  # swapped parity gives 4C.

M=22610;B=3**92378;g=3**M;A,S=(B-g)//2,(B+g)//2
row=read('axes.json')[0]
a=int(row['a_hex'],16);b=exact(A,a)
d=row['q']*3**row['ell']*prod(phi(n) for n in row['J']);t=exact(S,d)
L,T=b-13*a,t-13*d
x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
U=B+2*(x*x+y*y)
assert sha256(format(U,'x').encode()).hexdigest()==row['expected_U_hex_sha256']
sigma=L*L+T*T;C=exact(sigma,676)
u,v=exact(5*L+12*T,338),exact(5*T-12*L,338)
assert gcd(u,v)==1 and u*u+v*v==C and u%2==1 and v%4==2
assert verify_pair((u,v),(u,v))==(1,C)

def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def div(z,w):
    n=w[0]*w[0]+w[1]*w[1]
    rr,ii=z[0]*w[0]+z[1]*w[1],z[1]*w[0]-z[0]*w[1]
    return None if rr%n or ii%n else (rr//n,ii//n)

def gaussian_gcd(z,w):
    # Exact nearest Gaussian quotient; ties are rounded toward +infinity.
    while w!=(0,0):
        a,b=z;c,d=w;n=c*c+d*d
        quotient=((2*(a*c+b*d)+n)//(2*n),
                  (2*(b*c-a*d)+n)//(2*n))
        zw=mul(quotient,w)
        rem=a-zw[0],b-zw[1]
        assert rem[0]*rem[0]+rem[1]*rem[1]<n
        z,w=w,rem
    return z

def divisor_lift(seed,h):
    # One positive divisor, not two independent slope coordinates.
    cc=seed[0]*seed[0]+seed[1]*seed[1]
    assert cc%2 and gcd(*seed)==1 and h>0 and cc%h==0
    gamma=gaussian_gcd(seed,(h,0))
    assert gamma[0]*gamma[0]+gamma[1]*gamma[1]==h
    quotient=div(seed,gamma)
    assert quotient is not None
    out=mul(quotient,(gamma[0],-gamma[1]))
    assert out[0]*out[0]+out[1]*out[1]==cc
    assert (out[0]-seed[0])%2==(out[1]-seed[1])%2==0
    assert verify_pair(seed,out)==(h,cc//h)
    return out

for seed in seeds:
    if gcd(*seed)!=1:continue
    cc=seed[0]*seed[0]+seed[1]*seed[1]
    expected=set()
    for x in range(-isqrt(cc),isqrt(cc)+1):
        y=isqrt(cc-x*x)
        if x*x+y*y==cc and (x-seed[0])%2==0:
            expected.update(((x,y),(x,-y)))
    got=set()
    for h in range(1,cc+1):
        if cc%h==0:
            z=divisor_lift(seed,h)
            got.update((z,(-z[0],-z[1])))
    assert got==expected

primes=[5,53,1697,4289,5501,87613,5301533]
D7=prod(primes);R7=exact(C,D7)
assert D7==4928280609526098125606605 and gcd(R7,A*S*D7)==1
pi=[]
for p in primes:
    reps=[(a,isqrt(p-a*a)) for a in range(1,isqrt(p//2)+1)
          if a*a+isqrt(p-a*a)**2==p]
    assert len(reps)==1 and all(p%k for k in range(2,isqrt(p)+1))
    aa,bb=reps[0]
    opts=[z for z in [(aa,bb),(aa,-bb)] if div((u,v),z) is not None]
    assert len(opts)==1
    pi.append(opts[0])
gamma=(1,0)
for z in pi:gamma=mul(gamma,z)
omega=div((u,v),gamma)
assert omega is not None and omega[0]**2+omega[1]**2==R7
L0,L1=(int(s,16) for s in read('bridge_case.json')['bridge'])
assert L<L0<=L1<0<T and valuation(T,3)==3124 and L%3
# Both angle intervals use exact signed original endpoints.
assert 3135*L+3968*T < 5057*L0
assert 407*L+624*T > 745*L1
assert 495*L-1472*T < 1553*L0
assert 9*L-40*T > 41*L1
assert -2*L*23*32+T*(23*23-32*32)>0
assert -2*L*4*5+T*(4*4-5*5)>0
complement_margin=119**2*(sigma-L0*L0)-120**2*L0*L0
assert complement_margin>0
assert sha256(format(complement_margin,'x').encode()).hexdigest()=='60d4d268434f8e46330f1f2628ced3cbb1921cdbfad22564339ea3a6cccbc09a'

# Independently enumerate the complete support orbit by an aggregate
# Gaussian product, rather than by iterative flips of existing points.
orbit=set();physical=[]
for mask in range(1<<len(pi)):
    eta=(1,0)
    for i,z in enumerate(pi):eta=mul(eta,(z[0],-z[1]) if mask>>i&1 else z)
    z=mul(omega,eta)
    for conjugate in (False,True):
        for sign in (1,-1):
            uu,vv=sign*z[0],sign*(-z[1] if conjugate else z[1])
            assert uu*uu+vv*vv==C and uu%2==1 and vv%4==2
            orbit.add((uu,vv))
            LL,TT=10*uu-24*vv,24*uu+10*vv
            if L0<=LL<=L1<0<TT:
                physical.append((mask,conjugate,sign,uu,vv))
assert len(orbit)==512
assert {(m,c,s) for m,c,s,_,_ in physical} == {
    (22,True,1),(42,True,1),(81,False,1),(121,False,1)}
results=[]
for mask,conjugate,sign,uu,vv in physical:
    target=uu,vv
    uu,vv=target;LL,TT=10*uu-24*vv,24*uu+10*vv
    assert L0<=LL<=L1<0<TT and uu%2==1 and vv%4==2
    h,hh=verify_pair((u,v),target)
    assert h*hh==C and gcd(h,R7) in (1,R7)
    assert gcd(h,hh)==gcd(uu,vv)==exact(gcd(LL,TT),2)
    lifted=divisor_lift((u,v),h)
    assert target in (lifted,(-lifted[0],-lifted[1]))
    complement=divisor_lift((u,v),hh)
    assert complement in ((uu,-vv),(-uu,vv))
    cref=10*complement[0]-24*complement[1]
    tref=24*complement[0]+10*complement[1]
    if tref<0:cref,tref=-cref,-tref
    assert cref>0 and tref>0
    _,p,q=angle((u,v),target)
    _,pp,qq=angle((u,-v),target)
    aa,bb=5*pp+12*qq,12*pp-5*qq
    assert aa and bb and aa*aa+bb*bb==169*hh
    assert 169*hh*TT == -2*L*aa*bb+T*(aa*aa-bb*bb)
    assert 169*hh*LL == L*(bb*bb-aa*aa)-2*T*aa*bb
    assert 23*bb*bb < 32*aa*bb and 5*aa*bb < 4*bb*bb
    dep=valuation(TT,3);k=min(dep,3124);power=3**(2*k)
    assert 4096*h > 5057*power and 1024*169*hh > 1553*power
    assert (p*q)%(3**k)==0 and (aa*bb)%(3**k)==0
    rs,ss=gcd(h,R7),gcd(hh,R7)
    assert rs*ss==R7 and min(rs,ss)==1
    assert rs >= least_odd_above(5057*power,4096*D7)
    assert ss >= least_odd_above(1553*power,1024*169*D7)
    rad_a,rad_s=LL*LL+52*A,TT*TT+52*S
    assert any(pow(rad_a%ell,(ell-1)//2,ell)==ell-1 and
               pow(rad_s%ell,(ell-1)//2,ell)==ell-1 for ell in (11,23))
    results.append((mask,conjugate,h.bit_length(),hh.bit_length(),
                    'whole' if h%R7==0 else 'none'))

power=3**6248
bound1=least_odd_above(5057*power,4096*D7)
bound2=least_odd_above(1553*power,1024*169*D7)
assert (bound1.bit_length(),bound2.bit_length())==(9822,9815)
assert sha256(format(bound1,'x').encode()).hexdigest()=='d61732161ce128679b69c6e1e626711333f07c32138838103b79e634adbd168d'
assert sha256(format(bound2,'x').encode()).hexdigest()=='322c9aa0637886693c4ec097c50283e140501d21dedb7e6e5304439fb73ddb52'

print('small exact cases',small_count,'including prime powers, nonprimitive targets, nonprimitive origins, swapped parity')
print('actual primitive anchor: h=1, h_conjugate=C')
print('actual P7 controls: (mask,conjugate,h_bits,h_conjugate_bits,R7_in_h)',results)
print('complete P7 support orbit: 512 points; exactly four physical; all original A and reverse S radicands fail')
print('proved dual denominator identity and original signed-angle constants; any full bridge axis splits R7 into r,s>1')
print('for trace depth >=3124, external factors have lower bounds of',bound1.bit_length(),'and',bound2.bit_length(),'bits')
print('single-divisor Gaussian-gcd inverse: complete on small prime-power norms; all four actual P7 points recovered exactly')
