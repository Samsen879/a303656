from base64 import b64decode
from hashlib import sha256
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from tempfile import TemporaryDirectory
from sys import argv

def read(commit, path, pin=None):
    raw = (Path(argv[1]) / Path(path).name).read_bytes()
    assert pin is None or sha256(raw).hexdigest() == pin
    return raw

rec = loads(read("4199cd6cf05ed0efc8c2db3f6cd053f22441fce0",
                 "d13-j1-joined-floor-square/receipt.json",
                 "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8"))
stock = dict((o, int(h, 16)) for o,h in loads(read(
    "b3504c69eaf7798572dece790247bc54cc5cc339",
    "d13-j10-sign17-whole-window/evidence/stocks.json",
    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")))
assert rec["j"] == 1 and rec["partial_key"] == [443713,17]
arms = rec["unclosed_state_one_arms"]
L,U,D = arms[0][2:]
assert all(r[0] == 1 and r[2:] == [L,U,D] for r in arms)
assert [r[1] for r in arms] == [[31],[29,31],[31,29],[31,31],
                               [31,32],[32,31],[31,33]]
B,M = rec["B"], stock[31]
assert M*(3**152+1)*(3**136+1)*149873 == (3**2584+1)*(3**8+1)
cut = {int(r):v for r,v in rec["carry"].items()}
orders = {29:2448,31:5168,32:7344,33:8208}
R = {o:[r for r in range(1,D,gcd(D,t)) if gcd(r,D)==1
        and r%32==(1 if r%3==1 else 17)] for o,t in orders.items()}

def first(lo,r,m):
    return lo+(r-lo)%m

def floor(o,r):
    return first(max(B,1+cut.get(r,0)) if o==31 else B,r,D)

mixed, small = [], set()
for _,(o,v),*rest in arms[1:]:
    rows = [(x,floor(o,x),floor(v,y)) for x in R[o] for y in R[v]
            if x*y%D==L%D]
    if o!=v:
        mixed.append(min(a*b-U for x,a,b in rows))
    else:
        small.update(x%93024 for x,a,b in rows if a*a<=U and a*b<=U)
assert mixed == [13584238317130176]*5
assert small == {25841,31009,56849,62017}

def unit_product(a,b,d):
    n = max(0,(b-a)//d+1)
    z = 1
    for j in range(0,n,128):
        z = z*prod(range(a+j*d,a+min(j+128,n)*d,d))%M
    assert gcd(z,M)==1
    return n

assert [unit_product(first(B,r,93024),isqrt(U),93024)
        for r in sorted(small)] == [2845361,2845361,2845362,2845362]

head = "3db32ad09d58e2e614478c3efa588c4c4805144e"
f = "lean-q6c-native-f34-signed-control/"
env = {"__name__":"archive"}
exec(read(head,f+"export_f34.py",
          "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e"),env)
ctrl = loads(read(head,f+"upstream-3337-receipt.json",env["RECEIPT_DIGEST"]))
archive = loads(read("34e9a45740dab59c18303239e30d568f2b555aa5",
                     "d13-true-qp3-f20-fixed-u-closure/pinned-parent.json", "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"))
with TemporaryDirectory() as work:
    path = Path(work)/"archive.zip"
    path.write_bytes(b64decode("".join(archive["base64"]),validate=True))
    d = env["compute"](env["fields"](path),ctrl)

E = rec["denominator"]*443713
Q,rem = divmod(d["N"],E)
assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
EL,EU = rec["height"]
assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
C,K,V = d["sigma"]+52*d["A"],13*d["F"]*d["G"]*E,d["g"]*Q
p = 53
assert gcd(M,p)==1
P = lambda x:C*x*x-(V-K*x*x)**2
dp = lambda x:2*C*x+4*K*x*(V-K*x*x)
roots = [x for x in range(1,p) if P(x)%p==0]
assert roots==[2,13,40,51] and [dp(x)%p for x in roots]==[10,41,12,43]
for j in range(1,6):
    m = p**j
    roots = [x+m*((-P(x)//m)*pow(dp(x),-1,p)%p) for x in roots]
m = p**6
assert roots==[15011514945,18719934231,3444426898,7152846184]
for x in roots:
    assert P(x)%m==0
    a = L+D*((x-L)*pow(D,-1,m)%m)
    assert unit_product(a,U,D*m)==1072811

u = 308551685218576397240849
assert L<=u<=U and (u-L)%D==0 and P(u)%p**8==6*p**7
Tnum = V-K*u*u
assert Tnum>0 and gcd(M,u)==1 and d["N"]%(E*u)!=0
assert (d["sigma"]-d["L0"]**2)*u*u<=Tnum*Tnum<=(d["sigma"]-d["L1"]**2)*u*u
assert d["t0"]*u<=V<=d["t1"]*u
assert d["V0"]*u<=V+K*u*u<=d["V1"]*u
print("PASS: five mixed ranges, four (31,31) product blocks, four depth-six CRT blocks and one projected depth-seven control")
