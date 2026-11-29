from itertools import product
from math import gcd

def add(a,b,k=1):
    return tuple(x+k*y for x,y in zip(a,b))

def feedback(p,r,pivots,S,q_high,cubic,offset,s):
    L = (0,0,s)
    base = S(L)
    sigma = tuple(-base[i] if a==r-1 else 0
                  for i,a in enumerate(pivots))+(0,)

    def derivative(v):
        a,b = S(add(L,v)),S(add(L,v,-1))
        return tuple((x-y)//2 for x,y in zip(a,b))

    ds = derivative(sigma)
    tau = tuple(-(ds[i] if a==r-1 else base[i] if a==r-2 else 0)
                for i,a in enumerate(pivots))+(0,)
    third = derivative(tau)[-1]+q_high(sigma)
    if r==2:
        third += cubic(L)
    return (offset+base[-1]+p*ds[-1]+p**2*third)%p**3

for p,r,kind in product((3,5,7),(2,3,4),("quartic","mixed")):
    h = p**r
    a = (r-1,r-1) if kind=="quartic" else (r-2,r-1)

    def Q(v):
        x,z,s = v
        if kind=="quartic":
            return s*s+x*s,s*s,(x-z)*s
        return s*s,s*s+z*s,z*s+z*z+x*s

    counts = []
    for k in (1,2,3):
        q = p**(2*r+k)
        good = 0
        for s in range(p**k):
            frac = (-p*s*s*pow(1+p*s,-1,p**(k+1)))%p**(k+1)
            y = h*s
            if kind=="quartic":
                x,z = h*frac,-h*p*s*s
                F = p**a[0]*x+y*y+x*y,p**a[1]*z+y*y,(x-z)*y-p*p*h*h
            else:
                x,z = -h*p*p*s*s,h*frac
                F = p**a[0]*x+y*y,p**a[1]*z+y*y+z*y,z*y+z*z+x*y+y**3
            G = feedback(p,r,a,Q,lambda v:Q(v)[-1],
                         lambda v:0 if kind=="quartic" else v[-1]**3,
                         -p*p if kind=="quartic" else 0,s)
            expected = (p*p*(s**4-1) if kind=="quartic" else
                        -p*s**3+p*p*(2*s**4-(r!=2)*s**3))
            assert F[0]%q==F[1]%q==0 and F[2]%(h*h)==0
            assert (F[2]//(h*h)-G)%p**k==0 and (G-expected)%p**3==0
            good += F[2]%q==0
        counts.append(good*p**(sum(a)+r))
    if kind=="quartic":
        assert counts==[p**(3*r-1),p**(3*r),gcd(4,p-1)*p**(3*r)]
    else:
        assert counts==[p**(3*r-2),p**(3*r-2),p**(3*r-1)]
    print(p,r,kind,counts)

# High formal degree is sharp at any finite depth: literal implicit solution.
for p,r,b,k in product((3,5,7),(2,3,4),(1,2),(1,2,3,4,5)):
    modulus=p**k
    for s in range(min(modulus,50)):
        a=s*s*pow(1+p**b*s,-1,modulus)%modulus
        trunc=sum((-p**b)**i*s**(2+i) for i in range(1+(k-1)//b))
        assert (a-trunc)%modulus==0
print("finite-depth sharp shape checked")
