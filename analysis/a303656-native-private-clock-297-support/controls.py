from math import gcd, isqrt, lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
j,w=K//U,W//U
labels=((C,C),(K+U,U),(K,U+W))
marks=(64,27,103,127,131,151)
L=lcm(*marks)

def N(k):
    return D*((2+L*k)**2+179**2)

def res(k,m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    out=[(G*N(k)+H-h)%M for h in hs]
    assert all(z%G==0 for z in out)
    return tuple(z//G for z in out)

assert j-1==(w-1)*3*19*239*9497 and w-1==25*8965133
assert all(all(p%d for d in range(2,isqrt(p)+1))
           for p in (3,5,19,239,9497,8965133))
assert G*N(2**100)<2**512 and C>512
for k in (0,82,975):
    assert tuple(N(k)%m for m in marks)==(16,2,0,73,0,0)

X,Y=pow(3,U,2251),pow(5,U,2251)
from pathlib import Path
A,B=map(int,Path('moduli.txt').read_text().split())
assert (A.bit_length(),B.bit_length())==(1234,1507)
for M in (A,B):
    for k,want in ((0,(4,1)),(82,(9004,1)),(975,(4,2251))):
        assert tuple(gcd(M,z) for z in res(k,M))==want

p=2251
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert (X%p,Y%p)==(2232,361)
assert pow(X,5,p)==pow(Y,5,p)==1
assert res(82,p*p)==(150*p,4960102) and 4960102%p==1149
assert res(975,p*p)==(4158699,1650*p) and 4158699%p==1102

def stripped(m):
    return tuple(res(0,d*m)[i]//d for i,d in enumerate((7540,13)))
assert (stripped(4),stripped(7),stripped(13))==((1,1),(6,1),(10,2))

ss=(3**4+1,3**2+5**2,1+5**2)
assert ss==(82,34,26)
for n in (135,163):
    a,b=(n-h for h in ss[1:])
    assert gcd(a,b)==1 and a%4==b%4==1
    assert (pow(a,3,7),pow(b,3,7))==(6,1)
    assert (pow(a,6,13),pow(b,6,13))==(1,12)
assert [h+x*x+y*y for h,(x,y) in zip(ss,((2,7),(1,10),(3,10)))]==[135]*3
assert 163-82==9**2 and 163-26==4**2+11**2 and 163-34==3*43
print("297 empty odd supports at k=0; two private 2251 controls pass")
