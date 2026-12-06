from fractions import Fraction as F
from math import isqrt

C = 20186395111860173428050
nu = C//2-16
b = nu//10+1
assert 2*b+2 < nu//4 and b>4
assert 11+F(10**6,4*69**3)<12
assert min(82-43,125-82+43)>24
assert 2**2320<5**1000
print("bit lower bounds", 2320*b//1000+1, 2320*3*b//1000+1,
      2320*9*nu//25000+1, 2320*nu//1000+1)

H,h1,h2 = 3**9+5**9,1+5**7,3**3+5**3
d,T = (H-h1)//2,(h1-h2)//2
p,R = 50,isqrt(H//2)+1
Vmax = 450
marks = (13,13,45,23,10,77)

def inverse(k):
    # s = 7 mod 25 and s = 2 mod 4.
    s0 = 7
    f = (d+T*k)%25
    if f%5==0:
        return None
    B = 4*T*s0*pow(f,-1,25)%25
    j = (B-(1+s0*s0)//25)*pow(2*s0,-1,25)%25
    s = s0+25*j
    return s+625*((2-s)*pow(625,-1,4)%4)

def physical(s,k):
    if s%100!=82 or k%4!=1:
        return
    A = 1+s*s
    if (T-A)%2 or A%25 or A%125==0:
        return
    c = (T-A)//2
    E,rem = divmod(d+T*k+A*k*(k-1),4)
    if rem or E%5==0 or (A//25*E-2*c*s)%25:
        return
    V = F(E,25)-p//2
    if abs(V)>=Vmax:
        return
    Y = p+V-k*s
    X = c-s*Y
    N = (X+k)**2+V*V
    if not 0<N<=F(H,2):
        return
    assert N.denominator==1
    if tuple(int(N)%m for m in (64,27,103,127,131,151))!=marks:
        return
    n = int(H+2*N)
    sig = 1 if s%5==2 else -1
    for h,(x,y) in zip((H,h1,h2),((X+k,V),(X,Y),(X+1,Y+s))):
        u,v = (-7*x-24*sig*y)/25,(24*sig*x-7*y)/25
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==n-h
    return n

for ka,kb,sa,sb,want in (
    (-163,-67,-3000,-18,{(-18,-87):3113314}),
    (69,165,18,3000,{}),
):
    ks = range(ka,kb+1,4)
    slots = {inverse(k):k for k in ks if inverse(k) is not None}
    assert len(slots)==20
    bound = F(p+Vmax+2*R,min(abs(ka),abs(kb)))
    swept = [s for s in range(sa,sb+1) if s%100==82 and abs(s)<=bound]
    assert len(swept)<=1
    trial = [(s,slots[s%2500]) for s in swept if s%2500 in slots]
    found = {(s,k):n for s,k in trial if (n:=physical(s,k))}
    direct = {(s,k):n for s in range(sa,sb+1)
              for k in ks if (n:=physical(s,k))}
    assert found==direct==want
    print(ka,kb,len(slots),len(trial),found)
