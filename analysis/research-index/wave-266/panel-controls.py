"""Recover denominator-hit tuples from authenticated #2232 replays."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from math import gcd, isqrt
from pathlib import Path
from sys import argv

HERE=Path(__file__).resolve().parent
ANCHOR=HERE/"sources/2224/exchange13.py"
WIDER=HERE/"sources/2232/wider13.py"


def control(args,expected):
    code=WIDER.read_text()
    marker='        nden += 1\n'
    assert code.count(marker)==1
    code=code.replace(marker,marker+'        recovered.append((c,u,v))\n')
    env={"recovered":[]}
    saved=argv[:]
    try:
        argv[:]=[str(WIDER),str(ANCHOR),*map(str,args)]
        with redirect_stdout(StringIO()):
            exec(compile(code,str(WIDER),"exec"),env)
    finally:
        argv[:]=saved
    rows=env["recovered"]
    got=sha256("".join(f"{c},{u},{v}\n" for c,u,v in rows).encode()).hexdigest()
    assert got==expected
    return env,rows


def main():
    p=5301533
    env,rows=control((p,1,p,4),"a851b95126e385b703847b7e5547a9e1219687149a372291b9cccc4898e233e8")
    a0,b0,R,M=map(env.get,("a0","b0","R","M"))
    def val(a,p):
        v=0
        while a%p==0:
            a//=p
            v+=1
        return v
    rows0=(73,1181,29,5501,53,956353,p)
    assert {q:(val(a0,q),val(b0,q)) for q in rows0}=={
        73:(1,0),1181:(0,0),29:(0,0),5501:(0,0),53:(0,0),956353:(0,1),p:(1,0)}
    assert len(rows)==12
    for c,u,v in rows:
        q=v//p
        assert v==p*q and gcd(u*q,p)==1 and a0%v==0 and b0%u!=0
        center=1 if 2*u<=3*v else 2
        assert 2*q*abs(u-center*v)>=M//p
        m=p*p
        a=(a0//v)*u%m
        b=b0*v*pow(u,-1,m)%m
        U=(169*a*a+b*b+R)*pow(26,-1,m)%m
        E=(20748,45220,13260,184756,15708,20020,12540)
        for i,k in enumerate(E,1):
            z=(U*U-pow(3,k,m))%m
            assert z and (z%p==0)==bool((i&7).bit_count()%2)
    print("2232: recovered all 12 Q-transfer denominator hits and independently verified exact Q^2 reads, failed numerator division, and old Legendre exclusion.")

    env,rows=control((1181,1,1,4),"4e68427eb6582b84dd2bf92db664a8babca6268b2ed5ab083bc811cd44cedc27")
    assert len(rows)==2 and sum(2*v*abs(u-(1 if 2*u<=3*v else 2)*v)>=env["M"] for _,u,v in rows)==1
    assert all(env["a0"]%v==0 and env["b0"]%u for _,u,v in rows)
    print("2232: both 1181 denominator hits recovered, exactly one fails the original Legendre filter.")


if __name__=="__main__":
    main()
