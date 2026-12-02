import sys
from fractions import Fraction as F
from hashlib import sha256
from math import floor, isqrt
from pathlib import Path

stage = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked"

def pin(name,digest):
    raw = (stage/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw.decode()

def edit(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new)

base = pin("replay_joint_mass_prefix.py",
           "705f55a6636426146964b49bc6951af472ab776c1ab8db5faeb87cf1fad11e75")
rank = pin("replay_rank_prefix_reprice.py",
           "9c69409b8531148856d7dcd2a558eb05506271a283552a39579a7b2b99fe91b2")

phases = """beta = F(1,2)+F(1,2**50)
h3,h5 = (A3-17)/2,(A5-12)/2
assert h3>h5>1
Cphase = 1/h5+F(7,40)/h3
assert Cphase>=1/h3+F(1,8)/h5
assert Cphase>=1/h3+F(7,40)/h5
p3,p5 = F(1,2)+1/(2*A3*A3),F(1,2)+1/(2*A5*A5)
assert max(p3,p5)<=beta
C8=p3*p5*Cphase
delta=1/A3+1/A5-C8/beta
assert delta>0
"""

s = rank.split('\nsource = pin(stage / "replay_progression_79.py",',1)[0]
line = "clip_saving, centered_saving = F(0), F(0)"
s = edit(s,line,"A3,A5=F(91,100)*c0,F(621,1000)*c0\n"+phases+"loss8=F(0)\n"+line)
line = "        centered_saving += 2*m*w*(clipped-centered)"
s = edit(s,line,line+"\n        if j==2:\n            loss8+=m*min(delta,1/A-centered)")
ra = {"__name__":"audit"}
exec(s,ra)

Z,grid = 2**26,10**16
sieve = bytearray(Z//2)
sieve[0] = 1
for p in range(3,isqrt(Z)+1,2):
    if not sieve[p//2]:
        i = p*p//2
        sieve[i::p] = b"\1"*((len(sieve)-1-i)//p+1)
stock,count = grid,0
for i,v in enumerate(sieve):
    if v:
        continue
    p = 2*i+1
    g = p
    while g*p<=Z:
        g*=p
    stock=stock*(p*g-1)//((p-1)*g)
    count+=1
assert count==3957808 and stock==160489855171518890
m = 1024
harm = sum(F(1,i) for i in range(1,m+1))+ra["logs"]["ln"](F(Z,8*m))[1]
mass8 = (1-F(1,2**24))*F(stock,grid)-harm/2
assert floor(10**9*mass8)==7788940050

s = base.split('\nassert [floor(2*10**18*a) for a in part]',1)[0]
for old,new in (
    ("2**26,64,10**12","2**26,128,10**12"),
    ("((2,2,4),(4,8,16))","((2,2,4),(4,8,16),(8,16,32))"),
    ("delta = 1/A3+1/A5-1/(A5-11)-F(7,40)/(A3-16)",phases.rstrip()),
    ("return n%2 if j==0 else 4*int(n%8==4)","return 4*int(n%8==0)"),
    ("""    d = n*(4 if j else 1)
    if Z<d<=J*Z:
        excluded[(j,)+cls(d)][(d+Z-1)//Z] += F(w(d,j),d)""",
     """    d = 8*n
    while d<=J*Z and d//n<=Z:
        if d>Z:
            excluded[(j,)+cls(d)][(d+Z-1)//Z] += F(w(d,j),d)
        d*=2"""),
    ("exclude(p,1)","exclude(p,2)"),
    ("                exclude(p*q,0)\n                exclude(p*q,1)",
     "                exclude(p*q,2)"),
    ("part = [F(0),F(0)]\nfor j in (0,1):","part = [F(0)]*3\nfor j in (2,):"),
    ("        removed = prefix","        E = prefix(F(1,k) if cls(k)==key else F(0)\n"
     "                   for k in range(1,J+1))\n        removed = prefix"),
    ("            lo = dens[key]*l/2-F((1,4)[j]*norm[key],Z)-prime-deep-removed[K]",
     "            deep += 2*E[K//2]/Z\n"
     "            lo = dens[key]*l/2-F(4*norm[key],Z)-prime-deep-removed[K]"),
):
    s=edit(s,old,new)
nu = {"__name__":"audit"}
exec(s,nu)
assert (nu["delta"],nu["beta"])==(ra["delta"],ra["beta"])

delta,loss,joint = ra["delta"],ra["loss8"],nu["part"][2]
factor = 2*10**18*ra["beta"]
assert tuple(floor(factor*x) for x in (delta*mass8,loss,joint)) == (
    130257571477,61469110786,25657064343)
gain8 = floor(factor*(delta*mass8-loss+joint))
assert gain8==94445525034

for old,new in (
    ('f"str(gain+{gain})"',f'f"str(gain+{{gain+{gain8}}})"'),
    ("63121848986264066,2834846124128939,75902084718067203,415542047836350675,1",
     "63121848986264066,2834846124128939,75902084718067203,388040626327289772,1"),
    ("557400827664810884 and ticks == 3814011813497138",
     "529899406155749981 and ticks == 3718732554348068"),
    ('("561551077685370661","561440851225288882")',
     '("533954376917160687","533844150457078908")'),
):
    base=edit(base,old,new)
exec(compile(base,"<mod8 conditional bulk>","exec"),{"__name__":"__main__"})
