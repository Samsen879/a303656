from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile
import sys

# Argument is a directory containing the pinned fixture inputs. The archived
# verifier is used if the verifier has not been extracted into that directory.
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
verify=root/"verify_joint_controls.py"
if verify.is_file():
    ns=run_path(str(verify))
else:
    archive=Path(sys.argv[2])
    with ZipFile(archive) as z:
        code=compile(z.read("verify_joint_controls.py"),"verify_joint_controls.py","exec")
    ns={}
    exec(code,ns)
A,B,C,S,E,F,I,P,Q,atoms,plus,ref,component,data=(
    ns[k] for k in "A B C S E F I P Q atoms plus ref component data".split())
m=22610
V=isqrt(2*B*B+25)
H=26*(V-B)
N=32*879*69757
crt=[N//p*pow(N//p,-1,p) for p in (32,879,69757)]
def logs(g,n,p):
    z=1
    out={}
    for i in range(n):
        out[z]=i
        z=z*g%p
    return out
def dlog(g,n,p):
    w=isqrt(n)+1
    tab=logs(g,w,p)
    step=pow(g,-w,p)
    def f(x):
        z=x%p
        for i in range(w):
            j=tab.get(z)
            if j is not None:
                e=(i*w+j)%n
                assert pow(g,e,p)==x%p
                return e
            z=z*step%p
        raise ValueError(x%p)
    return f
lp,lq=dlog(49,(P-1)//2,P),dlog(4,(Q-1)//2,Q)
l13=logs(2,12,13)
l16={s*3**i%16:i for i,s in product(range(4),(1,-1))}
assert (lp(9),lq(9),l13[3],l16[3])==(126576,2162467,4,1)
W=[(lp(q*q),lq(q*q),l13[q%13],l16[q%16]) for q,c in atoms]
def signature(v):
    x,y,r,w=v
    return ((crt[0]*(x-16*y)+crt[1]*x+crt[2]*y)%N,r%4,(y-w)%2)
def code(j,e,p):
    return (j*4+e)*2+p
def sub(x,y):
    return code((x//8-y//8)%N,(x//2-y//2)%4,(x^y)&1)
def sumcode(a,b):
    return code((a//8+b//8)%N,(a//2+b//2)%4,(a^b)&1)
def phase(v):
    x,y,r,w=v
    assert x%14064==y%69757==r%4==0
    a=x//14064*pow(9,-1,34)%34
    b=y//69757*pow(31,-1,38)%38
    assert (a-b)%2==0
    h=a+34*((b-a)//2*9%19)
    h+=646*((r//4-h)%3)
    if h%4!=w%4:
        h+=1938
    assert (h%34,h%38,h%3,h%4)==(a,b,(r//4)%3,w%4)
    return h
def band(D,budget):
    j=isqrt(budget)
    w=j*j+52*D
    r=isqrt(w)
    return (r+(r*r<w)-j+25)//26,(r+j)//26

def native(a,d):
    b,ra=divmod(A,a)
    t,rd=divmod(S,d)
    assert not ra and not rd
    L,R=b-13*a,t-13*d
    x,r=divmod(3*L+2*R,26)
    y,s=divmod(3*R-2*L,26)
    assert r==s==0
    U=B+2*(x*x+y*y)
    assert 26*U==169*(a*a+d*d)+b*b+t*t and (U%64,U%3)==(27,2) and B<U<=V
    def mul(x,y,r,s):
        return 2*(x*r-y*s),2*(x*s+y*r)
    G=mul(x,y,x+3*a+2*d,y-2*a+3*d)
    K=mul(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(t*t for t in G)==U*U-B*B and sum(t*t for t in K)==U*U-C*C
    assert tuple(v-u for u,v in zip(G,K))==(24*a*d,10*a*d)
    rows=[]
    for j,p in enumerate(F,1):
        rr=[(U*U-pow(3,e,p*p))%(p*p) for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2) for i,r in enumerate(rr,1)):
            rows.append(p)
    bad=[(i,p) for i,e in enumerate(E,1) for p in I if pow(U,2,p)==pow(3,e,p)]
    return U,rows,bad


def reflected(origin,cap=10**11):
    ell,j1,j2,k,i1,i2,anchor,tag,signs,_,_=origin
    d=component(j1,plus[:19])*component(j2,plus[19:])*3**ell
    menu=atoms[:44]
    free=prod(q**c for q,c in menu)
    h,e,f,g=anchor
    assert (h,f,g)==(3,0,0)
    K=13*2**h*73**e
    a=ref//gcd(ref,16*13*73*P*Q*free)*K*component(i1,menu[:22])*component(i2,menu[22:])*3**k
    b,t=A//a,S//d
    L,R=band(A,H-(13*d-t)**2)
    assert a*b==A and d*t==S and 13*L<b<13*R
    o=(a//13)*pow(b,-1,13)%13
    # For h=1 after the transfer, r=u/v has odd part +/-7 mod 16.
    # Then c=169r is +/-1 mod 16.
    assert (13*(b//2))%16 in (1,15)
    count=0
    best=None
    physical=[]
    log=[]
    Tmax=cap*(13*R+b)//b
    for sp,sq,s2 in product((1,-1),repeat=3):
        Ds=(P if sp==1 else 1)*(Q if sq==1 else 1)*(16 if s2==1 else 2)
        Dt=(P if sp==-1 else 1)*(Q if sq==-1 else 1)*(16 if s2==-1 else 2)
        if Dt>Tmax:
            continue
        inv=pow(Dt//2,-1,169)
        for side in (1,-1):
            num,den=(13*R+b,13*R-b) if side==1 else (b+13*L,b-13*L)
            J=min(338*cap*den//(Ds*(num+side*den)),
                  2*cap*den//(Ds*(num-side*den)),
                  Tmax*den//(Ds*num))
            branch=0
            for j in range(1,J+1):
                if s2==-1 and j%2==0:
                    continue
                s=Ds*j
                lo=(num*s+den*Dt-1)//(den*Dt)
                hi=min(338*cap-side*s,2*cap+side*s)//Dt
                k0=(-side*(s//2)*inv)%169
                lo+=(k0-lo)%169
                if s2==1 and lo%2==0:
                    lo+=169
                for k in range(lo,hi+1,338 if s2==1 else 169):
                    t0=Dt*k
                    u=(t0+side*s)//338
                    v=(t0-side*s)//2
                    if u%13!=o*v%13 or gcd(u,v)!=1:
                        continue
                    assert (t0+side*s)%338==0 and 0<u<=cap and 0<v<=cap
                    assert u*v%2==1 and u%16 in (7*v%16,9*v%16)
                    assert 169*u%P==sp*v%P and 169*u%Q==sq*v%Q
                    assert L*v<=13*b*u<=R*v and gcd(u*v,13*P*Q)==1
                    branch+=1
                    item=(max(u,v),u,v)
                    if best is None or item<best:
                        best=item
                    if b%v==0 and (a//13)%u==0:
                        w=13*(b//v)*u
                        U,rr,bb=native(w,d)
                        assert (U%P,U%Q)==(signs[0]%P,signs[1]%Q)
                        physical.append((u,v,U%2**32,rr,bb,sha256(format(U,"x").encode()).hexdigest()))
            count+=branch
            log.append((sp,sq,s2,side,branch))
    digest=sha256(repr(log).encode()).hexdigest()
    expected={
        3846546331:(62181,(332021863,4058417,332021863),"9d782a6853f8b3f767271d0f09ac55d64eadc9fd0d3093d3e2d1108a349467aa"),
        1006844955:(35790,(402313557,2199469,402313557),"102564f903ad7174959f312bed9a7d72501bb03142f9b90020fe5ba75f07cac1"),
    }
    assert (count,best,digest)==expected[tag] and not physical
    print("REFLECT_RATIONAL",tag,count,best,physical,digest,flush=True)
    return count,best,physical
for row in data[-2:]:
    reflected(row)
