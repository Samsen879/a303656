from math import isqrt

def icbrt(n):
    lo, hi = 0, 1 << ((n.bit_length()+2)//3)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**3 <= n:
            lo = m
        else:
            hi = m
    return lo

def convergent(x,y,H):
    a,b,c,d = 1,0,0,1
    while y:
        k,r = divmod(x,y)
        e,f = k*a+c,k*b+d
        if f > H:
            break
        a,b,c,d = e,f,a,b
        x,y = y,r
    return a,b

def octant(N,lo=0,hi=None):
    end = isqrt(N//2)
    hi = end if hi is None else min(hi,end)
    H = max(1,icbrt(isqrt(N)))
    for l in range(lo,hi+1,H):
        r = min(l+H-1,hi)
        t = N-l*l
        a,b = convergent(l,max(1,isqrt(t)),H)
        center = a*l+isqrt(b*b*t)
        den = a*a+b*b
        hits = set()
        for c in range(center-6,center+7):
            z = den*N-c*c
            if z < 0 or isqrt(z)**2 != z:
                continue
            v = isqrt(z)
            for s in {v,-v}:
                x,rx = divmod(a*c+b*s,den)
                y,ry = divmod(c-a*x,b)
                if not (rx or ry) and l <= x <= r and x <= y:
                    assert x*x+y*y == N
                    hits.add((x,y))
        yield from sorted(hits)

for N in range(10001):
    direct = [(x,isqrt(N-x*x)) for x in range(isqrt(N//2)+1)
              if isqrt(N-x*x)**2 == N-x*x]
    assert list(octant(N)) == direct

A,q = 1+30*21680**2,79
a = A//q**2
S,N = 5*a*q,5*a*(5*A-4)
assert A == a*q*q
assert (190891889,871792978) in set(octant(N,190891884,190891894))
C,D = -190891889,871792978
E,J = q*((S-C)//2)-1,q*(D//2)
assert (E,J) == (42791909617,34435822631)
assert J*J == 5*E*A-(E+1)**2
assert 88052981853**2+34553945880**2 == 9*A*(5*A-4)
print("octant completeness controls and q=79 recovery fixture: PASS")

# Independently check the obstruction on the original frozen index.
R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K=18160658398237794025414
def shifted_z(mod):
    def mul(a,b):
        y,w=a
        x,z=b
        return (y*x+250*w*z)%mod,(y*z+w*x)%mod
    a,b,k=(1,0),(39480499,2496966),2*(R+M*K)
    while k:
        if k%2:
            a=mul(a,b)
        b=mul(b,b)
        k//=2
    return a[1]
p=1525331
assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
mask=79**3*p**2
u=shifted_z(mask)*pow(3,-1,mask)%mask
A=(1+30*u*u)%mask
assert (A//79**2)%79 and A%79**2==0
assert (5*(A//79**2)*(5*A-4))%p**2==251171*p
mod=4259**2
z=shifted_z(mod)
assert (2*(500*z**4+180*z*z)+73)%mod==4017*4259
print("native reduced-circle obstruction and exact e=73: PASS")
