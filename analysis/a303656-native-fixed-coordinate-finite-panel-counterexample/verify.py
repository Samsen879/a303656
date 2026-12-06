from math import isqrt,lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
marks=(64,27,103,127,131,151)
L=lcm(*marks)

def read(k,m):
    M=G*m
    H,*hs=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    rs=[(G*D*((2+L*k)**2+179**2)+H-h)%M for h in hs]
    assert all(r%G==0 for r in rs)
    return tuple(r//G for r in rs)

ps=(1000000007,1000000087,2147483647)
assert ps[0]*ps[1]*ps[2]==2147483848863464125817541023
for p,want in zip(ps,((-1,1),(-1,1),(1,-1))):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    z=[(4-r*pow(D,-1,p))%p for r in read(0,p)]
    chi=tuple(pow(t,(p-1)//2,p) for t in z)
    assert chi==tuple(v%p for v in want)

q=117825508651
assert all(read(0,q))
assert read(0,64)==(20,9)
assert tuple(D*32045%m for m in marks)==(16,2,0,73,0,0)
N=10_000_000
s=bytearray(b"\1")*(N+1)
s[:2]=b"\0\0"
for d in range(2,isqrt(N)+1):
    if s[d]:
        s[d*d::d]=b"\0"*((N-d*d)//d+1)

# Store only the compressed step modulo the two certificate moduli.
mod=ps[0]**2*ps[2]**2
m0=5*13**2*29*q
assert m0<2**64 and L<2**39 and 2*G*D<2**111
num=0
for p in range(3,N+1,4):
    if s[p] and L%p:
        num+=1
        m0=m0*p%mod
bits=24*num+64
assert (num,bits)==(332393,7977496)
assert 2*(bits+32+39+1)+111<16000000<C

for i,p in ((0,ps[2]),(1,ps[0])):
    z=(4-read(0,p)[i]*pow(D,-1,p))%p
    a=pow(z,(p+1)//4,p)
    assert a and a*a%p==z
    t=(a-2)*pow(L*m0,-1,p)%p
    if read(m0*t,p*p)[i]==0:
        t+=p
    r=read(m0*t,p*p)
    assert 0<=t<2*p and r[i]%p==0 and r[i] and r[1-i]%p
    print(i+1,p,t,r)
