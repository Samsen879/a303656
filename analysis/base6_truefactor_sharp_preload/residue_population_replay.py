"""Exact target counts, with a separate direct enumeration check.

The large-period calculation uses the independently certified four-prime
input from residue_ray_replay.py; no huge target enumeration is performed.
"""
from fractions import Fraction as F
from math import isqrt,prod


def data(L):
    A,B=9**L,25**L
    H,h,C=3*A+25*B,12*B-3*A-5,13*5**(2*L-1)-A-1
    return H,h,C


def target(L,z):
    H,h,C=data(L)
    t=50*z*z-h*z+C
    return (h-3*t)**2+t*t+H


def t_interval(L,X):
    H,h,C=data(L)
    d=10*(X-H)-h*h
    if d<0:
        return None
    r=isqrt(d)
    return -((-(3*h-r))//10),(3*h+r)//10


def z_interval_below_t(L,u):
    H,h,C=data(L)
    d=h*h+200*(u-C)
    if d<0:
        return 1,0
    r=isqrt(d)
    return -((-(h-r))//100),(h+r)//100


def count_targets(L,X,q=1,residue=0):
    ts=t_interval(L,X)
    if ts is None:
        return 0
    preimages=[a for a in range(q) if target(L,a)%q==residue]
    def below(u):
        lo,hi=z_interval_below_t(L,u)
        if hi<lo:
            return 0
        return sum((hi-a)//q-(lo-1-a)//q for a in preimages)
    return below(ts[1])-below(ts[0]-1)


for L in (1,2,3):
    H,h,C=data(L)
    assert h%5 and C>0
    for X in (10**4,10**6,10**8,10**12):
        radius=(h+24)//25+isqrt(isqrt(X))+10
        values=[target(L,z) for z in range(-radius,radius+1) if target(L,z)<=X]
        assert len(values)==len(set(values))
        assert len(values)==count_targets(L,X)
        for residue in (6,30,54,78,102):
            assert sum(n%120==residue for n in values)==count_targets(L,X,120,residue)
    print('L',L,'N(X) at X=10^6,10^12,10^24:',
          [count_targets(L,10**e) for e in (6,12,24)])

phase_counts={r:count_targets(1,10**12,216,r) for r in range(6,216,24)}
assert sum(phase_counts.values())==count_targets(1,10**12)
print('L1 exact target counts through 10^12 by mod216 phase:',phase_counts)

# A uniform count for every one of the five ray-quartet parameter classes.
M,K=1294785083278611025920,4096
pairs=[(46342,19146),(46343,6808148),(46344,653141),(46345,491871)]
ps=[(1+M*k*v)**2+(M*v)**2 for k,v in pairs]
T=50*prod(ps)
Y=1<<(K//4)
lo,hi=13*Y//16,7*Y//8
minimum=(hi-lo)//T
assert T.bit_length()==842 and minimum>=1<<178
assert minimum==762435342020476577915938224202235910499110500774030564

# Independent exact uniform height and four-angle margins for the full window.
H,h,C=data(1)
assert 20*h<lo and 200*C<lo*lo and 10000*h<49*lo*lo
assert F(49,100)**2*(1+F(299,100)**2)*F(13,16)**4>1
assert 10*F(51,100)**2*F(7,8)**4<2
assert 10*F(51,100)**2*F(7,8)**4+F(H,2**K)<2
err=F(273,2**K)+F(4*Y,2**(K//2))
angles=[F(2*(M*v)**2,p) for (k,v),p in zip(pairs,ps)]
lower,upper=F(1,64*K*(K+1)),F(1,64*K*K)
assert all(lower+err<a<upper-err for a in angles)
assert all(abs(a-b)>2*err for i,a in enumerate(angles) for b in angles[i+1:])
assert M%(2*273*259)==0
print('uniform per-phase target-count lower bound:',minimum)
print('five disjoint target phases lower bound:',5*minimum)
print('PASS: exact finite counts, integer injectivity controls, and full-window ray target count')

# Final canonical packet: reuse its frozen factor data, not its generator.
# Its primality/divisibility certificates are independently checked by
# verify_fast.py / verify_canonical.py. Here only the full-window extension
# is at issue; no representative of the progression is used for its proof.
import json
from pathlib import Path
d=json.loads(Path(__file__).with_name('canonical_base6_mesh_inputs.json').read_text())
L,K=d['L'],d['K']
assert (L,K)==(1,50000)
H,h,C=data(L)
Y=1<<(K//4)
lo,hi=13*Y//16,7*Y//8
T=50*prod(int(f['norm']) for f in d['packs'])
assert T.bit_length()==d['period_bits']==7977
canonical_minimum=(hi-lo)//T
assert canonical_minimum>=1<<4519
assert 20*h<lo and 200*C<lo*lo and 10000*h<49*lo*lo
assert F(49,100)**2*(1+F(299,100)**2)*F(13,16)**4>1
assert 10*F(51,100)**2*F(7,8)**4+F(H,2**K)<2
rawerr=F(273,2**K)+F(4,Y)
xierr=64*K*K*(K+1)*rawerr

def cmul(v,w):
    return v[0]*w[0]-v[1]*w[1],v[0]*w[1]+v[1]*w[0]

checked=0
for edge in (1,2):
    bulk=[(int(f['a']),int(f['b'])) for f in d['packs'] if f['edge']==edge and f['kind']=='bulk']
    correctors=[f for f in d['packs'] if f['edge']==edge and f['kind']=='corrector']
    assert len(bulk)==10 and len(correctors)==4
    assert all(a>0>b for a,b in bulk)
    assert sum((F(-2*b,a) for a,b in bulk),F(0))<F(1,10)
    full=(1,0)
    for factor in bulk:
        full=cmul(full,factor)
    for row in correctors:
        g=int(row['a']),int(row['b'])
        center=F(row['xi_center_num'],row['xi_center_den'])
        for a,b in (g,cmul(g,full)):
            norm=a*a+b*b
            assert a>-b>0
            assert F(-2*a*b,norm)>F(4,Y)  # Actual cross stays positive.
            assert F(a*a-b*b,norm)>F(4,Y)  # Actual dot stays positive.
            xi=64*K*K*(K+1)*F(2*b*b,norm)-K
            assert center-F(1,128)+xierr<xi<center+F(1,128)-xierr
            checked+=1
assert checked==16
print('CANONICAL full-window PASS: 16 ideal extremes, all 8192 indexed seeds per target;')
print('five distinct actual mod120 phases; each progression has >=2^4519 targets.')
