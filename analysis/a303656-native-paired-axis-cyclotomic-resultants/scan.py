from math import gcd, isqrt, prod
Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
N=D*32045
labels=((C,C),(K+U,U),(K,U+W))
def res(m):
    M=G*m
    H,*h=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-z)%M for z in h]
    assert all(z%G==0 for z in ds)
    return tuple((N+z//G)%m for z in ds)
a,b=7540,13
for p, want in [(7,(6,1)),(13,(10,2))]:
    x=res(p*a)[0]
    y=res(p*b)[1]
    assert x%a==y%b==0
    assert (x//a,y//b)==want
    assert sorted(pow(z,(p-1)//2,p) for z in want)==[1,p-1]
assert tuple(pow(res(7*w)[i]//w,3,7) for i,w in enumerate((a,b)))==(6,1)
assert tuple(pow(res(13*w)[i]//w,6,13) for i,w in enumerate((a,b)))==(1,12)
limit=10_000_000
s=bytearray(b"\1")*(limit+1)
s[:2]=b"\0\0"
for p in range(2,isqrt(limit)+1):
    if s[p]:
        s[p*p::p]=b"\0"*((limit-p*p)//p+1)
ps=[p for p in range(10001,limit+1) if s[p]]
bands=[sum(s[max(10001,j*1_000_000+1):(j+1)*1_000_000+1]) for j in range(10)]
assert bands==[77269,70435,67883,66330,65367,64336,63799,63129,62712,62090]
assert len(ps)==sum(bands)==663350
for j in range(0,len(ps),184):
    mod=prod(ps[j:j+184]); assert tuple(gcd(z,mod) for z in res(mod))==(1,1)
print(len(ps),bands,"character matrix nontrivial independent")
