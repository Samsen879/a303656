from ast import literal_eval
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
pins = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py": "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py": "5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d",
}
for name,digest in pins.items():
    assert sha256((root/name).read_bytes()).hexdigest()==digest
src=run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F,I=(src[key] for key in "B C A S E F I".split())
P,Q=F[-2:]
m=22610
atoms=run_path(str(root/"compact_origin_certificate.py"))["atoms"]
plus=[(int(q,16),c) for q,c in literal_eval((root/"compact_stock.txt").read_text())]
pivot=16*13*73*P*Q
assert pivot*C*prod(q**c for q,c in atoms)==A
assert C*prod(q**c for q,c in plus)==S
ref=int(src["axes"][0]["a_hex"],16)

def component(i,items):
    out=1
    for q,c in items:
        i,e=divmod(i,c+1)
        out*=q**e
    assert not i
    return out

def case(ell,j1,j2,k,i1,i2,anchor,tag,signs,rows_expected,digest):
    d=component(j1,plus[:19])*component(j2,plus[19:])*3**ell
    menu=atoms[:34 if anchor is None else 44]
    split=len(menu)//2
    free=prod(q**c for q,c in menu)
    if anchor is None:
        base=ref//gcd(ref,free)
    else:
        h,e,f,g=anchor
        K=13*2**h*73**e*P**f*Q**g
        base=(ref//gcd(ref,pivot*free))*K
    a=base*component(i1,menu[:split])*component(i2,menu[split:])*3**k
    b,rem_a=divmod(A,a)
    t,rem_d=divmod(S,d)
    assert 0<k<m and ell in (0,m) and rem_a==rem_d==0
    assert a%(3**(k+1)) and d%(3**(ell+1))
    assert pow(d,76,Q)==pow(S*pow(13,-1,Q),38,Q)
    L,R=b-13*a,t-13*d
    x,xr=divmod(3*L+2*R,26)
    y,yr=divmod(3*R-2*L,26)
    assert xr==yr==0 and (6*x-4*y,4*x+6*y)==(L,R)
    U=B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+b*b+t*t
    assert (U%64,U%3)==(27,2)
    assert (U%P,U%Q)==(signs[0]%P,signs[1]%Q)
    assert U%2**32==tag and sha256(format(U,"x").encode()).hexdigest()==digest
    H,n=25+B*B,25+U*U
    assert H<n<=2*H
    def mul(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)
    g=mul(x,y,x+3*a+2*d,y-2*a+3*d)
    z=mul(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(v*v for v in g)==U*U-B*B
    assert sum(v*v for v in z)==U*U-C*C
    assert tuple(v-u for u,v in zip(g,z))==(24*a*d,10*a*d)
    rows=[]
    for j,p in enumerate(F,1):
        q=p*p
        rr=[(pow(U,2,q)-pow(3,e,q))%q for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
            rows.append(p)
    assert tuple(rows)==rows_expected
    assert all(pow(U,2,p)!=pow(3,e,p) for p,e in product(I,E))
    print("PASS",ell,k,tag,tuple(rows),10**18*n//H)
    return n

data = [
    (0,587364,139218,17,84681,1057,None,2248739291,(307867,1),(Q,),
     "eaab07dea06bdba2479f7d63cca35756fd1905f50e633ebaee35fa15e0b9da10"),
    (m,667361,110812,8,117915,4678,None,1555109659,(120886,1),(Q,),
     "d5c0cfe47502d1d1087b422756a7eeb6476a655eaa694546e04bab152f5cbf2a"),
    (0,587364,139218,8,815214,3496811,(3,1,0,0),3846546331,(-1,-1),(P,Q),
     "2129e6c1bad565c72b89f010ce2d792b0f813b743ba27a71cc34c60f1ec3a938"),
    (m,667361,110812,24,1253513,1025819,(3,0,0,0),1006844955,(1,1),(P,Q),
     "67be07884aa431ab4e0b55d9c81f82af624fa910f79b4764cf8404374d53ba91"),
]
assert len({case(*row) for row in data})==4
