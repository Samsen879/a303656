from collections import Counter
from fractions import Fraction as F
from math import gcd, prod

D, f = 5*13*17, 29
PHASES = (73,181)
ACTIVE = (5,13,17)

def norm_pair(row,k):
    g,s,t,c,b = row
    c,b = c+k*s,b+k*t
    m = (g*s-b)**2+(g*t+c)**2
    mp = (g*s+b)**2+(g*t-c)**2
    assert mp==m+24
    return m,mp

def phase_bases(row):
    out = {alpha:[] for alpha in PHASES}
    for k in range(108):
        m,_=norm_pair(row,k)
        phase=m%216
        if phase in out:
            out[phase].append(k)
    return out

def scan(row,d,base):
    ans=Counter()
    for k0 in base:
        for i in range(d):
            k=k0+108*i
            m,mp=norm_pair(row,k)
            if m*mp%d==0:
                ans[k%D]+=1
    return ans

def crt_weighted(tops,mods):
    return sum(a*(prod(mods)//p)*pow(prod(mods)//p,-1,p) for a,p in zip(tops,mods))%prod(mods)

def root_field(row, p):
    g,s,t,_,_ = row
    n=6//g
    return {(v,w) for v in range(p) for w in range(p)
      if (s*w-t*v-n)%p==0
      and (g*g*(s*s+t*t)+v*v+w*w-12)%p in (0,-24%p)}

def from_periodic_pivot(g,n,s_pivot,pivot,u,m0,Q,eps):
    if m0==1:
        return Counter({0:1})
    # In this factor the signed pivot is always invertible. Read each
    # pivot-bottom coordinate directly and recover its complementary one.
    A=pivot*pivot+u*u
    inv=pow(pivot,-1,m0)
    assert gcd(m0,Q)==1
    coef=eps*(1 if pivot>0 else -1)*pow(Q,-1,m0)
    hist=Counter()
    for z in range(m0):
        w=((n+u*z) if s_pivot else (u*z-n))*inv%m0
        m=g*g*A+z*z+w*w-12
        if m*(m+24)%m0==0:
            hist[coef*z%m0]+=1
    return hist

def check_row(row, target_a):
    g,s,t,c,b=row
    n, A = 6//g,s*s+t*t
    assert s*b-t*c==n and gcd(s,t)==1 and s%2==1 and (t|c|b)%2==0
    s_pivot=abs(s)>abs(t)
    pivot,u=(s,t) if s_pivot else (t,s)
    q,sig=abs(pivot),1 if pivot>0 else -1
    a=gcd(D,q)
    assert a==target_a
    Q,m0=a*q,D//a
    assert gcd(m0,Q)==1
    shifts=[k for k in range(D) if prod(norm_pair(row,k))%D==0]
    roots={p:root_field(row,p) for p in (*ACTIVE,f)}
    for p in roots:
        assert roots[p]=={((c+k*s)%p,(b+k*t)%p) for k in range(p) if prod(norm_pair(row,k))%p==0}
    assert len(shifts)==prod(len(roots[p]) for p in ACTIVE)
    shared_marks={}
    for k in shifts:
        cb=((c+k*s)%a,(b+k*t)%a)
        main=c+k*s if s_pivot else b+k*t
        r=(main%Q)
        if cb in shared_marks:
            assert shared_marks[cb]==r
        else:
            shared_marks[cb]=r
    assert len(shared_marks)==prod(len(roots[p]) for p in ACTIVE if a%p==0)
    if a>1:
        assert len(set(shared_marks.values()))==len(shared_marks)>1
        assert len({v%q for v in shared_marks.values()})==1

    for eps in (-1,1):
        # Signed full phase of each lift, with rational congruence and
        # lifted-digit check independent of progression histograms.
        signed_direct=Counter()
        for k in shifts:
            j=k if k%2==0 else k+D
            cl,bl=c+j*s,b+j*t
            assert (cl|bl)%2==0
            z=cl if s_pivot else bl
            K=s*(bl%a)-n if s_pivot else n+t*(cl%a)
            N=eps*sig*(pow(m0,-1,Q) if Q>1 else 0)*K
            assert gcd(N,Q)==gcd(n,q)
            gamma=F(eps*n*u*(1 if s_pivot else -1),D*pivot*A)
            actual=F(eps*(s*cl+t*bl),D*A)
            term=F(N*pow(u,-1,Q),Q)
            periodic=F(eps*sig*pow(Q,-1,m0)*(z%m0),m0) if m0>1 else F(0)
            assert (actual-term-periodic-gamma).denominator==1
            signed_direct[eps*sig*z%(D*q)]+=1
        coprime=from_periodic_pivot(g,n,s_pivot,pivot,u,m0,Q,eps)
        assert coprime==from_periodic_pivot(g,n,s_pivot,pivot,u+3*m0,m0,Q,eps)
        assert sum(coprime.values())==prod(len(roots[p]) for p in ACTIVE if m0%p==0)
        reconstructed=Counter()
        for c0,b0 in shared_marks:
            K=s*b0-n if s_pivot else n+t*c0
            idx=eps*sig*pow(u,-1,Q)*pow(m0,-1,Q)*K%Q
            for digit,multiplicity in coprime.items():
                reconstructed[(idx*m0+digit*Q)%(D*q)]+=multiplicity
        assert reconstructed==signed_direct

    y_f=F(f+1,2*f-1)
    factors=set()
    for alpha,bases in phase_bases(row).items():
        assert bases
        first,second=scan(row,D,bases),scan(row,D*f,bases)
        assert first==Counter({k:len(bases) for k in shifts})
        assert second==Counter({k:len(bases)*len(roots[f]) for k in shifts})
        # The literal signs are minus at degree 3 and plus at degree 4.
        factor=1-y_f*len(roots[f])/f
        assert all(-F(first[k],108*D)+y_f*F(second[k],108*D*f)
                   == -F(first[k],108*D)*factor for k in first)
        factors.add(factor)
    print(a,m0,"s" if s_pivot else "t",pivot,"active",len(shifts),
          "shared digits",len(set(shared_marks.values())),"signed factor",*sorted(factors))

fixtures = (
    ((1,29,26,2,2),1),
    ((1,-25,2,22,-2),5),
    ((3,1,338,0,2),13),
    ((1,325,2,322,2),65),
    ((3,1,-1690,0,2),65),
    ((1,221,2,218,2),221),
    ((3,1,2210,0,2),1105),
)
for row,a in fixtures:
    check_row(row,a)

# A large real-window fixture at beta=1/100, C=1, for the actual Y packet.
# The power inequalities certify eligibility without evaluating logarithms.
def cbrtceil(x):
    lo,hi=0,1 << ((x.bit_length()+2)//3)
    while hi-lo>1:
        j=(hi+lo)//2
        if j**3>=x:
            hi=j
        else:
            lo=j
    return hi

def scale(cut):
    r=cbrtceil(F(cut).__ceil__())
    X,H=r**3,r*r
    assert X>=f**100
    assert X>=D**6*(1+X.bit_length())**384
    assert F(X,3)<=cut-H<=cut<=X
    return X,H

s,t=325+216*D**3*2*10**1200,2
c=s-3
b=2
row=(1,s,t,c,b)
assert s*b-t*c==6 and (c|b)%2==0 and gcd(s,t)==1
assert gcd(s,D)==65 and s%25==0 and s%125!=0
A=s*s+t*t
a0=A+F(36,A)-12
x=F(s*c+t*b,A)
X,H=scale(a0)
test=F(1,3)
radii=lambda left,right:tuple(max(F(0),(v-a0)/A) for v in (left,right))
assert radii(a0-H,a0)==(0,0)
assert radii(a0-H+test,a0+test)==(0,test/A)
assert radii(a0,a0+H)==(0,F(H,A))
assert radii(a0+test,a0+H+test)==(test/A,(H+test)/A)
for alpha,bases in phase_bases(row).items():
    k=next(r+108*i for r in bases for i in range(D)
           if prod(norm_pair(row,r+108*i))%D==0)
    m,mp=norm_pair(row,k)
    assert m%216==alpha and m*mp%D==0 and a0+A*(x+k)**2==m
    X,H=scale(m)
    inside=lambda v: a0+A*(x+k)**2<=v
    assert inside(m) and not inside(m-test)
    assert int(inside(m))-int(inside(m-H))==1
    assert int(inside(m+H))-int(inside(m))==0
    assert int(inside(m+H-test))-int(inside(m-test))==1
    print("eligible D=1105, mixed a=65, phase",alpha,"shift",k,"turns and atoms PASS")

# A numerator coprime to D can nevertheless destroy the fixed gcd bound.
q=2**12
j=q
assert gcd(j,D)==1 and gcd(j*pow(D,-1,q)*6,q)==q
print("unrestricted-numerator bounded-gcd ablation PASS")

