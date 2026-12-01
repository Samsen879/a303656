from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod

M,N = 46189,11305
b,c = 3**M,3**N
A,B = (b*b-c*c)//2,(b*b+c*c)//2
ds = [d for d in range(1,8722) if 8721%d==0]
ps = (17,97,193,577,769)
depth = (2,1,1,1,1)

def vp(z,p):
    e=0
    while z%p==0:
        z//=p
        e+=1
    return e

assert B%3**(2*N)==0 and B%3**(2*N+1)
for p,e in zip(ps,depth):
    assert all(p%j for j in range(2,isqrt(p)+1))
    assert vp(B,p)==e

@cache
def phi(d):
    z=3**d-1
    for j in range(1,d):
        if d%j==0:
            z,r=divmod(z,phi(j))
            assert r==0
    return z

W,K,E=[],[],[]
def store(n,k):
    e=vp(n,2)
    w=n>>e
    assert B%w==0 and w%3
    if w in W:
        i=W.index(w)
        assert (K[i],E[i])==(k,e)
        return i
    W.append(w)
    K.append(k)
    E.append(e)
    return len(W)-1

L=[store(phi(16*d),8*sum(gcd(j,d)==1 for j in range(1,d+1)))
   for d in ds]
R=[store(3**(8*d)+1,8*d) for d in ds]
extra=set(R)-set(L)
R=sorted(set(L+R))
D=[prod(p**e for p,e in zip(ps,ee))
   for ee in product(*(range(a+1) for a in depth))]
assert len(L)==16 and len(R)==31 and max(E)==1
assert 5600*max(D)<99*3**38 and 99*3**6>5600

@cache
def cop(i,j):
    return gcd(W[i],W[j])==1

@cache
def small_cop(C,i):
    return gcd(C,W[i])==1

@cache
def shift(C,t):
    # 99/700 < C*3^d/2^t < 700/99.
    out=[]
    for d in range(-34,3,4):
        n=C*3**max(d,0)*2**max(-t,0)
        q=3**max(-d,0)*2**max(t,0)
        if 700*n>99*q and 99*n<700*q:
            out.append(d)
    assert len(out)<=1
    return out[0] if out else None

panel=(5,7,11,13,17,19,23,29,31,37,41,43,47)
vs=tuple(vp(A,p) for p in panel)
mods=tuple(p**(a+1) for p,a in zip(panel,vs))
assert mods==(25,49,11,169,17,6859,23,29,31,1369,1681,43,47)
A0=A//3**(2*N)
assert A0%16==0 and A0%32

wheel=[tuple(w%q for q in mods) for w in W]

@cache
def signature(S):
    return tuple(prod(wheel[i][j] for i in S)%q
                 for j,q in enumerate(mods))

@cache
def exponent(e):
    return tuple(pow(3,e,q) for q in mods)

counts=[0]*8
seen=set()
hlimit=isqrt((2834*b*b-1)//1000)
for ell in (1,2):
    for S in combinations(L,ell):
        for T in combinations(R,3-ell):
            if len(set(T)&extra)>1:
                continue
            if not all(cop(i,j) for i,j in combinations(S+T,2)):
                continue
            kl,kr=sum(K[i] for i in S),sum(K[i] for i in T)
            t=sum(E[i] for i in S)-sum(E[i] for i in T)
            lv,rv=signature(S),signature(T)
            for C in D:
                if not all(small_cop(C,i) for i in S+T):
                    continue
                counts[0]+=1
                d=shift(C,t)
                if d is None:
                    continue
                e=d-kl+kr
                if not 0<e<=2*N:
                    continue
                assert e%4==2
                counts[1]+=1
                if e+kl+kr>M+2:
                    continue
                counts[2]+=1
                pe=exponent(e)
                fails=[j for j,q in enumerate(mods)
                       if ((C*lv[j]*pe[j]%q)**2-rv[j]**2)%q==0]
                if any(vs[j]==0 for j in fails):
                    continue
                counts[3]+=1
                if fails:
                    continue
                counts[4]+=1
                X=C*3**e*prod(W[i] for i in S)
                Y=prod(W[i] for i in T)
                x2,y2=X*X,Y*Y
                r,s=abs(x2-y2)//2,X*Y
                if not s<3*r<9*s:
                    continue
                counts[5]+=1
                if (x2+y2)//2>hlimit:
                    continue
                counts[6]+=1
                assert r%16==8
                seen.add((r,s))
                m,n=(X+Y)//2,abs(X-Y)//2
                counts[7]+=A0%m==0 and A0%n==0

assert counts==[102978,34271,34266,19148,16110,12933,12933,0]
assert len(seen)==12880

for e,blocks,expected in ((154,(48,304),()),(298,(144,816),(5,))):
    X=3281*3**e
    Y=prod(phi(d) for d in blocks)
    r,s=abs(X*X-Y*Y)//2,X*Y
    assert B%s==0 and gcd(X,Y)==1 and gcd(r,A)==40
    assert s<3*r<9*s
    assert (r*r+s*s)*(A*A*s*s+B*B*r*r)<=(2*b**4+25)*r*r*s*s
    assert tuple(p for p,q in zip(panel,mods) if r%q==0)==expected
    if expected:
        assert vp(r,5)==3 and vp(A,5)==1
        assert X*pow(Y,-1,125)%125==124
    else:
        assert (r,s) in seen and r.bit_length()==511
print("PASS", counts, len(seen))
