from math import prod

def g(z):
    u=z*z
    return (((u+356)*u+49286)*u+356)*u+1

def derivative(z):
    return 8*z**7+6*356*z**5+4*49286*z**3+2*356*z

def ch(x,p):
    x %= p
    return 0 if not x else 1 if pow(x,(p-1)//2,p)==1 else -1

def radd(x,y,p):
    return tuple((a+b)%p for a,b in zip(x,y))

def rmul(x,y,B,p):
    return ((x[0]*y[0]-B*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)

def rnorm(x,B,p):
    v=rmul(x,(x[0],-x[1]),B,p)
    assert v[1]==0
    return v[0]

def values(z,eta,c,p):
    return ((1+4*(z+2*eta-c))%p,((z-c-2*eta)**2-4*eta)%p)

assert 37*1721==63677
for p,roots,ab,ec in (
        (37,[13,17,20,24],(11,14),(27,8)),
        (1721,[217,227,230,326,1395,1491,1494,1504],(231,814),(1,163))):
    assert all(p%d for d in range(2,int(p**0.5)+1))
    assert (ab[0]**2%p,ab[1]**2%p)==(10,11)
    assert (25816%p,39746%p)==ec
    assert [z for z in range(p) if g(z)%p==0]==roots
    assert all(derivative(z)%p for z in roots)
    rows=[values(z,*ec,p) for z in roots]
    signs=[tuple(ch(v,p) for v in row) for row in rows]
    assert signs==([(-1,1)]*4 if p==37 else [(1,1) if z in (230,1395) else (1,-1) for z in roots])
    print(f"{p} linear: {rows}; signs {signs}")
p=37
assert all((g(z)-prod([z-r for r in [13,17,20,24]])*(z*z+6)*(z*z+31))%p==0 for z in range(p))
for B,row in [(6,(22,27)),(31,(15,10))]:
    assert ch(-B,p)==-1
    z=(0,1)
    offset=radd(z,(-62,0),p)
    first=(185%p,4)
    second=radd(rmul(offset,offset,B,p),(-108,0),p)
    assert (rnorm(first,B,p),rnorm(second,B,p))==row
    assert tuple(ch(x,p) for x in row)==(-1,1)
    print(f"{p} quadratic z^2+{B}: norms {row}, signs (-1,1)")
assert sorted(v for v in range(1721) if (v*v+v+163-2-217)%1721==0)==[7,1713]
assert tuple(ch(v*v-4,1721) for v in [7,-8])==(1,-1)
print("PASS: full two-prime factorization and opposite inner characters")
