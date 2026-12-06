"""Wave 285 independent exact residue, signed projection and endpoint controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd,isqrt,prod


def subsets(s):
    for k in range(len(s)+1):
        yield from combinations(s,k)


def prime(p):
    return p>1 and all(p%j for j in range(2,isqrt(p)+1))


def ceil_root3(n):
    a,b=0,1<<((n.bit_length()+2)//3)
    while b-a>1:
        mid=(a+b)//2
        if mid**3<n:
            a=mid
        else:
            b=mid
    return b


def coords(k,off,angular=False):
    if angular:
        a,c=10*k+off,10
        j,rem=divmod(a*k**4-3,5)
    else:
        j,rem=divmod((10*k+off)*k**4-3,5)
        a,c=10*k+off+j,10+2*k**4
    b=2*k**4
    assert rem==0 and a*b-j*c==6
    assert a%2 and j%2==c%2==b%2==0
    G=gcd(a,j)
    s,t=a//G,j//G
    M=a*a+j*j
    m=M+c*c+b*b-12
    center=M+F(36,M)-12
    assert m==(a-b)**2+(j+c)**2
    assert m+24==(a+b)**2+(j-c)**2
    H=ceil_root3(m*m)
    assert (H-1)**3<m*m<=H**3
    # Same top row is at the stated depth with either literal endpoint choice.
    for Z in (m,m-H):
        assert m<=3*Z<=3*m
        R=Z-center
        assert R>0 and m**4<R**5<32*m**4
        assert (Z<m<=Z+H)==(Z==m-H)
    assert (F(min(a*a,j*j),M)**10*m<=1)==angular
    return a,j,c,b,G,s,t,M,m


def row_count(p,g,s,t,c,b):
    M=g*g*(s*s+t*t)
    return sum((M+(c+s*x)**2+(b+t*x)**2-12)*
               (M+(c+s*x)**2+(b+t*x)**2+12)%p==0 for x in range(p))


# Compare the discriminant formula against direct row residues, including
# isotropic top directions, shared pivots and both repeated-root branches.
rc=0
for p in (5,13,17,29,37):
    for g,s,t in product((1,3),range(p),range(p)):
        if s==t==0:
            continue
        n=6//g
        if s:
            c,b=0,n*pow(s,-1,p)%p
        else:
            c,b=-n*pow(t,-1,p)%p,0
        A=s*s+t*t
        M=g*g*A
        ans=2 if A%p==0 else 4-int((M*M-36)%p==0)
        assert row_count(p,g,s,t,c,b)==ans
        rc+=1
print("row root and discriminant controls",rc)


# Forced gate forms and exact prime-power root disappearance.
nalloc=0
for ell in (1,5,65,1105,1885):
    pp=tuple(p for p in range(5,ell+1,4) if ell%p==0 and prime(p))
    assert prod(pp)==ell
    for forced in subsets(pp):
        l1=prod(forced)
        l2=ell//l1
        a=l1*((-24*pow(l1,-1,l2))%l2)
        assert a%l1==(a+24)%l2==0 and 0<=a<ell
        u,v=a//l1,(a+24)//l2
        assert l2*v-l1*u==24
        discr=(l2*v+l1*u)**2-4*ell*u*v
        assert discr==576
        for p in (2,3,5,13,17,29,37,89):
            r1=sum((l2*x+u)%p==0 for x in range(p))
            r2=sum((l1*x+v)%p==0 for x in range(p))
            assert (r1,r2)==(int(l2%p!=0),int(l1%p!=0))
            joint=sum((l2*x+u)*(l1*x+v)%p==0 for x in range(p))
            assert joint==(1 if p in (2,3) or ell%p==0 else 2) and joint<p
        nalloc+=1
print("forced CRT allocations, determinant/resultant 24 and fixed discriminant 576",nalloc)


# A toy signed Brun polynomial with actual negative V terms. Expand
# globally by its subsets and compare against staged bin projections.
groups=((0,1,2,3),(4,5,6,7,8),(9,10,11))
cutoffs=(3,5,7)
t=[F(j%3+1,17) for j in range(12)]
z=[F(3,5) if j%3!=1 else F(0) for j in range(12)]
brun={}
for Q in subsets(tuple(range(12))):
    occupancy=[len(set(Q)&set(g)) for g in groups]
    top=sum(n==k for n,k in zip(occupancy,cutoffs))
    if any(n>k for n,k in zip(occupancy,cutoffs)) or top>1:
        continue
    brun[Q]=(-1)**len(Q)
centered={}
for f in subsets(tuple(range(12))):
    centered[f]=prod(z[i]-t[i] for i in f)*sum(
        a*prod(t[i] for i in Q if i not in f)
        for Q,a in brun.items() if set(f)<=set(Q))
assert sum(centered.values())==sum(a*prod(z[i] for i in Q) for Q,a in brun.items())
family=lambda f: bool(set(f)&set(groups[0])) and (
    bool(set(f)&set(groups[1])) or len(set(f)&set(groups[2]))>=2)
glob=sum(val for f,val in centered.items() if family(f))
assert glob != 0
factored=F(0)
for distinguished in (None,0,1,2):
    bins0=[]
    for j,grp in enumerate(groups):
        polys=[F(0)]*(len(grp)+1)
        for Q in subsets(grp):
            valid=(len(Q)==cutoffs[j] if j==distinguished else len(Q)<cutoffs[j])
            if valid:
                for f in subsets(Q):
                    polys[len(f)]+=((-1)**len(Q))*prod(z[i]-t[i] if i in f else t[i] for i in Q)
        bins0.append(polys)
    U,V,W=bins0
    factored+=sum(U[1:])*(sum(V[1:])*sum(W)+V[0]*sum(W[2:]))
assert glob==factored
print("centered multi-bin union with both signed cutoffs passed")


# Evaluate the full signed bin polynomials in the actual v=65536 case.
def eval_uv(values,m):
    # Clear each denominator once across all elementary-symmetric degrees.
    den=1
    es=[1]+[0]*m
    for v in values:
        if not v:
            continue
        a,b=v.numerator,v.denominator
        es=[b*es[0]]+[b*es[k]+a*es[k-1] for k in range(1,m+1)]
        den*=b
    return F(sum((-1)**i*a for i,a in enumerate(es[:m])),den),F(es[-1],den)


bins=(tuple(p for p in range(257,65537,4) if prime(p)),
      tuple(p for p in range(17,257,4) if prime(p)),(5,13))
ps=bins[0]+bins[1]+bins[2]
for phase,off,want in ((73,113,(2,3,4)),(181,383,(2,4,4))):
    a,j,c,b,G,s,t,M,m=coords(702001,off)
    assert m%216==phase and m*(m+24)%65==0
    def value(x):
        return M+(c+s*x)**2+(b+t*x)**2-12
    def I(p,x):
        m0=value(x)
        return m0*(m0+24)%p==0
    nu={p:row_count(p,G,s,t,c,b) for p in (5,13,17)}
    assert tuple(nu.values())==want
    # Apply the two CRT projection operations directly to the full
    # 108*5*13*17 periodic gate, on both retained and rejected rows.
    d,f,e=5*13*17,65,17
    q=108*d
    def gate(z,x):
        return value(x)%216==phase and I(z,x)
    check=[]
    for x in range(-25,26):
        # Membership in the four residues seen by e times g,
        # including when a physical phase fails.
        lhs=F(0)
        for S in subsets((5,13)):
            g=prod(S)
            k=e*g
            lhs+=((-1)**len(S))*F(sum(gate(d,x+i*q//k) for i in range(k)),k)
        rhs=F(nu[17],17)*gate(1,x)*prod(F(I(p,x))-F(nu[p],p) for p in (5,13))
        assert lhs==rhs
        check.append(lhs)
    assert any(check)
    def yt(p):
        A=s*s+t*t
        return F(p+1,2*p-1),2 if A%p==0 else 4-int((M*M-36)%p==0)
    Z={p:yt(p)[0]*I(p,0) for p in ps}
    T={p:yt(p)[0]*F(yt(p)[1],p) for p in ps}
    v0,v1=[[eval_uv((w[p] for p in bs),k) for w in (T,Z)]
           for bs,k in zip(bins,(13,15))]
    U,V=(v0[1][i]-v0[0][i] for i in range(2))
    K=prod(1-Z[p] for p in bins[2])
    D=prod(Z[p]-T[p] for p in bins[2])
    get=lambda u,v: (U-V)*u-U*v
    direct=get(*v1[1])*K-get(*v1[0])*(K-D)
    a0,b0=v1[0];a1,b1=v1[1]
    distributed=(U-V)*((a1-a0)*K+a0*D)-U*((b1-b0)*K+b0*D)
    assert direct==distributed and direct
    assert (direct>0)-(direct<0)==(-1 if phase==73 else 1)
    print("native projection and crowded sign",phase,want,(direct>0)-(direct<0))


for phase,off in ((73,163),(181,433)):
    k=108001
    a,j,c,b,G,s,t,M,m=coords(k,off,True)
    assert G==1 and m%216==phase
    q,u,n=5,b//2,3
    W=q*q+u*u
    assert u>10**12*q and a%q==n*pow(u,-1,q)%q
    for x in (a-q,a,a+q):
        y,rem=divmod(x*u-n,q)
        assert rem==0
        assert (W*x-n*u)**2==q*q*(W*(x*x+y*y)-n*n)
        assert (x*x+y*y<=M)==(x<=a)
    print("skinny physical upper and lower endpoint",phase,m)

th=F(4,5);delta=F(1,20)
ga=th/2-delta
assert max(th+ga-F(1,2),(th+ga)/2,ga+th/6+F(1,6))==F(13,20)
assert max(3*th/2-F(7,6),2*th/3-F(1,2))==F(1,30)
assert F(2,3)+(th-1)/2+F(2,25)==F(97,150)
assert 5**10>2**23  # (5/4)^10>2^3, giving log(5/4)/(2log2)>3/20.
print("aperture, paired band and reciprocal-mass exponents verified")

