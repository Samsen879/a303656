from fractions import Fraction as F
from math import gcd

L, P = 864*65, 216*65
a,b,c,e = 5850,2933,1462,733
assert gcd(a,b)==1 and a*e-b*c==4

def num(a,b,c,e):
    return 36*(a*a+b*b)+c*c+e*e-48

G={}
for alpha in (73,181):
    G[alpha]=set()
    for t in range(L):
        C,E=c+a*t,e+b*t
        n=num(a,b,C,E)
        if C%2==E%2==0 and (n-4*alpha)%864==0 and n*(n+96)%65==0:
            G[alpha].add(t)
    gates={}
    for l,mod in ((32,64),(27,243),(5,125),(13,169)):
        gates[l]=set()
        for t in range(l):
            C,E=(c+a*t)%mod,(e+b*t)%l
            assert (a*E-b*C-4)%mod==0
            n=num(a,b,C,E)
            hit=(n-4*alpha)%l==0 if l in (32,27) else n*(n+96)%l==0
            if hit and (l!=32 or C%2==E%2==0):
                gates[l].add(t)
    assert list(map(len,gates.values()))==[4,6,3,4]
    assert G[alpha]=={t for t in range(L)
                      if all(t%l in s for l,s in gates.items())}
    assert len(G[alpha])==288
    assert {(t+P)%L for t in G[alpha]}==G[alpha]
assert {(t+P//2)%L for t in G[73]}==G[181]
assert {(t+P//2)%L for t in G[181]}==G[73]

def split5(c):
    n=num(25,1,c,(c+4)//25)
    return n*(n+96)%5==0

assert [c for c in range(21,125,25) if split5(c)]==[21,96,121]
for e in range(0,25,5):
    c=(25*e-4)*pow(3,-1,625)%625
    assert num(25,3,c,e)%25==0  # d=25 has at least five local roots

def cut(b):
    q=49+b*b
    return 2720<32*q and 16*q<=2720

assert 32*(49+6**2)==2720 and not cut(6)
assert 16*(49+11**2)==2720 and cut(11)

M=a*L
assert ((M-1+M//2)%M)-M//2==-1
for ell in (-M//2,M//2):
    for base in (-F(1,100),F(1,100)):
        z=base-F(ell,M)
        assert F(3,8)<z-(z//1)<F(5,8)

assert F(1,10)+F(3,80)==F(11,80)
assert F(1,5)+F(2,3)-1+F(3,40)+F(29,2000)==-F(263,6000)
assert -1+F(1,40)+F(1,5)+F(3,4)+F(3,2)*F(29,2000)==-F(13,4000)
print("PASS", len(G[73]), len(G[181]))
