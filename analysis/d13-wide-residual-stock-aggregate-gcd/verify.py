from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import subprocess, sys

K = 22610
B, C = 3**92378, 3**K
A, S = (B-C)//2, (B+C)//2
Q = 169*A*S
W = 16*3**(2*K)*2197
R, rem = divmod(Q,W)
assert not rem and R>1
m = 2*3**(K+1)
V = isqrt(2*B*B+25)
rmax = isqrt(169*(V*V-B*B))
a = 5*rmax//8+173
b = a+262144*m-1
assert 0<a<b<rmax

def floor_root(t):
    z = (t+isqrt(t*t+4*Q))//2
    assert z>0 and z*(z-t)<=Q<(z+1)*(z+1-t)
    return z

span=[]
for sign, high, count in ((-1,False,200540),(-1,True,28),(1,False,61604),(1,True,92)):
    t, u = (a,b) if (sign==1)==high else (-b,-a)
    low = floor_root(t)
    low += low*(low-t)<Q
    T = m*(2197 if high else 1)
    assert W%T==0
    L, U = (low+T-1)//T, floor_root(u)//T
    assert U-L+1==count
    assert L*T>=low>(L-1)*T
    assert U*T<=floor_root(u)<(U+1)*T
    span.append((L,U,T))

def mul_replay(R,pairs,s,exe):
    data = f"{R:x}\n"+"".join(f"{l:x} {n}\n" for l,n in pairs)
    g,k = subprocess.check_output([str(exe),str(s)],input=data,text=True).strip().split()
    return int(g,16),int(k)

if __name__=="__main__":
    exe = Path(sys.argv[1]).resolve()
    size = int(sys.argv[2]) if len(sys.argv)>2 else 32
    for stock, pairs in ((15,[(6,5)]),(72,[(7,3),(11,2)]),(300,[(54,89),(97,22)])):
        P=1
        for l,n in pairs:
            for j in range(l,l+n): P=P*j%stock
        assert mul_replay(stock,pairs,size,exe)[0]==gcd(stock,P)
    assert all(15%j for j in range(6,11))
    g,ops = mul_replay(R,[(l,u-l+1) for l,u,t in span],size,exe)
    assert g.bit_length()==882 and R%g==0
    for l,u,t in span:
        cap=(W//t)*g
        assert l>cap
        print(u-l+1,l.bit_length(),cap.bit_length())
    print("gcd",g.bit_length(),sha256(f"{g:x}".encode()).hexdigest(),"modular multiplications",ops)
