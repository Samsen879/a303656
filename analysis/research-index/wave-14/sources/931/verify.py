from fractions import Fraction as F
from math import gcd

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
D1,D2 = [5**32+G*r*r for r in (46,104)]
assert gcd(2*D1,D2)==1 and D1%4==D2%4==1
L = 2*D1*D2
assert 5**65<L<5**66
assert gcd(23,D1)==gcd(52,D2)==1

def dyadic(r):
    e = r & -r
    M = 128*e
    Q = G*M
    H,h1,h2 = [(pow(3,a,Q)+pow(5,b,Q))%Q
               for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%Q,(h1-h2)%Q
    assert d%G==t%G==0
    d,t = d//G,t//G
    p = r*pow(5,nu,M)%M
    inv = pow(p//e,-1,128)
    slopes,pairs = set(),set()
    for s in range(M):
        A = 1+s*s
        if (t-A)%2:
            continue
        for k in range(M):
            f = (d+t*k+A*k*(k-1))%M
            if f%(2*e):
                continue
            q = f//e*inv%128
            V,c = (q-p)//2,(t-A)//2
            if ((c-s*(p+V)+A*k)**2+V*V)%64==16:
                slopes.add(s)
                pairs.add((s%16,k%16))
    return slopes,pairs

assert dyadic(46)==(
    set(range(2,256,4)),
    {(s,k) for s in (2,6,10,14) for k in (0,4,8,12)}
)
assert dyadic(104)==(set(range(4,1024,8)),{(4,6),(12,6)})

# Actual bounded labels at scale G=72.
C,K,U,W,G = 2508,2002,6,12,72
g = 5**(C//2-16)
N = 3**K*(3**U-1)
J = 5**(U+W)-5**U
E = 3**C-3**(K+U)-5**U
R = N%g
for r,d,want in ((46,2,(1,1)),(104,4,(2,0))):
    D = 5**32+G*r*r
    Lr = D*d//gcd(r//2,d)
    block = (N%Lr-R%Lr)*pow(g,-1,Lr)%Lr
    w,e = divmod((r//2)*block,D)
    x = F(1,2)+F(r*g*(N-J),2*(D*g*g+E))
    x0 = F(1,2)+F(r*N,2*D*g)
    epsilon = D*(x0-x)
    assert 0<epsilon<F(1,2)
    carry = 2*(e+F((r//2)*R,g)-epsilon)>=D
    assert ((w+carry)%d,int(carry))==want
    assert (w+carry)%d==x//1%d
    print(r,(w+carry)%d,int(carry))
