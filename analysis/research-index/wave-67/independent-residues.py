from ast import literal_eval
from json import loads
from math import gcd,isqrt,lcm
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def rebuild():
    D,d=2396217167350200,2662463519278
    assert D==900*d
    data=loads((ROOT/"inputs/wave65-arithmetic.json").read_text())["protected"]
    B,step=int(data["base"]),int(data["step"])
    src=(ROOT/"sources/1275/residues.py").read_text()
    rows=literal_eval(next(r.split("=",1)[1].strip() for r in src.splitlines() if r.startswith("rows_expected")))
    assert len(rows)==31 and len({p for p,t in rows})==31
    N=30*lcm(*(p*p for p,t in rows))
    # Accumulate the continued-fraction matrix modulo N. Cube with the norm-one formula.
    a0=isqrt(d)
    A,m,q=a0,0,1
    M=(1,0,0,1)
    seen=set()
    while True:
        a,b,c,e=M
        M=((a*A+b)%N,a,(c*A+e)%N,c)
        m=q*A-m
        q,r=divmod(d-m*m,q)
        assert not r and q>0 and (m,q) not in seen
        seen.add((m,q))
        if (m,q)==(a0,1):
            break
        A=(a0+m)//q
    x,_,y,_=M
    assert len(seen)==150878 and (x*x-d*y*y)%N==1
    sy=(y*(4*x*x-1))%N
    assert not sy%30
    U,V=(4*x*x*x-3*x)%N,sy//30

    def power(k,q):
        a,b=1,0
        for bit in bin(k)[2:]:
            a,b=(2*a*a-1)%q,(2*a*b)%q
            if bit=="1":
                a,b=(U*a+D*V*b)%q,(V*a+U*b)%q
        return a,b

    def raw(k,c,e,q):
        y,w=power(k,q)
        Z=2*y*w%q
        return (c*(500*Z**4+180*Z*Z)+e)%q

    for p,t in rows:
        assert p>=5 and all(p%d for d in range(2,isqrt(p)+1))
        if p!=5:
            assert p%4==3 and gcd(2*D,p)==1
            assert power(4*step,p*p)==(1,0)
        assert raw(B,1,0,p)==t
        print(p,t)
    R,M,j=256670809,1370627844,79060463
    p,t=rows[-1]
    e=(R+M*j)%p
    d=(4*e*(t+4)-(1-5*e)**2)%p
    assert (p,d)==(4259,1386) and pow(d,(p-1)//2,p)==p-1

if __name__=="__main__":
    rebuild()
