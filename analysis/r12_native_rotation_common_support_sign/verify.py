from math import isqrt

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
a,b,L = K//U,1+W//U,U//2
assert K%U == W%U == 0 and a%2 == 0 and b%2 == 1

def order(z,p):
    w = 1
    for k in range(1,p):
        w = w*z%p
        if w==1:
            return k

for p,expected in (
    (37,   (36,4,9,18,36,888,592,1)),
    (1093, (1092,1092,182,7,1092,397852,797890,1092)),
    (409,  (204,51,204,204,17,19632,15135,266)),
):
    assert all(p%d for d in range(2,isqrt(p)+1))
    r = pow(3,a+1,p)*pow(5,-1,p)%p
    s = pow(3,a,p)*pow(pow(5,b,p),-1,p)%p
    t = 3*pow(5,b-1,p)%p
    m = p*p
    h1 = (pow(3,K+U,m)+pow(5,U,m))%m
    h2 = (pow(3,K,m)+pow(5,U+W,m))%m
    assert tuple(order(z,p) for z in (r,s,t,3,5)) \
           + (h1,h2,pow(t,L,p)) == expected
    assert (pow(p,2,5)==1) != (pow(p,33,67)==1)
print("PASS")
