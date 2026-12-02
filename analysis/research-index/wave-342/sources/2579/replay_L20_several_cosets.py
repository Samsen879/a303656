import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, lcm
from pathlib import Path

H, Z = 27225, 2**26
U, C = 7*H, F(487,200)
A0, M0 = F(199,250), F(399,250)
assert F(39,25)**2 < C and F(39,25)*165 > 250
assert H > 30**3 and U < 10000**2 and U < 437**2
assert U*437/(A0*F(39,25)) < Z and F(8,5)*U < Z
assert 1/(A0*M0)+F(8,5)/(1-F(2,75)) < C
assert F(4,3)**2*C**3 < F(51,10)**2
assert F(43,2)**3 < 10000 and F(51,10)/F(43,2) < F(6,25)
assert F(6,25)**6*U < F(2407,1000)**6

p,a,b,h = 72737089,77052,38526,77052
assert p>Z and H<a and 10000<b and lcm(a,b)==h<U
assert all(p%d for d in range(2,isqrt(p)+1))
assert all(6421%d for d in range(2,isqrt(6421)+1))

def profile(base,k):
    assert pow(base,k,p)==1 and all(pow(base,k//q,p)!=1 for q in (2,3,6421))
    assert k//6421 in (6,12)
    out = Counter()
    x = 1
    for _ in range(1,k):
        x = x*base % p
        out[pow(x-1,h,p)] += 1
    return out

X,Y = profile(3,a),profile(5,b)
assert (len(X),len(Y),max(X.values()),max(Y.values()))==(944,944,126,72)
assert (sum(x*x for x in X.values()),sum(y*y for y in Y.values()))==(
    6433501,1646653)
assert sum(x*Y[t] for t,x in X.items()) == 3212667
assert sum(x*y for x,y in zip(sorted(X.values(),reverse=True),
                              sorted(Y.values(),reverse=True))) == 3247762

def swap(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_L20_cyclotomic_cofactor.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest()==(
    "b43bc73d13d0ec59c3d96605bfde164945ffc0c34607317f783ec4a5ab51bade")
s = raw.decode()
for old,new in (
    ("375777805562546620","296393318913945052"),
    ("""(1364007000847150,386810434928669,157307397748537,
        76933350223956,42300704313281,25263283122636,
        16054912836514,10711199977306,7410107674759,125113924325)""",
     """(610412199560590,187354981059239,80323211936589,
        0,0,0,16054912836514,10711199977306,7410107674759,125113924325)"""),
    ("373690882056949487","295480927186975730"),
    ("405769173728394615","327559218858420858"),
    ('("78948798914716660","78916681192077629")',
     '("73652879513998205","73620761791359174")'),
):
    s=swap(s,old,new)

offold = "row=gm*(w-w*w/2+w*w*w/3)/iroot(h*h,3)"
offnew = """N=10**13
            dom=7*H
            if h<=dom:
                vh=max(F(240*N,2407*isqrt(h*N*N)),F(N,iroot(dom*dom*N**3,3)))
            else:
                vh=F(N,iroot(h*h*N**3,3))
            row=gm*(w-w*w/2+w*w*w/3)*vh"""
gapkey = "    for j in range(1, 11):"
gapnew = """    def price(x, upper):
        dom=F(7*H)
        t=0 if upper else 1
        if x<=dom:
            return max(F(240,2407)/root(x,2)[t],1/root(dom*dom,3)[t])
        return 1/root(x*x,3)[t]
    for j in range(1, 11):"""
extra = (
    f"s=swap(s,{gapkey!r},{gapnew!r})\n"
    's=swap(s,"1/root(right*right, 3)[1]-1/next_power_lo",'
    '"price(right,False)-price(F((j+1)*H),True)")\n')
slot = "s = swap(s,step,add+step)"
end = 'exec(compile(s,"<cyclotomic-cofactor replay>","exec"),{"__name__":"audit"})'
s = swap(s,end,
    f"s=swap(s,{offold!r},{offnew!r})\n"
    f"s=swap(s,{slot!r},{('add='+repr(extra)+'+add'+chr(10)+slot)!r})\n"+end)
exec(compile(s,"<multi-coset replay>","exec"),{"__name__":"audit"})
