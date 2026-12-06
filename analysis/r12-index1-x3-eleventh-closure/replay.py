from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from math import comb, prod
from pathlib import Path
import sys

prev, *args = sys.argv[1:]
P = {"__name__": "__main__", "__file__": prev}
saved = sys.argv
try:
    sys.argv = [prev, *args]
    with redirect_stdout(StringIO()):
        exec(compile(Path(prev).read_bytes(), prev, "exec"), P)
finally:
    sys.argv = saved

p,F,add,digit,frame,raw,nodes,T,R,E,step,ninth,carry,fix9,heads10,normal = (
    P[k] for k in ("p","F","add","digit","frame","raw","nodes","T","R","E",
                   "step","ninth","carry","fix9","heads10","normal"))
W9 = P["P"]
v0,qinfo,nth = (W9[k] for k in ("v0","qinfo","nth"))
assert p==11

C = {}
def eval_row(coeff, point):
    return sum(prod(comb(x,y) for x,y in zip(point,a))*c
               for a,c in coeff.items()) % p**11

for s,*v in sorted(nodes((1,2,2,2,2,2),10),key=sum):
    f,_ = raw(3,s,v,11)
    C[s,*v] = (f[5]-eval_row(C,(s,*v))) % p**11
    assert f[5]%p**10 == P["val"](s,tuple(v))[5]
assert len(C)==672 and all(c%p**8==0 for c in C.values())

@lru_cache(None)
def coeff_at(s):
    D = {}
    for (i,*a),c in C.items():
        a = tuple(a)
        D[a] = (D.get(a,0)+comb(s,i)*c) % p**11
    return D

def row31(s,v):
    return eval_row(coeff_at(s),v)

expected = {(0,6,2):8,(5,4,1):6,(6,0,4):10,(6,8,2):8,
            (0,2,0):7,(7,10,0):2,(9,7,0):7}

for (s,r,y),wanted in expected.items():
    q,d = qinfo(3,s)
    assert d==0
    js = (step(1,4),) if (s,r,y)==(6,8,2) else range(p)
    for j in js:
        v = v0(3,s,q,r,j)
        for direction in (T,R,E):
            values = [row31(s,add(v,direction,i))//p**8%p
                      for i in range(5)]
            # 12 times the derivative of a quartic at zero.
            assert sum(a*b for a,b in
                       zip((-25,48,-36,16,-3),values))%p==0

        if y and P["simple"][s,r,y]==0:
            for l,m in nodes((1,1),2):
                assert row31(s,nth(s,r,j,y,l,m))==wanted*p**10
        else:
            if y:
                l = step(carry(s,ninth(s,r,y,j))[1],P["simple"][s,r,y])
            else:
                c,a,b = P["Z"][s,r]
                l = step(c+a*j,b)
            for m in range(3):
                assert row31(s,nth(s,r,j,y,l,m))==wanted*p**10
    print("veto",s,r,y,wanted)

def tenth(s,r,y):
    if y:
        slope = P["simple"][s,r,y]
        l = step(carry(s,ninth(s,r,y,0))[1],slope)
        v = ninth(s,r,y,0,l)
        v = fix9(s,add(v,T,p**3*step(carry(s,v)[0],y)))
    else:
        _,b,a = P["zero"][s,r,y]
        k = step(carry(s,ninth(s,r,y,0))[1],b)
        v = ninth(s,r,y,0,0,0,k)
        u = step(carry(s,v)[0],a)
        v = ninth(s,r,y,0,0,0,k,u)
    assert not any(carry(s,v))
    return normal(s,heads10(s,v,5),6)

for s,r,y in ((0,6,2),(0,2,0)):
    v = tenth(s,r,y)
    f,x = raw(3,s,v,10)
    assert not any(f) and not any(F(x,p**10))
    cols,c = digit(x,10)
    assert c[31]==expected[s,r,y]
    assert frame(list(zip(*cols)))[1]([-a for a in c]) is None
    print("control",s,r,y,v,x,c[31])

print("N11",0)

