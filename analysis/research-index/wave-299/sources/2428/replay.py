from ast import literal_eval
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
from runpy import run_path

from sys import argv
assert len(argv)==2, "usage: replay.py STOCK_DIR"
root = Path(argv[1]).resolve()
pins = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py": "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py": "5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d",
}
for name, digest in pins.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest
q = run_path(str(root / "verify_axes.py"))
B, C, A, S, E, F, I = [q[k] for k in "B C A S E F I".split()]
V = isqrt(2*B*B+25)
assert 7*V < 10*B and B > 25*C
minus = run_path(str(root / "compact_origin_certificate.py"))["atoms"]
plus = [(int(x,16), k) for x,k in
        literal_eval((root / "compact_stock.txt").read_text())]

def div(x,y):
    z,r = divmod(x,y)
    assert r == 0
    return z

def axes(a,d):
    return a,d,div(A,a),div(S,d)

def read(z, tag, head, mod3, height, rows, inert):
    a,d,b,t = z
    assert (a*b,d*t) == (A,S)
    L,R = b-13*a,t-13*d
    x,y = div(3*L+2*R,26),div(3*R-2*L,26)
    U = B+2*(x*x+y*y)
    assert 26*U == 169*(a*a+d*d)+b*b+t*t
    def gaussian(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)
    G = gaussian(x,y,x+3*a+2*d,y-2*a+3*d)
    H = gaussian(x+3*a,y-2*a,x+2*d,y+3*d)
    assert (sum(c*c for c in G),sum(c*c for c in H)) == (U*U-B*B,U*U-C*C)
    assert tuple(h-g for g,h in zip(G,H)) == (24*a*d,10*a*d)
    assert (U%2**32,U%64,U%3,B<U<=V) == (tag,head,mod3,height)
    got = []
    for j,p in enumerate(F,1):
        cells = [(U*U-pow(3,e,p*p))%(p*p) for e in E]
        if all(c and (c%p==0)==bool((i&j).bit_count()&1)
               for i,c in enumerate(cells,1)):
            got.append(p)
    assert tuple(got) == tuple(rows)
    assert tuple((p,i) for p in I for i,e in enumerate(E,1)
                 if (U*U-pow(3,e,p))%p==0) == inert
    return U

orig = [axes(int(r["a_hex"],16),
             r["q"]*3**h*prod(q["phi_at_3"](j) for j in r["J"]))
        for r,h in zip(q["axes"],(19486,21179))]
for i,z in enumerate(orig):
    a,d,b,t = z
    U = read(z,(1694572635,337744603)[i],27,2,True,F,())
    if i == 0:
        other = (3*a,3*d,div(b,3),div(t,3))
    else:
        other = (div(a,3),div(d,3),3*b,3*t)
    W = read(other,(3908287115,2097386507)[i],11,0,False,(),())
    low, high, yl = (U,W,z) if i == 0 else (W,U,other)
    assert 26*(9*high-low) == 80*169*(yl[0]**2+yl[1]**2)

def move(x,N,stock,up,down):
    assert set(up).isdisjoint(down)
    assert all(stock[i][1] == 1 for i in up+down)
    u,v = [prod(stock[i][0] for i in ids) for ids in (up,down)]
    assert x%v == 0 and div(N,x)%u == 0
    return div(x*u,v)

a0,d0,_,_ = orig[0]
a0 = div(a0,956353)
for k,up,down,pu,pd,tag,head,ok,rows,bad in (
    (0,(65,),(0,),(14,17),(4,30,32),119731931,27,False,(),
     ((11,1),(11,5),(31,1),(31,5))),
    (1,(65,),(0,),(14,17),(4,30,32),3435853003,11,False,(),
     ((7,1),(7,3),(7,5),(7,7))),
    (0,(9,20,100),(101,),(14,17),(4,30,32),2618173531,27,True,(29,53),()),
    (1,(16,20,23),(37,),(3,11,12),(30,32),3750764059,27,True,(73,29,53),()),
):
    a = move(a0,A,minus,up,down)*3**k
    d = move(d0,S,plus,pu,pd)*3**(22609+k-19486)
    assert div(a,3**k)%3 and div(d,3**(22609+k))%3
    U = read(axes(a,d),tag,head,2,ok,rows,bad)
    if not ok:
        assert 252*U >= 373*B
    print(tag, (k,22609+k), rows)
