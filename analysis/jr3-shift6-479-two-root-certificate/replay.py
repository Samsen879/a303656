from math import isqrt

I, T = (1,0,0,1), (4,3,5,4)
p, d = 479, 239
assert all(all(n%q for q in range(2,isqrt(n)+1)) for n in (p,d))

def mul(a,b,m):
    return tuple(sum(a[2*i+h]*b[2*h+j] for h in (0,1))%m
                 for i in (0,1) for j in (0,1))

def power(j,m):
    a,b = I,T
    while j:
        if j&1:
            a = mul(a,b,m)
        j //= 2
        b = mul(b,b,m)
    return a

def residual(j,m):
    x,y,_,_ = power(j,m)
    return (70*(x+y)**2-2)%m

assert power(d,p)==I and power(d,p*p)==(1,199*p,172*p,1)
assert power(d*p,p*p)==I and 276**2%p==15 and 150**2%p==p-13
for a,s,A,B,j1,r,E in ((10,1,445,372,76968,328,187),
                        (228,-1,73,107,37512,150,294)):
    assert pow(280,2*a+1,p)==(-6+s*150)*pow(7,-1,p)%p
    assert residual(a,p*p)==p*A
    assert (residual(a+d,p*p)-p*A)%(p*p)==p*B
    assert j1==a+d*(-A*pow(B,-1,p)%p) and j1%p==r
    assert residual(j1,p**3)==p*p*E
assert power(2400,60)==I and residual(2400,p*p)==p*333
assert residual(0,p)==68==2**2+8**2
assert [next(j for j in range(1,20) if power(j,q)==I) for q in (2,3,5)] == [2,3,10]
assert {j for j in range(d) if residual(j,p)==0} == {10,228}
assert {j for j in range(d*p) if residual(j,p*p)==0} == {76968,37512}
print("PASS: full matrix orders, complete root census, affine lifts, native controls")
