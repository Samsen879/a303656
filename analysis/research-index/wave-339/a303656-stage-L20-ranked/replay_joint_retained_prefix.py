import sys
from fractions import Fraction as F
from hashlib import sha256
from math import floor, isqrt, lcm
from pathlib import Path

path = Path(sys.argv[1]).resolve() / (
    "a303656-stage-L20-ranked/replay_rank_prefix_reprice.py"
)
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "9c69409b8531148856d7dcd2a558eb05506271a283552a39579a7b2b99fe91b2"
)
source = raw.decode()

def edit(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)

# Recover the original cumulative increments and price their overlap.
marker = '\nsource = pin(stage / "replay_progression_79.py",'
assert source.count(marker) == 1
rank = source.split(marker, 1)[0]
line = "clip_saving, centered_saving = F(0), F(0)"
rank = edit(rank, line, """A3,A5 = c0*F(91,100),c0*F(621,1000)
C = 1/(A5-11)+F(7,40)/(A3-16)
assert A3-16>A5-11>0
assert C>=1/(A3-16)+F(7,40)/(A5-11)
assert C>=1/(A3-16)+F(1,8)/(A5-11)
Delta=1/A3+1/A5-C
assert Delta>0
loss=F(0)
""" + line)
line = "        centered_saving += 2*m*w*(clipped-centered)"
rank = edit(rank, line, line + """
        if j != 2:
            loss += m*min(Delta,1/A-centered)
""")
ns = {"__name__": "audit"}
exec(rank, ns)

# Lower bound for the full odd reciprocal product of q_Z.
Z, grid = 2**26, 10**16
sieve = bytearray(Z//2)
sieve[0] = 1
for p in range(3,isqrt(Z)+1,2):
    if not sieve[p//2]:
        j = p*p//2
        sieve[j::p] = b"\1"*((len(sieve)-1-j)//p+1)
stock, count = grid, 0
for i, composite in enumerate(sieve):
    if composite:
        continue
    count += 1
    p = 2*i+1
    b = p
    while b*p <= Z:
        b *= p
    stock = stock*(p*b-1)//((p-1)*b)
assert count == 3957808 and stock == 160489855171518890

def odd_upper(n):
    m = 1024
    start = sum(F(1,2*j+1) for j in range(m))
    return start+ns["logs"]["ln"](F(n-1,2*m-1))[1]/2

mass = 2*F(stock,grid)-odd_upper(Z)-odd_upper(Z//4)
delta, loss = ns["Delta"], ns["loss"]
assert floor(10**9*mass) == 13498440271
assert floor(2*10**18*delta*mass) == 451479697471
assert floor(2*10**18*loss) == 150669196976
gain = floor(2*10**18*(delta*mass-loss))
assert gain == 300810500494

# Literal retained conductor where splitting the threshold overclaims.
p = 67108837
assert 3**16 <= Z and p < Z
k3, k5 = (p-1)//2, lcm(p-1,2*3**15)
assert (k3,k5) == (33554418,320979482214084)
d = 3**16*p
for base,k,mod in ((3,k3,p),(5,k5,d)):
    assert pow(base,k,mod) == 1
    assert all(pow(base,k//q,mod) != 1 for q in (2,3,19,294337)
               if k % q == 0)

def padded(L,e,k):
    r = (L-e) % k
    return F(r*(k-r),k*L*L)

r = 1/ns["A3"]-padded(49345015,16,k3)
s = 1/ns["A5"]-padded(33683213,0,k5)
assert r > delta/2 > s
excess = max(r-delta/2,0)+max(s-delta/2,0)-max(r+s-delta,0)
assert floor(10**18*excess) == 8345678551

source = edit(source, 'needle+f"+F({refund},10**18)"',
              'needle+f"+F({refund+'+str(gain)+'},10**18)"')
for old,new in (
    ("63121848986264066,2834846124128939,75902084718067203,519242850232999418,1",
     "63121848986264066,2834846124128939,75902084718067203,431655626583308821,1"),
    ("661101630061459627 and ticks == 4153673380393445",
     "573514406411769030 and ticks == 3868747583488028"),
    ('("665591541648915710","665481315188833931")',
     '("577719392202319697","577609165742237918")'),
):
    source = edit(source,old,new)
exec(compile(source,"<joint retained prefix>","exec"),{"__name__":"__main__"})
