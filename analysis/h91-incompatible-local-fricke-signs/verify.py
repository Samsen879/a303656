from itertools import product
from math import gcd, prod

p = 8566145281
M = p*p
assert p-1 == 256*81*5*7*11*29*37 and pow(19,p-1,p) == 1
assert all(gcd(p,pow(19,(p-1)//q,p)-1) == 1
           for q in (2,3,5,7,11,29,37))

lam,u,v = 39759942342883509002,32454489271142708123,70862877015460299769
def tr(z):
    return (z+pow(z,-1,M))%M

assert tr(lam) == 38
assert (tr(u)+tr(v)+356)%M == (tr(u)*tr(v)-49284)%M == 0
assert gcd(M,tr(pow(lam,34649190674466984000,M))-1) == p

N = 9*29*37
H = -pow(lam,-20160,M)%M
omega = pow(pow(lam,3903270263807967360,M),N//3,p)
x,y = (z if pow(z,N//3,p) == omega else pow(z,-1,M)
       for z in (pow(u,4032,M),pow(v,63360,M)))
assert (x%p,y%p) == (pow(H,2284,p),pow(H,3307,p))

signs = tuple(product((1,-1),repeat=2))
def fricke_product(h,X=x,Y=y):
    U = pow(H,-2401*h,M)
    return prod((U*pow(X,e*h,M)*pow(Y,f*h,M)-1)%M
                for e,f in signs)%M

for k,sign in ((29,(1,1)),(37,(-1,-1)),(9,(-1,-1))):
    assert [(e,f) for e,f in signs
            if (2284*e+3307*f-2401)%k == 0] == [sign]
    assert gcd(M,fricke_product(N//k)) == p

assert gcd(M,fricke_product(1)) == 1
assert gcd(M,fricke_product(1,pow(v,4032,M),pow(u,63360,M))) == 1
print("PASS incompatible local signs at exact signed depth one")
