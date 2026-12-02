"""Compute residual words by norm determinants instead of field powering."""
from itertools import combinations_with_replacement
from math import comb, prod
from pathlib import Path
from sympy import Poly, Symbol

source = Path("sources/2025/rank7_theta_trace_corestriction.py")
native = {}
exec(compile(source.read_text().split("assert sha256(','.join")[0],str(source),"exec"),native)
t,G,J=(native[k] for k in ("t","G","J"))
Jx = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7)) for i in range(7)]
X = Symbol("X")

def det(cols):
    if len(cols)==1:
        return cols[0][0]
    a,b=cols[:2]
    if len(cols)==2:
        return a[0]*b[1]-a[1]*b[0]
    c=cols[2]
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-c[(i+1)%3]*b[(i+2)%3]) for i in range(3))

def counts(p):
    squares={x*x%p for x in range(1,p)}
    chars={x:0 if not x else (1 if x in squares else -1) for x in range(p)}
    def poly(a):
        return Poly.from_list(a[::-1], X, modulus=p)
    T,g,j=poly([-t,1]),poly(G),poly(Jx)
    H=-T*g*j
    gs,js=([[b.monic() for b,e in f.factor_list()[1] if e==1] for f in (g,j)])
    assert H.gcd(H.diff()).degree()==0
    def coefficients(f):
        return tuple(int(c)%p for c in reversed(f.all_coeffs()))
    branches=[T]+gs+js
    B=[coefficients(b) for b in branches]
    special={coefficients(b):coefficients(-H.exquo(b)) for b in branches}
    Hs=coefficients(H)
    target={s:tuple([(-1)**b.degree() for b in gs]+[s**b.degree() for b in js])
            for s in (1,-1)}
    assert target[1]!=target[-1]
    def norm(f,h):
        d=len(f)-1
        def shift(v):
            lead=v[-1]
            return tuple((w-lead*c)%p for w,c in zip((0,)+v[:-1],f))
        v=(0,)*d
        for c in reversed(h):
            z=shift(v)
            v=((z[0]+c)%p,)+z[1:]
        cols=[v]
        for _ in range(d-1):
            cols.append(shift(cols[-1]))
        return chars[det(cols)%p]
    def tagged(f):
        h=norm(f,Hs)
        if h<0:
            return h,()
        word=[norm(f,special[b]) if f==b else
              (-1)**((len(f)-1)*(len(b)-1))*norm(f,b) for b in B]
        return h,tuple(c*word[0]**((len(b)-1)%2) for c,b in zip(word[1:],B[1:]))
    stats=[[0]*3 for _ in range(5)]
    def accumulate(kind,units):
        stats[kind][0]+=1
        result=tuple(prod(cs) for cs in zip(*units))
        for k,s in enumerate((1,-1),1):
            if result==target[s]:
                stats[kind][k]+=1
                return s
    lin=[tagged((-r%p,1)) for r in range(p)]
    passing=[(r,s) for r,(h,w) in enumerate(lin) if h>=0
             for s in (1,-1) if w==target[s]]
    assert passing=={23:[],31:[(20,-1)],47:[(37,1)]}[p]
    split=[]
    for a,b,c in combinations_with_replacement(range(p),3):
        if a==b==c:
            if lin[a][0]>=0:
                accumulate(4,[lin[a][1]])
        elif a==b or b==c:
            u=a if b==c else c
            if lin[u][0]>=0:
                accumulate(3,[lin[u][1]])
        elif all(lin[u][0]>=0 for u in (a,b,c)):
            s=accumulate(2,[lin[u][1] for u in (a,b,c)])
            if s:
                split.append(((a,b,c),s))
    if p==31:
        assert split==[((5,12,17),-1)]
    for b in range(p):
        for a in range(p):
            if chars[(b*b-4*a)%p]==-1:
                h,w=tagged((a,b,1))
                if h>=0:
                    for hl,wl in lin:
                        if hl>=0:
                            accumulate(1,[w,wl])
        for c in range(p):
            reducible={(-r*(r*r+c*r+b))%p for r in range(p)}
            for a in set(range(p))-reducible:
                h,w=tagged((a,b,c,1))
                if h>=0:
                    accumulate(0,[w])
    return stats

expected={23:[[1979,16,9],[2144,19,17],[560,3,3],[352,0,0],[16,0,0]],
          31:[[5004,10,3],[3568,8,6],[560,0,1],[480,0,30],[16,0,1]],
          47:[[17277,529,548],[17094,560,502],[5456,191,151],[1518,46,0],[33,1,0]]}
for p,rows in expected.items():
    exact=counts(p)
    assert exact==rows,(p,exact)
    print(p,exact,flush=True)
assert prod(p**6 for p in expected)==1416199141317636315306772561
