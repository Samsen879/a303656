from collections import Counter
from fractions import Fraction as F
from math import gcd

PHASES = (73, 181)

def norm_pair(row, k):
    g, s, t, c, b = row
    c, b = c+k*s, b+k*t
    lo = (g*s-b)**2 + (g*t+c)**2
    hi = (g*s+b)**2 + (g*t-c)**2
    assert hi-lo == 24 and lo == g*g*(s*s+t*t)+c*c+b*b-12
    return lo, hi

def gate(row, p, d, alpha):
    hist = Counter()
    for k in range(108*d):
        m, m24 = norm_pair(row, k)
        if m % 216 == alpha and m*m24 % d == 0:
            hist[k%p] += 1
    return hist

def check_pivot(row, p, other, shared):
    g,s,t,c,b = row
    n, A = 6//g, s*s+t*t
    assert s*b-t*c==n and gcd(s,t)==1 and s%2==1 and (t|c|b)%2==0
    is_s = abs(s)>abs(t)
    a,u = (s,t) if is_s else (t,s)
    q, sign = abs(a), 1 if a>0 else -1
    assert q>1
    if shared:
        assert q%(p*p)==0 and q%(p**3)!=0 and u%p
    else:
        assert q%p and u%p==0
    # Obtain the marked bottom points by enumerating the original determinant
    # line in the field, independently of the integer shifts and discriminants.
    field = {(z,w) for z in range(p) for w in range(p)
        if (s*w-t*z-n)%p==0
        and (g*g*A+z*z+w*w-12)%p in (0,-24%p)}
    shifts = set()
    digits = set()
    for c0,b0 in field:
        k, = [k for k in range(p) if (c+s*k)%p==c0 and (b+t*k)%p==b0]
        assert norm_pair(row,k)[0]*norm_pair(row,k)[1]%p==0
        shifts.add(k)
        # Keep original bottom parity and independently test lift invariance.
        j = k if k%2==0 else k+p
        bottom_c,bottom_b = c+j*s,b+j*t
        assert (bottom_c|bottom_b)%2==0
        x = F(s*bottom_c+t*bottom_b,A)
        main = bottom_c if is_s else bottom_b
        digits.add(main%(p*q))
        for eps in (-1,1):
            xi = F(eps,p)
            gamma = xi*F((1 if is_s else -1)*n*u,a*A)
            if shared:
                M=p*q
                N=eps*sign*(s*b0-n if is_s else n+t*c0)
                assert N%p
                expression=F(N*pow(u,-1,M),M)
            else:
                M=q
                N=eps*sign*(-n if is_s else n)*pow(p,-1,q)
                expression=F(N*pow(u,-1,M),M)+F(eps*sign*(main%p)*pow(q,-1,p),p)
            assert gcd(N,M)==gcd(n,q)
            assert (xi*x-gamma-expression).denominator==1
            assert (xi*(x+2*p)-gamma-expression).denominator==1
    assert len(shifts)==len(field)==len(digits)
    if shared:
        assert len(digits)>1 and len({j%q for j in digits})==1
        assert any(j>0 for j in shifts)
        # At a primitive p-th root, rational vectors represent the same
        # value exactly when their difference is constant in all p slots.
        contrast=[int(j in shifts)-len(shifts)*(j==0) for j in range(p)]
        assert len(set(contrast))>1
    optional_mass = sum(norm_pair(row,k)[0]*norm_pair(row,k)[1]%other==0
                        for k in range(other))
    for alpha in PHASES:
        base = sum(gate(row,p,1,alpha).values())
        assert base>0 and gate(row,p,p,alpha)==Counter({k:base for k in shifts})
        assert gate(row,p,p*other,alpha)==Counter({k:base*optional_mass for k in shifts})
        for k in shifts:
            assert F(base*optional_mass,108*p*other)==F(base,108)*F(1,p)*F(optional_mass,other)
    print(p, "s" if is_s else "t", a, u, sorted(shifts), sorted(digits), "phase/CRT/sign PASS")

cases = (
    (5,13,(1,25,-24,44,-42),True),
    (5,13,(3,-49,-50,2,2),True),
    (13,5,(1,-169,-166,336,330),True),
    (13,5,(3,-337,338,672,-674),True),
    (13,5,(1,29,26,2,2),False),
)
for args in cases:
    check_pivot(args[2],args[0],args[1],args[3])

# An exact completion under p^2 | q, with a real non-grid rational twist.
# Reducing a coefficient vector modulo Phi_{625} uses the five equal layers.
p,q=5,25
Q=p*q
D=p*Q
I=range(-22,1)
for N in (-6,6):
    poly=[0]*D
    for u in I:
        if gcd(u,Q)==1:
            poly[(p*N*pow(u,-1,Q)+u)%D]-=Q
    for u in I:
        for v in range(Q):
            if gcd(v,Q)==1:
                base=p*N*pow(v,-1,Q)+u
                step=p*(v-u)
                for j in range(Q):
                    poly[(base+j*step)%D]+=1
    assert all(poly[r]==poly[r+Q]==poly[r+2*Q]==poly[r+3*Q]==poly[r+4*Q]
               for r in range(Q))
print("exact non-grid completion theta=1/625, q=25, Q=125, both signs PASS")

def ceil_cuberoot(value):
    lo,hi=0,1 << ((value.bit_length()+2)//3)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**3>=value:
            hi=m
        else:
            lo=m
    return hi

# Put the same phase data and p-adic pivot stratum at an actually eligible
# X with beta=1/100 and C=1, as well as testing the formal turns.
p,g,u=13,1,-166
s=169+216*p**3*abs(u)*10**57
n=6//g
c=(-n*pow(u,-1,s))%s
c+=s*(c%2)
b=(n+u*c)//s
row=(g,s,u,c,b)
assert s*b-u*c==n and gcd(s,u)==1 and (c|b)%2==0
assert s%(p*p)==0 and s%(p**3)!=0
A=s*s+u*u
a=g*g*A+F(n*n,A)-12
center=F(s*c+u*b,A)
def squared_radii(Y,Z):
    return tuple(max(F(0),(w-a)/A) for w in (Y,Z))
def disk(j,Y):
    return a+A*(center+j)**2<=Y
r=ceil_cuberoot(a.__ceil__())
X,H=r**3,r*r
assert X >= p**100 and F(X,3)<=a-H<=a<=X
assert squared_radii(a-H,a)==(0,0)
assert squared_radii(a-H+F(1,3),a+F(1,3))==(0,F(1,3*A))
assert squared_radii(a,a+H)==(0,F(H,A))
assert squared_radii(a+F(1,3),a+H+F(1,3))==(F(1,3*A),(H+F(1,3))/A)
for alpha in PHASES:
    for k in range(108*p):
        m,m24=norm_pair(row,k)
        if m%216==alpha and m*m24%p==0:
            break
    else:
        raise AssertionError("missing phase")
    r=ceil_cuberoot(m)
    X,H=r**3,r*r
    assert X>=p**100 and F(X,3)<=m-H<=m<=X
    assert disk(k,m) and not disk(k,m-F(1,3))
    assert int(disk(k,m))-int(disk(k,m-H))==1
    assert int(disk(k,m+H))-int(disk(k,m))==0
    assert int(disk(k,m+H-F(1,3)))-int(disk(k,m-F(1,3)))==1
    print("eligible p=13, p^2|q, phase",alpha,"k",k,"real starts and both turns/atoms PASS")

