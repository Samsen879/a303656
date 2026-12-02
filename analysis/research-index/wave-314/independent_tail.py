"""Independent linked/capacity census, exact integer DP and physical guards."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod
from struct import pack

B=2**18
good=bytearray(b"\1")*(B+1)
good[:2]=b"\0\0"
for p in range(2,isqrt(B)+1):
    if good[p]:
        good[p*p::p]=bytes((B-p*p)//p+1)
seeds=[p for p in range(2,isqrt(B)+1) if good[p]]

def factors(n):
    for p in seeds:
        if p*p>n: break
        if n%p: continue
        yield p
        while n%p==0: n//=p
    if n>1: yield n

def order(a,p):
    k=p-1
    ds=list(factors(k))
    for d in reversed(ds):
        while k%d==0 and pow(a,k//d,p)==1:
            k//=d
    assert pow(a,k,p)==1
    assert all(pow(a,k//d,p)!=1 for d in factors(k))
    return k

D=5040
all_marks=[]
dig=sha256()
for r in range(5,B+1,4):
    if not good[r]: continue
    A,B5=order(3,r),1 if r==5 else order(5,r)
    ell=max(factors(lcm(A,B5)),default=1)
    cut=ell if ell>=37 else 1
    all_marks.append((r,gcd(A,D),gcd(B5,D),cut))
    dig.update(pack(">IIII",r,A,B5,cut))
small=[(r,a,b) for r,a,b,q in all_marks if q==1]
large=[(r,a,b,q) for r,a,b,q in all_marks if q>1]
assert (len(all_marks),len(small),len(large))==(11472,1249,10223)
assert set(r for r,_,_ in small).isdisjoint(r for r,_,_,_ in large)
assert len({(a,b) for _,a,b in small})==506
assert len({(a,b,q) for _,a,b,q in large})==8784
adjoined=6*prod(r for r in range(7,35802,4) if good[r])*prod(r for r,_,_,_ in all_marks)
assert adjoined.bit_length()==213993 and 37**15>2**74
E0=F(7453457874,10**9)
assert 3*prod(F(r,r-1) for r in range(7,35802,4) if good[r])>E0
print("disjoint panel",len(small),len(large),"groups",506,8784,
      "adjoined bits",adjoined.bit_length(),"order SHA-256",dig.hexdigest())

def representative(h):
    half=(h-1)//2 if h%16!=1 else h-1
    return (gcd(D,half if h%12 in (1,11) else h-1),
            gcd(D,half if h%5 in (1,4) else h-1))

def residue(r,a,b,h):
    h3,h5=representative(h)
    return a//gcd(a,h3),b//gcd(b,h5)

res=[h for h in range(D) if gcd(h,D)==1]
assert len(res)==1152
for h in res:
    s3,s5=representative(h)
    for sample in (h,h+D,h+101*D):
        for use_half,got in ((h%12 in (1,11),s3),(h%5 in (1,4),s5)):
            bound=(sample-1)//2 if use_half and h%16!=1 else sample-1
            assert gcd(bound,D)==got
assert residue(5,4,1,19)==(2,1)
assert residue(181,gcd(order(3,181),D),gcd(order(5,181),D),19)==(5,5)
assert F(1)-F(1,5*181)==F(904,905)

G=10**36
def ceil_ratio(a,b):
    return -(-a//b)

def compare(h,n):
    linked=defaultdict(list)
    for r,a,b in small:
        uv=residue(r,a,b,h)
        if uv!=(1,1): linked[uv].append(r)
    exact={(1,1):1}
    rounded={(1,1):G}
    den=1
    individual=F(1)
    for (u,v),rs in sorted(linked.items()):
        R,S=prod(rs),prod(r-1 for r in rs)
        den*=R
        if max(u,v)>n: individual*=F(S,R)
        nxt=defaultdict(int)
        upper=defaultdict(int)
        for (a,b),w in exact.items():
            dest=lcm(a,u),lcm(b,v)
            nxt[a,b]+=w*S
            if max(dest)<=n:
                nxt[dest]+=w*(R-S)
        lower,hi=G*S//R,ceil_ratio(G*S,R)
        for (a,b),w in rounded.items():
            dest=lcm(a,u),lcm(b,v)
            upper[a,b]+=ceil_ratio(w*hi,G)
            if max(dest)<=n:
                upper[dest]+=ceil_ratio(w*(G-lower),G)
        exact,rounded=nxt,upper
    q=F(sum(exact.values()),den)
    r=F(min(G,sum(rounded.values())),G)
    assert 0<=r-q<F(1,10**24)
    assert q<=individual
    ratio=q/individual
    return ceil_ratio(10**12*ratio.numerator,ratio.denominator)

assert compare(19,5)==995697026292
for h,n in ((19,5),(1,1),(41,8),(5039,7)):
    print("exact linked DP ratio ceiling",h,n,compare(h,n))

def capacity(h,n):
    active=defaultdict(lambda:F(1))
    for r,a,b,ell in large:
        if max(residue(r,a,b,h))<=n:
            active[ell]*=F(r-1,r)
    z=prod(sorted(active.values())[14:])
    return ceil_ratio(10**12*z.numerator,z.denominator)
assert capacity(19,2)==976718765826
assert capacity(1,1)==848903738272
print("exact 14-group comparison ceilings",capacity(19,2),capacity(1,1))

def logbox(x):
    y=F(x)
    e=y.numerator.bit_length()-y.denominator.bit_length()
    if y<2**e: e-=1
    def atanh(z):
        t=(z-1)/(z+1)
        val=2*sum(t**i/i for i in range(1,121,2))
        return val,val+2*t**121/(121*(1-t*t))
    a,b=atanh(y/F(2)**e)
    l,v=atanh(F(2))
    return a+e*l,b+e*v

l2,u2=logbox(2)
t=F(41600,45074619)
assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
assert 74*u2<52
for L,Z,i,j,slack in ((1500,31*2**54,14500,10000,6641316023447618),
                       (1550,2**59,14500,10000,8119256683662259),
                       (1650,69*2**53,12500,9500,9578044925095809),
                       (1700,34*2**54,17500,12500,6961544947297650)):
    H3,H5=i*i,j*j
    K=F(167,500)*H3**2+F(49,100)*H5**2
    C=F(693147,10**6)*L*2**50
    c=F(99,100)*C
    lo,hi=logbox(Z)
    margin=C/2-F(1001,1000)*Z-K-230*u2
    assert margin>slack and 40<lo<hi<60*l2
    assert c>2*hi+140 and c*c>9*Z and F(621,1000)*c>Z
    assert K/((Z-1)*lo)<F(1,100)
    assert (213993*u2+1)*1000<H3
    assert (F(11,10)-logbox(3)[1])*H3>1+213993*u2
    assert logbox(3)[0]-u2/H3>F(2197,2000)
    assert F(L*2**50,2**13)>4*60011+400
    assert F(761,100)*hi<(19*F(99,100)-F(1,10**12))**2
    assert 2*F(27,100)*F(7,6)*19/F(13,100)-1<128
    ll=50*l2
    err=(F(3,2)/ll**2+F(1,2)/lo**2+1/ll-1/hi)/840
    assert err<F(4,10**5) and logbox(F(6,5))[1]/2+err+K/(Z*lo)<F(47,500)
    tags=tuple((n**32).bit_length()-1 for n in ((Z-1)//2,H3,H5))
    assert all(a<=b for a,b in zip(tags,(1887,960,904)))
    for p,e,bases in ((5,25,[3]),(17,14,[3,5])):
        assert p**e<=Z<p**(e+1)
        for a in bases:
            assert order(a,p)==p-1 and pow(a,p-1,p*p)!=1
        assert (p-1)*p**e>max(H3,H5)
    for a,w,d in ((3,F(91,100),3),(5,F(621,1000),1)):
        assert (w*c+d+1)*logbox(a)[1]+logbox(4)[1]<c
    print("physical",L,"slack floor",int(margin),"tags",tags,"retained depths",(25,14))

for X in map(F,("101","401/4","403/4","1000003/8","1189/8","10401/2")):
    NX=(2*X).__floor__()-X.__floor__()
    assert abs(NX-X)<=F(1,2)
    assert all((2*X-s).__floor__()-(X-s).__floor__()==NX for s in (28,28,11,29,42))
print("true half-open floors and original repeated labels")
