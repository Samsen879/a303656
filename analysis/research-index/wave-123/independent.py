"""Independent standard-library controls for the odd fibers and exact stopping caps."""
from collections import Counter
from fractions import Fraction as Q
from json import loads
from math import gcd, isqrt, lcm
from pathlib import Path

# The binary posterior support on odd slices, verified by direct pair counting.
for a in range(2,8):
    m = 1 << a
    counts = Counter((x*x+y*y)%m for x in range(m) for y in range(m))
    for r in (1,3,5,7):
        good = {c for c in (0,1) if counts[(r-3**c-5)%m]}
        assert good == {((r+1)//2)%2}
    assert all(counts[t] == (2*m if t%4==1 else 0) for t in range(1,m,2))

def order(g,m):
    power, step = g%m, 1
    while power != 1:
        power, step = power*g%m, step+1
    return step

assert tuple(order(g,697) for g in (3,5)) == (16,80)
# Full nonsplit target periods for an explicit high-power finite control.
c_order = lcm(2, *(order(3,m) for m in (7**2,11**2,19,31,71)))
d_order = lcm(*(order(5,m) for m in (3**4,7**2,11**2,19,31,71)))
assert gcd(c_order,16)==2 and 10%gcd(d_order,80)==0
for j in range(10):
    for period,step,want in [(c_order,16,2),(d_order,80,gcd(d_order,80))]:
        observed = Counter(k%step for k in range(j,lcm(period,step),period))
        assert observed == Counter({k:1 for k in range(step) if (k-j)%want==0})

M = 17*41
scale = Q(16,17)*Q(40,41)
rho = Q(243,250)
# Poll each CRT target directly, with a separable per-label product (no histogram expansion).
def row(e,j):
    labels = [pow(3,c,M)+pow(5,d,M) for c in range(e,16,2) for d in range(j,80,10)]
    return [sum((1+(n%17==a))*(1+(n%41==b)) for n in labels)
            for a in range(17) for b in range(41)]

def inv2_at_p(p):
    # Count xy=t directly in the split field, including zero and units.
    counts = Counter(x*y%p for x in range(p) for y in range(p))
    return sum(Q(p,counts[t])**2 for t in range(p))/p

baseline = inv2_at_p(17)*inv2_at_p(41)
for e,winner,tick in ((0,6,1018562433540),(1,9,1015480753664)):
    rows=[row(e,j) for j in range(10)]
    values=[sum(Q(64,v)**2 for v in line)/(M*scale**2) for line in rows]
    peak=max(values)
    assert max(j for j,x in enumerate(values) if x==peak)==winner and peak*10**12//1==tick
    assert peak<Q(1018562433541,10**12)<rho**3*baseline
    minima=[min(column) for column in zip(*rows)]
    assert Counter(minima)=={64:41,67:328,68:328}
    factor=sum(Q(64,v) for v in minima)/M
    assert factor==Q(18419,19363) and factor**2<rho**3
assert 1/rho**3>Q(108893,100000)
print("1587 corrected odd parity, finite CRT fibers, both exact split comparisons")

rows=loads(Path("sources/1589/slice-totals.json").read_text())
assert [row["slice"] for row in rows]==list(range(216))
assert {row["addresses"] for row in rows}=={3220063}
v=[int(row["score"]) for row in rows]
assert sum(v)==155940044968311763172 and max(v)==730590323972772871
den=3220063*10**15
eps=Q(1,10**18)
target=Q(22689,10**8)
B=217*Q(1188,5)**2
def ceil_tick(x):
    return -(-x.numerator*10**18//x.denominator)

# Universal inequalities from Q>=2^512 and X>=Q^128.
q_min = 2**512
raw_bounds=[Q(10**30,q_min**3), Q(30240*518,2**512),
            Q(2*(18480+6768+138),q_min**2), Q(2*59904,q_min**2),
            Q(120,q_min**2), Q(33,q_min**5)]
assert max(raw_bounds)<Q(1,2**403) and sum(raw_bounds)<Q(1,2**400)
assert Q(1,2*q_min**7)<eps and Q(108,q_min**8)<eps
assert Q(9,2**72)==Q(9,16)*Q(1,2**68)

for w,n,expected in [(2**400,400,(225002008609137,226887123534181,224202187236599)),
                     (3*2**364,366,(225004953862798,226889986320740,224205091256709))]:
    assert w <= 2**n and w>=2**365
    assert 2*w*w > max(2*2**513,10*2**257,512)
    # log2(q) < 16*40000 + 1.6*(w+w(w+1)/2).
    assert 16*40000+Q(8,5)*(w+w*(w+1)//2)<2*w*w
    rhs=(27*B*144*(Q(315*(n+6),w)+Q(1,2**400)))**8*w**5
    low,high=0,10**18
    while high-low>1:
        mid=(low+high)//2
        if Q(mid,10**18)**24>=rhs:
            high=mid
        else:
            low=mid
    e=high*eps
    caps=[Q(val,den)+eps+e*(rho if r%2 else 1) for r,val in enumerate(v)]
    avg=sum(caps)/216+eps
    ticks=tuple(map(ceil_tick,(max(caps[::2]),max(caps[1::2]),avg)))
    assert ticks==expected
    assert [r for r,x in enumerate(caps) if x==max(caps)]==[71,179]
    if n==366:
        gap=target-Q(max(v),den)
        assert gap**24<rhs and rho*e+eps<gap
    print("1589 independently directed caps",n,high,ticks)

# #1584: independently check strict range and the actual frozen height threshold.
assert Q(3200,185)>17 and Q(3200,113)<29
R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
assert 2*R > 2**330 and (2**330)//160 - 36 > 2**321+1
assert 4+14*1276000<2**25
z=127600000000000000000775808
center=Q((200*z*z+36)*25,209)
radius=Q(z,5)
x=624112000744805587759636191
for y,offset in [(25155775499427941,0),(25155776513847941,2)]:
    d=x*x+y*y
    f=d*(200*z*z+36+11*d)-16
    assert 0<=d-center-offset*radius<=radius
    assert gcd(x,y)==1 and isqrt(f)**2!=f
    assert f%100==0 and tuple(f//100%p for p in (8,5,11,29))==(1,1,9,1)
print("1584 exact I/G controls and native symbolic threshold")
