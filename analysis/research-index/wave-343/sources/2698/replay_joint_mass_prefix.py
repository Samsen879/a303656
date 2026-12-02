import sys
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import floor, ceil, isqrt, lcm, prod
from pathlib import Path

root = Path(sys.argv[1]).resolve()

def pin(path, digest):
    raw = (root/path).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return raw

env = {}
exec(pin("a303656-codex-audit/updates/wave-309/sources/2458/guards.py",
         "93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"), env)
ln = env["ln"]
Z,J,grid,eps = 2**26,64,10**12,F(27,10000)
panel = (3,5,7,11,13,17,19,23,29,31,37,41,43,47)
speeds = ((2,2,4),(4,8,16))
c = F(99,100)*F(693147,10**6)*79000000
A3,A5 = F(91,100)*c,F(621,1000)*c
delta = 1/A3+1/A5-1/(A5-11)-F(7,40)/(A3-16)

def rebate(x,A,e):
    u = min(x/(4*A*A),max(0,1/A-(1-F(e)/A)**2/x,F(7,40)/A))
    return 1/A-u

def joint(a,b):
    return min(a,delta)+min(b,delta)-min(a+b,delta)

def cls(n):
    return int(n%3==0),int(n%5==0),min(2,sum(n%p==0 for p in panel))

def w(n,j):
    return n%2 if j==0 else 4*int(n%8==4)

def prefix(values):
    out = [F(0)]
    for a in values:
        out.append(out[-1]+a)
    return out

logs = [(F(0),F(0))]
for k in range(1,J+1):
    l,u = ln(F(k))
    logs.append((F(floor(l*10**18),10**18),F(ceil(u*10**18),10**18)))
z = ln(F(Z))[0]
rest = panel[2:]
d0 = prod(1-F(1,p) for p in rest)
d1 = d0*sum(F(1,p-1) for p in rest)
B0,B1 = 2**len(rest),len(rest)*2**(len(rest)-1)
dens,norm = {},{}
for a,b in product((0,1),repeat=2):
    h = a+b
    pre = F(1 if a else 2,3)*F(1 if b else 4,5)
    for t in range(h,3):
        if t<2:
            dd,nn = ((d0,B0),(d1,B1))[t-h]
        else:
            dd,nn = ((1-d0-d1,B1-B0+1),(1-d0,B0-1),(F(1),1))[h]
        dens[a,b,t] = pre*dd
        norm[a,b,t] = 2**(2-h)*nn
assert sum(dens.values())==1

powers = []
for p in panel:
    vals,q = [],p
    while q<=Z:
        vals.append(q)
        q*=p
    powers.append((vals,q))

excluded = defaultdict(lambda:[F(0)]*(J+1))
def exclude(n,j):
    d = n*(4 if j else 1)
    if Z<d<=J*Z:
        excluded[(j,)+cls(d)][(d+Z-1)//Z] += F(w(d,j),d)

for i,(v,_) in enumerate(powers):
    for p in v:
        exclude(p,1)
        for v2,_ in powers[i+1:]:
            for q in v2:
                exclude(p*q,0)
                exclude(p*q,1)

part = [F(0),F(0)]
for j in (0,1):
    tall = prefix(F(w(k,j),k) for k in range(1,J+1))
    for key in sorted(dens):
        a,b,t = key
        s0 = speeds[j][t]
        s3 = s0*(F(3,2) if a else 1)
        s5 = s0*(F(5,2) if b else 1)
        assert joint(rebate(F(J*Z,s3),A3,16*a),
                     rebate(F(J*Z,s5),A5,11*b))==0
        weights = [F(w(k,j),k) if cls(k)==key else F(0)
                   for k in range(1,J+1)]
        W = prefix(weights)
        V = prefix(wk*logs[k][0] for k,wk in enumerate(weights,1))
        removed = prefix(excluded[(j,)+key][1:])
        mass = F(0)
        for K in range(2,J+1):
            l,u = logs[K]
            D = K*Z
            prime = (2*eps*W[K-1]+(1+eps)*(u*W[K-1]-V[K-1]))/z
            deep = W[K]*isqrt(D)/Z+sum(tall[D//q]/q for _,q in powers)
            lo = dens[key]*l/2-F((1,4)[j]*norm[key],Z)-prime-deep-removed[K]
            m = max(mass,F(floor(grid*lo),grid))
            part[j] += (m-mass)*joint(rebate(F(D,s3),A3,16*a),
                                      rebate(F(D,s5),A5,11*b))
            mass = m

assert [floor(2*10**18*a) for a in part] == [16267800356,39070621126]
gain = floor(2*10**18*sum(part))
assert gain == 55338421483

def order(base,mod):
    k,x = 1,base%mod
    while x!=1:
        k+=1
        x=x*base%mod
    return k

d = 3**8*5**4*53
assert Z<d<=4*Z and cls(d)==(1,1,2)
k3 = lcm(order(3,5**4),order(3,53))
k5 = lcm(order(5,3**8),order(5,53))
assert (k3,k5)==(6500,113724) and 6*k3<=d and 10*k5<=d
assert joint(rebate(F(4*Z,6),A3,16),
             rebate(F(4*Z,10),A5,11))==delta

source = pin("a303656-stage-L20-ranked/replay_joint_retained_prefix.py",
             "663c1d91d34b4d22ad2beb2fde0d3e886dc2e49a729e26d9e47cc89521746e63").decode()
for old,new in (
    ("str(gain)",f"str(gain+{gain})"),
    ("63121848986264066,2834846124128939,75902084718067203,431655626583308821,1",
     "63121848986264066,2834846124128939,75902084718067203,415542047836350675,1"),
    ("573514406411769030 and ticks == 3868747583488028",
     "557400827664810884 and ticks == 3814011813497138"),
    ('("577719392202319697","577609165742237918")',
     '("561551077685370661","561440851225288882")'),
):
    assert source.count(old)==1,old
    source=source.replace(old,new)
exec(compile(source,"<paired rank mass>","exec"),{"__name__":"__main__"})
