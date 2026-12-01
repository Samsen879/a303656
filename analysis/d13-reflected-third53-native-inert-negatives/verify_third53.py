from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile
import sys

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
verify=root/"verify_joint_controls.py"
if verify.is_file():
    ns=run_path(str(verify))
else:
    with ZipFile(sys.argv[2]) as z:
        code=compile(z.read("verify_joint_controls.py"),"verify_joint_controls.py","exec")
    ns={}
    exec(code,ns)
A,B,C,S,E,F,I,P,Q,atoms,plus,ref,component,data=(
    ns[k] for k in "A B C S E F I P Q atoms plus ref component data".split())
m=22610
A0=A//C
V=isqrt(2*B*B+25)
H=26*(V-B)
pivot=16*13*73*P*Q
menu=atoms[:44]
free=prod(q**c for q,c in menu)
base=ref//gcd(ref,pivot*free)
ob,rem=divmod(A0,pivot*free*base)
assert not rem and len(atoms[44:])==124
assert all(c==1 for _,c in atoms[44:])


extra=atoms[44:48]
assert extra==[(54163,1),(61561,1),(68477,1),(78031,1)]
base48=ob//gcd(ob,prod(q for q,c in extra))
assert A0%(pivot*free*prod(q for q,c in extra)*base48)==0

def local(ell,i,j):
    d=component(i,plus[:19])*component(j,plus[19:])*3**ell
    t,r=divmod(S,d)
    assert not r
    sizes=[]
    for j,p in enumerate(F[:5],1):
        A1=A%p
        R=(169*d*d+t*t)%p
        expected=[bool((i&j).bit_count()%2) for i in range(1,8)]
        assert expected==[pow(3,e,p)==1 for e in E]
        out=0
        for reversed_axis in ((False,True) if A1==0 else (False,)):
            for u in range(1,p):
                v=A1*pow(u,-1,p)%p
                a,b=(v,u) if reversed_axis else (u,v)
                if (169*a*a+b*b+R)%p in (26%p,-26%p):
                    out+=1
        sizes.append(out)
    assert sizes=={0:[0,0,0,8,0],m:[4,4,0,4,4]}[ell]
    print("LOCAL",ell,sizes)
    return d,t

local(0,587364,139218)
d,t=local(m,667361,110812)
p=53
p2=p*p
R=(169*d*d+t*t)%p2
assert R==974 and A%p==7
bad_digits={}
residues={1,25,28,52}
for u in range(1,p):
    if (169*u*u+(A*pow(u,-1,p))**2+R)%p==26:
        assert u in residues
    else:
        assert u not in residues
for a0 in sorted(residues):
    x=(169*a0*a0+(A*pow(a0,-1,p2))**2+R)*pow(26,-1,p2)%p2
    slope=2*(169*a0-A*A*pow(a0,-3,p))*pow(26,-1,p)%p
    assert x%p==1 and slope
    bad=[]
    for i,e in enumerate(E,1):
        if (i&5).bit_count()%2:
            z=(x*x-pow(3,e,p2))%p2
            assert z%p==0
            bad.append(-(z//p)*pow(2*x*slope,-1,p)%p)
    assert len(set(bad))==4
    bad_digits[a0]=sorted(bad)
assert bad_digits=={1:[0,7,24,46],25:[9,10,26,42],28:[10,26,42,43],52:[6,28,45,52]}
assert pow(3,50388,p2)==1432
print("P53",bad_digits)

cases=[
    (1,9,29531,3211158,22592,3095242075,
     ((1,7),(1,11),(3,7),(5,7),(5,11),(7,7)),
     "10cb4ed70f92ad153c017baafc42585125741c35a74fed568af390bcaea6f7c0"),
    (0,8,5036098,1830741,22567,4256972443,((1,11),(5,11)),
     "3bbb1ec7528ff93832b1b7805fcda592d086a7667e1d258693f619da18a23a98"),
]
for e,mask,i,j,k,tag,fail,digest in cases:
    K=13*2*73**e*P*Q
    dd=prod(q for h,(q,_) in enumerate(extra) if(mask>>h)&1)
    a=base48*K*dd*component(i,menu[:22])*component(j,menu[22:])*3**k
    b,rem=divmod(A,a)
    assert not rem and 0<k<m and a%(3**(k+1))
    assert a&-a==2 and all(a%p==0 and a%p**2 and b%p for p in (P,Q))
    L,R=b-13*a,t-13*d
    x,rx=divmod(3*L+2*R,26)
    y,ry=divmod(3*R-2*L,26)
    assert rx==ry==0 and (6*x-4*y,4*x+6*y)==(L,R)
    U=B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+b*b+t*t
    assert (U%64,U%3)==(27,2) and B<U<=V
    assert (U%53,U%P,U%Q)==(1,1,Q-1)
    assert U%2**32==tag and sha256(format(U,"x").encode()).hexdigest()==digest
    def mul(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)
    G=mul(x,y,x+3*a+2*d,y-2*a+3*d)
    K=mul(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(w*w for w in G)==U*U-B*B and sum(w*w for w in K)==U*U-C*C
    assert tuple(v-u for u,v in zip(G,K))==(24*a*d,10*a*d)
    rows=[]
    for j,p in enumerate(F,1):
        rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
            rows.append(p)
    assert rows==[53,P,Q]
    fail1=tuple((i,p) for i,e in enumerate(E,1) for p in I if pow(U,2,p)==pow(3,e,p))
    assert fail1==fail and (1,11) in fail1
    print("REJECT",tag,a%(53*53),U%7,U%11,10**18*(25+U*U)//(25+B*B),rows,fail1)
