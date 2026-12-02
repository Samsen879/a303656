from pathlib import Path
f=Path(__file__).resolve().with_name("replay_triangle.py")
exec(compile(f.read_bytes(),str(f),"exec"))
from hashlib import sha256
M=2*T
divs=[1]
for pr,ee in factor(M):
    divs=[u*pr**k for u in divs for k in range(ee+1)]
small=sorted(t for t in divs if t<=6368)
assert len(small)==395
maximal=[x for x in small if not any(y>x and y%x==0 for y in small)]
blocks=sorted({x if x%2==0 else 2*x for x in maximal}|{40320,8*3797,8*4799,8*6367})
assert len(blocks)==99 and all(M%x==0 and x%2==0 for x in blocks)
assert sum(any(y%x==0 for y in blocks) for x in divs)==426
def plainmul(v,w):
    a,b=v;c,d=w
    return a*c+10*b*d,a*d+b*c
def rawpower(base,k):
    out=(1,0)
    for bit in bin(k)[2:]:
        out=plainmul(out,out)
        if bit=="1":out=plainmul(out,base)
    return out
for N in blocks:
    x,y=rawpower(beta,N//2)
    C=2*abs(y)
    while (g0:=gcd(M,C))>1:C//=g0
    if C>1:
        _,b5=mul(power(gamma,j,C),power(B(C),ne%N,C),C)
        dm=pow(31,2*j,C)
        v=(4*pow(b5,4,C)+36*dm*pow(b5,2,C)+125*dm*dm)%C
        assert gcd(v,C)==1
    print(N,C.bit_length(),1,flush=True)
assert [{z for z in range(r) if (100*z*z+36*z+5)%r==0} for r in (191,643)]==[{7,176},{344,633}]
def square(x,r):return x%r==0 or pow(x%r,(r-1)//2,r)==1
assert all(not any(square(z,r) and square(1+250*z,r) for z in zs)
  for r,zs in ((191,(7,176)),(643,(344,633))))
print("PASS full 99 parent blocks on 426 exact orders and both coordinate-square controls")
