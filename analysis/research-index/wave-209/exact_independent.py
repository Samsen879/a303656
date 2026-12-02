"""Re-decode the exact five-row fixtures and audit the factor-five inequalities."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path

stock={}
exec(Path("sources/2003/replay.py").read_text().split("for p in (*F,*I):")[0],stock)
A,S,B,H,E,F,I,WANT=(stock[k] for k in ("A","S","B","H","E","F","I","WANT"))
fixtures=(
 ((13,16,20205),(3294714,17702807,2097339163,19670,())),
 ((13,16,20205),(4219339,11593434,974257243,13630,((7,1),(7,3),(7,5),(7,7)))),
 ((13,16,20205),(11919506,1018105,593037339,12850,((23,1),))),
 ((13,16,20205),(14977977,1388887,1156825179,14214,((7,1),(7,3),(7,5),(7,7)))),
 ((3,17,20488),(2383320,19545621,4139063835,11018,())),
 ((3,17,20488),(3734748,2972934,3103411675,10272,())),
 ((3,17,20488),(6650278,9522086,3545903195,13220,())),
 ((3,17,20488),(12708502,1464991,3230776795,10364,((11,1),(11,5)))))
def decode(menu,i):
    place=1
    f=[]
    for q,e in menu:
        f.append(q**(i//place%(e+1)))
        place*=e+1
    assert i<place
    return prod(f)
seen=set()
good=0
for (i,j,k),(ci,cj,tag,height,fail) in fixtures:
    z=stock["z"]
    aa,bb=stock["plus"][i],stock["plus"][j]
    assert gcd(aa,bb)==1 and z%bb==0 and ((S//stock["C"])//z)%aa==0
    a=stock["K"]*decode(stock["half"][0],ci)*decode(stock["half"][1],cj)
    d=z//bb*aa*3**k
    s,ra=divmod(A,a)
    t,rd=divmod(S,d)
    assert ra==rd==0 and a%2==s%2==0 and d%2==t%2==1
    x,y=(s-a)//2,(t-d)//2
    U=(a*a+s*s+d*d+t*t)//2
    n=25+U*U
    assert U==B+2*(x*x+y*y) and H<n<=2*H and 10000*n//H==height
    assert (U%64,U%3,U%2**32)==(27,2,tag) and U not in seen
    seen.add(U)
    for (r,s0),(v,w),e in (((x,y),(x+a,y+d),E[3]),((x+a,y),(x,y+d),E[1])):
        assert (2*(r*v-s0*w))**2+(2*(r*w+s0*v))**2==4*(r*r+s0*s0)*(v*v+w*w)==U*U-3**e
    rows=[]
    for j,p in enumerate(F,1):
        vals=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(vals) and {i for i,r in enumerate(vals,1) if not r%p}=={i for i in range(1,8) if (i&j).bit_count()%2}:
            rows.append(p)
    assert tuple(rows)==WANT
    actual=tuple((p,i) for p in I for i,e in enumerate(E,1) if pow(U,2,p)==pow(3,e,p))
    assert actual==fail
    good+=not fail
    print("literal five rows",tag,height,actual,sha256(f"{U:x}".encode()).hexdigest())
assert good==4 and len(seen)==8

# Expand the closed pure form 1 - 4/(Q+sqrt(Q^2+17600*u^2))^2.
def polynomial(*c):
    return tuple(Q(c[i]) if i<len(c) else Q(0) for i in range(10))
def add(a,b):
    return tuple(u+v for u,v in zip(a,b))
def scale(a,c):
    return tuple(c*u for u in a)
def mul(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(10))
def power(a,k):
    assert a[0]==1
    q=add(a,polynomial(-1))
    out=term=polynomial(1)
    c=Q(1)
    for i in range(1,10):
        c=c*(k-i+1)/i
        term=mul(term,q)
        out=add(out,scale(term,c))
    return out
Q0=polynomial(1,178,1)
root=power(add(mul(Q0,Q0),polynomial(0,0,17600)),Q(1,2))
f=add(polynomial(1),scale(power(scale(add(Q0,root),Q(1,2)),-2),-1))
g=scale(mul(polynomial(0,1),add(polynomial(1),scale(f,-1))),-356)
assert f[7:]==(-13893037770166600,3541966952466574555,-604900434875565165700)
assert g[3:6]==(-30705000,5800073040,-828640649900)
f,g=tuple(map(int,f)),tuple(map(int,g))
sig=550**2
q=6234839205156001
assert q==4*39480499**2-3

def residual_forms(n,l):
    # n,l are positive linear forms on the two open-sector coordinates.
    # Each nonzero signed exponent has coefficients of one sign.
    result=Counter()
    for c,num,d in [(f[j],2,j) for j in range(1,10)]+[(g[j],1,j) for j in range(1,6)]:
        w=tuple(num*v-d*u for u,v in zip(n,l))
        if not any(w):
            continue
        s=next(z for z in w if z)
        assert all(z*s>=0 for z in w)
        result[w if s<0 else tuple(-z for z in w)]+=c if s<0 else -c
    return {tuple(-z for z in w):c for w,c in result.items() if c}

left=residual_forms((1,2),(3,7))    # n=a+2b, ell=3a+7b
right=residual_forms((1,2),(4,7))   # n=e+2r, ell=4e+7r
mid=residual_forms((2,),(7,))
end=residual_forms((1,),(4,))
assert (left[(1,0)],left[(0,1)])==(f[7],-g[3])
assert (right[(1,0)],right[(0,1)])==(-f[7],g[4])
assert mid[(1,)]==g[4]-g[3]
assert end[(1,)]==f[9]+g[5]-f[7]-g[3]==-604886542666404944000
for sector in (left,right):
    assert all(all(z>=0 for z in w) and sum(w)>=2 for w in sector if w not in ((1,0),(0,1)))
assert all(w[0]>=2 for sect in (mid,end) for w in sect if w!=(1,))
assert (3,4) in left and (1,4) in right  # f9 exponents
assert q*sum(abs(x) for x in f[1:9]+g[1:6])+abs(f[9])+6*10**30<10**20*q

def rational_gap(c,err):
    a,b=Q(c,q),Q(c,q+1)
    lo,hi=min(a,b)-err,max(a,b)+err
    k=lo//1
    assert k<lo<=hi<k+1
    return k
other=max(abs(f[7]),abs(g[3]),abs(g[4]))
err=Q(sig*(10**20+other),q*q)
for mapping,expect in ((left,(-674059,0,-674059)),(right,(674058,0,674058))):
    a,b=mapping[(1,0)],mapping[(0,1)]
    assert min(abs(a),abs(b),abs(a+b))*q>10**20+other
    assert sig*((abs(a)+abs(b))*q+10**20)<q**3
    assert tuple(rational_gap(sig*c,err) for c in (a,b,a+b))==expect
assert rational_gap(sig*mid[(1,)],Q(sig*10**20,q*q))==0
assert 7*10**30<abs(end[(1,)])*q*q
assert sig*(abs(end[(1,)])*q*q+7*10**30)<q**4
# Rather than infer the finite cases from the selector, compute directed
# isqrt bounds for G-I and identify the containing unit interval directly.
pell=[(1,0)]
for _ in range(150):
    X,Z=pell[-1]
    pell.append((39480499*X+250*2496966*Z,2496966*X+39480499*Z))
def tau(j):
    return 2*pell[2*j][0] if j else 1
D=10**1800
intervals=Counter()
for n in range(1,10):
    for l in range(3*n+1,4*n+1):
        a=pell[n][0]**2+44
        b=pell[n+l][0]**2+44
        U,V=a*a+1100,b*b+1100
        if n==1:
            assert isqrt(U*V)**2!=U*V
            continue
        I=sig*(sum(f[j]*tau(2*l-j*n) for j in range(1,10) if 2*l>=j*n)
               +sum(g[j]*tau(l-j*n) for j in range(1,6) if l>=j*n))
        part=1100**2*250*pell[2*l][1]**2-b*b*U-a*a*V-I
        lo=part*D+2*a*b*isqrt(U*V*D*D)
        hi=lo+2*a*b
        k=lo//D
        assert k*D<lo<=hi<(k+1)*D
        if (n,l)==(3,10):
            assert k==-674059
        if (n,l)==(3,11):
            assert k==674058
        intervals[k]+=1
assert sum(intervals.values())==44
print("all factor-five affine exponents, exact finite gap counts",sorted(intervals.items()))
