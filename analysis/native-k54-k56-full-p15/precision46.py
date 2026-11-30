import sys
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

stack,file=sys.argv[1:]
p=11
b=(Path(stack)/"rankzero_sixth.py").read_bytes()
assert sha256(b).hexdigest()=="ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5"
sys.argv=["rankzero_sixth.py",str(Path(stack)/"base205")]
ns={}
exec(b.decode().split("\nfor i,u in",1)[0],ns)
F,raw,_=ns["build"](14)
b=Path(file).read_bytes()
assert sha256(b).hexdigest()=="16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
s=b.decode().split("from hashlib import sha256")[0]
s=s.replace("return [q.numerator*pow(q.denominator,-1,M)%M for q in f]","return a,b,c,f")
e={}
exec(s,e)

def mod(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m
def graphs(v,L=17):
    return raw((1,47,9,0),v,L)[1]
def packed(x):
    return e["original"](x,p**17)
def key(i):
    return [i,(7-i)%p,(2-4*i)%p,(2-3*i)%p,5]

for i in range(p):
    for k in range(-1,5):
        v=key(i)
        if k>=0:
            v[k]+=p
        x=graphs(v,9)
        A,B,C,_=packed(x)
        for T,w in ((A,(2,8,1)),(B,(8,10,4)),(C,(4,5,2))):
            assert [mod(T[j],p**(j-11)) for j in (14,15,16)]==[
                p**(j-12)*c for j,c in zip((14,15,16),w)]
        for j in range(5):
            u=v.copy()
            u[j]+=p**3
            y=graphs(u,9)
            assert all((a-b)%p**5==0 for a,b in zip(x,y))
            DA,DB,DC=[[mod(Fraction(b-a,p**5),p**4) for a,b in zip(T,U)]
                      for T,U in zip((A,B,C),packed(y)[:3])]
            assert DC[15]%p==DC[16]%p**2==0
            for n in (30,31,32):
                z=sum(DA[k]*B[n-k]+A[k]*DB[n-k]-2*DC[k]*C[n-k]
                      for k in range(n-16,17))
                assert mod(z,p**(n-24))==0
print("JET 66 330")

for i,q,want in ((4,1,(1,4,4)),(6,0,(6,9,8))):
    v=key(i)
    v[4]+=p*q
    x=graphs(v)
    v[4]+=p**6
    y=graphs(v)
    assert all((a-b)%p**8==0 for a,b in zip(x,y))
    U,V=packed(x)[-1],packed(y)[-1]
    assert tuple(mod(g,p**17) for g in U)==F(x,p**17)
    assert tuple(mod(g,p**17) for g in V)==F(y,p**17)
    assert any(mod(g,p**14) for g in U)
    got=tuple(mod(V[j]-U[j],p**(j-14))//p**(j-15) for j in (29,30,31))
    assert got==want
    print("P8FAIL",i,got,ns["r"].digest(x),ns["r"].digest(y))
