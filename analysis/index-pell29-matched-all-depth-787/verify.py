from math import gcd, isqrt
from pathlib import Path
from hashlib import sha1
import ast

ROOT=Path(__file__).resolve().parent
def constants(name,digest,keep):
    data=(ROOT/name).read_bytes()
    assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==digest
    found={}
    for s in ast.parse(data).body:
        if isinstance(s,ast.Assign) and len(s.targets)==1 and isinstance(s.targets[0],ast.Name):
            key=s.targets[0].id
            if key in keep:
                assert key not in found and isinstance(s.value,ast.Constant)
                found[key]=s.value.value
    assert set(found)==set(keep)
    return tuple(found[k] for k in keep)

A=constants('source766.py','f0aea002e0460d446db6eb44d3884ccb5da651dc',('R','M'))
raw=constants('source770.py','af474c7cdaf217e6c86f197e7178444bcd9a735e',('R0','M0','R','M'))
assert raw[:2]==A
B=raw[2:]

def pell(n,q):
    def mul(A,B):
        x,y=A
        u,v=B
        return (x*u+29*y*v)%q,(x*v+y*u)%q
    out,base=(1,0),(9801,1820)
    while n:
        n,i=divmod(n,2)
        if i:
            out=mul(out,base)
        base=mul(base,base)
    return out

def T(n,q):
    z=3*pell(n,q)[1]
    return (500*z**4+180*z*z)%q

p,h=787,131
assert all(all(n%i for i in range(2,isqrt(n)+1)) for n in (p,h))
assert p%4==3 and 9801**2-29*1820**2==1
assert pell(1,p)!=(1,0) and pell(h,p*p)==(1,225*p)
for (R,M),roots,slopes in zip((A,B),((29,105),(2,98)),((397,390),(157,630))):
    assert gcd(M,p*h)==1
    def f(k,q):
        return (T(R+M*k,q)+8)%q
    assert tuple(k for k in range(h) if f(k,p)==0)==roots
    assert tuple((f(k+h,p*p)-f(k,p*p))//p%p for k in roots)==slopes
    for k in roots:
        for e in range(1,6):
            step=h*p**(e-1)
            q=p**e
            assert f(k,q)==0
            a=f(k,q*p)//q
            b=(f(k+step,q*p)//q-a)%p
            assert b
            k+=step*(-a*pow(b,-1,p)%p)
            assert f(k,q*p)==0

def transfer(k,e):
    n=h*p**(e-1)
    return (B[0]+B[1]*k-A[0])*pow(A[1],-1,n)%n
k=1058875
assert (transfer(k,2),transfer(k,4))==(27746,6475137928)
r2=(T(A[0]+A[1]*transfer(k,2),p**3)+8)%p**3
assert r2 and r2%p**2==0
for r,m,n in ((*A,transfer(k,4)),(*B,k)):
    a=r+m*n
    assert (T(a,p**4)+8)%p**4==379*p**3
    assert (2*T(a,4259**2)+73)%4259**2==4259*4017
for (r,m,n),(q,z) in zip(((*A,transfer(k,4)),(*B,k)),((23,10),(719,607))):
    assert (T(r+m*n,q*q)+36)%(q*q)==q*z
print("Matched roots and all-depth unit slopes on the two literal Pell-29 progressions.")
print("Depth-three native control; insufficient matched precision changes it to depth two.")
print("PASS")
