import sys
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, isqrt, lcm
from pathlib import Path

tree = Path(sys.argv[1]).resolve()

def pin(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest, path
    return data

ns = {}
exec(pin(tree/"a303656-codex-audit/updates/wave-309/sources/2458/guards.py",
    "93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"), ns)
ln = ns["ln"]
H = 27225
phi = list(range(257))
for p in range(2,257):
    if phi[p] == p:
        for j in range(p,257,p):
            phi[j] -= phi[j]//p

S, I = 0, F(1,257)
C = F(251,1782)+(ln(F(11,10))[1]+2*(ln(F(257))[1]+1))/257
for j in range(1,257):
    S += phi[j]
    L = F(1099,1000)*S+F(j,H)
    assert L > 1
    w = F(1,j*(j+1))
    C += F(ceil(10**30*w*ln(L)[1]),10**30)
    I += w/L
D = F(7*34215,10)*I
assert (ceil(C*1000),ceil(D)) == (1370,13625)
assert (ceil(C*10**12),ceil(D*10**12)) == (
    1369520238488,13624806995210937)
assert F(13625,H)+F(137,100) < 3
assert F(161,100)+F(7*34215,10*10000) < F(41,10)
assert ln(F(41,10))[1]+F(1255,8019)+2 < F(18,5)
assert ln(F(10000))[0] > 9

rows = (
    (67630081,211344,301920,(2,3,7,17,37),(2,3,5,17,37),2113440,True),
    (67109123,193957,67109122,(193957,),(2,173,193957),67109122,False),
)
for p,a,b,fa,fb,h,eligible in rows:
    assert p>2**26 and H<a<b and a<=2**19
    assert (b<=2**19) == eligible
    assert all(p%d for d in range(2,isqrt(p)+1))
    for base,k,fs in ((3,a,fa),(5,b,fb)):
        n = k
        for q in fs:
            assert n%q==0 and all(q%d for d in range(2,isqrt(q)+1))
            while n%q==0:
                n //= q
        assert n==1 and pow(base,k,p)==1
        assert all(pow(base,k//q,p)!=1 for q in fs)
    assert lcm(a,b)==h

s = pin(tree/"a303656-stage-L20-ranked/replay_L20_cofactor_exclusion.py",
        "a55e0969e8410a0d492d107d480ce65d6eee611c4a0cfc3dbe76d213a78cea25").decode()

def swap(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)

for old,new in (
    ("423372148090689461","375777805562546620"),
    ("""(1491240697820312,421159920889068,170974174753790,
        83534669414222,45901298494245,27401606141919,
        17408181819862,11611158217153,8031159464900,135988692061)""",
     """(1364007000847150,386810434928669,157307397748537,
        76933350223956,42300704313281,25263283122636,
        16054912836514,10711199977306,7410107674759,125113924325)"""),
    ("421094749234981929","373690882056949487"),
    ("453173040906427057","405769173728394615"),
    ("""gm=(ln(F(a))[1]+3)/iroot(a*a,3)
            if a<=2**19:
                gm=max((ln(F(a))[1]+3-F(2155,1000))/iroot(a*a,3),
                       (ln(F(2**19))[1]+3)/iroot(2**38,3))""",
     """am=ln(F(a+13625))[1]+F(137,100)
            gm=am/iroot(a*a,3)
            if a<=2**19:
                gm=max((am-F(2155,1000))/iroot(a*a,3),
                       (ln(F(2**19+13625))[1]+F(137,100))/iroot(2**38,3))"""),
    ("num=ln(x)[int(upper)]+3","num=ln(x+13625)[int(upper)]+F(137,100)"),
    ("flat=(ln(F(2**19))[int(upper)]+3)",
     "flat=(ln(F(2**19+13625))[int(upper)]+F(137,100))"),
    ('("82112039681070223","82079921958431193")',
     '("78948798914716660","78916681192077629")'),
):
    s = swap(s,old,new)
exec(compile(s,"<cyclotomic-cofactor replay>","exec"),{"__name__":"audit"})
