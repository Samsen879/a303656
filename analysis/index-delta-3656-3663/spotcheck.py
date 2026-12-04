"""Independent arithmetic controls for the #3656–#3663 theorem index."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm

I,T=(1,0,0,1),(4,3,5,4)


def mul(x,y,m):
    a,b,c,d=x
    e,f,g,h=y
    return tuple(t%m for t in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))


def power(n,m):
    r,b=I,T
    while n:
        if n%2:
            r=mul(r,b,m)
        b=mul(b,b,m)
        n//=2
    return r


def y_at(n):
    x,y=1,0
    for _ in range(n):
        x,y=4*x+15*y,x+4*y
    return y


def join(rows):
    x,m=0,1
    for a,n in rows:
        g=gcd(m,n)
        if (a-x)%g:
            return None
        x += m*((a-x)//g*pow(m//g,-1,n//g)%(n//g))
        m=lcm(m,n)
    return x,m


# Generate complete scalar root sets from the original recurrence.
panel=[]
for choices in (((2,211,106),(2,179,89)),((6,97843,48921),),
                ((10,107,27),(10,1187,297),(10,283,141))):
    options=[]
    for s,p,h in choices:
        u,v=1,1
        roots=[]
        for j in range(h):
            if (70*u*u+4-s)%p==0:
                roots.append(j)
            u,v=(4*u+3*v)%p,(5*u+4*v)%p
        assert len(roots)==2 and power(2*h,p)==I
        options.extend((s,p,h,a) for a in roots)
    panel.append(options)

def depth_one(n,s,p):
    a,b,_,_=power(n,p*p)
    z=(70*(a+b)**2+4-s)%(p*p)
    assert z%p==0 and z!=0
    return z//p

moduli=(y_at(47),y_at(9))
for m,k,factors,yes in ((moduli[0],94,(2,47),True),
                        (moduli[1],18,(2,3),True),
                        (lcm(*moduli),846,(2,3,47),False)):
    assert power(k,m)==I and all(power(k//p,m)!=I for p in factors)
    matches=[]
    for selected in product(*panel):
        clock=((0,k),*((a,h) for s,p,h,a in selected))
        if any((a-b)%gcd(h,l) for (a,h),(b,l) in combinations(clock,2)):
            continue
        j,step=join((*clock,*((0,p) for s,p,h,a in selected)))
        assert power(j,m)==power(step,m)==I
        units=tuple(depth_one(j,s,p) for s,p,h,a in selected)
        matches.append((tuple(p for s,p,h,a in selected),j,units))
    assert bool(matches)==yes
    print("native return order",k,"admissible orientations",len(matches),
          "one exact witness",matches[0] if matches else None)
assert lcm(*moduli)!=y_at(423)

# The finite Gram replay treats physical phase rows and fixed-13 seed tests separately.
X,H,M=6*10**16,10**9,216*13**2
fours=[]
for c,q,shifts in ((3139345,4489993,(-72,-82)),(3540889,6461209,(-52,-62))):
    bmin=(-24*pow(c,-1,q))%q
    amin=(24+bmin*c)//q
    for j,phase,a0,b0 in zip(shifts,(73,181),(223,61),(199,37)):
        a,b=amin+j*c,bmin+j*q
        four_m=(a-q)**2+(b+c)**2
        seed=(a0-q)**2+(b0+c)**2
        assert a*q-b*c==24 and four_m%864==4*phase
        assert F(X,3)<=F(four_m,4)-H<=F(four_m,4)<=X
        assert seed%13==0 and seed%169!=0
        fours.append((phase,four_m%169,seed%169))
assert tuple(x[1] for x in fours)==(73,143,53,54)
assert [x[0] for x in fours if x[1]%13==0]==[181]
cutoff=isqrt(isqrt(X))
assert cutoff < M*1024 < M*1377
print("physical phase, 4m mod 169, separate seed mod 169",fours)
print("finite Vaaler cutoff and literal harmonics",cutoff,M*1024,M*1377)

# Independent exponent substitution in the absolute Gram lower comparison.
beta=F(2,5)
f0=beta+F(1,2)-F(2,3)
stationary=f0+beta-F(1,2)
assert (f0,stationary,f0+2*beta-1)==(F(7,30),F(2,15),F(1,30))
assert 6*beta-1-stationary/2==F(4,3)
print("absolute Gram power exponent",F(4,3))

# The signed short-interval upper budget concerns a different norm scale.
beta=F(39,100)
length_floor=4*beta-F(2,3)
assert length_floor==F(67,75)
margin=min((F(9,10)-length_floor)/2,1-5*beta/2)
assert margin==F(1,300)
print("short-start signed RMS length threshold and worked margin",length_floor,margin)
