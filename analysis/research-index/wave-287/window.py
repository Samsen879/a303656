"""Replay the unchanged physical ledgers with separate split routes."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
Z,H3,H5 = 35*2**58,53000**2,1000**2
BASE = 224201585006408
TARGET = 695459221
D = 10**24

def verified(name, digest):
    raw = (HERE/"sources"/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw.decode()

@cache
def marked(F,root,ln,Z,c,u,G,p):
    j = next(j for j in range(1,100) if p**j>Z)
    assert (p,j) in ((5,28),(17,16))
    assert p**(j-1)<=Z<p**j
    scale = F(p,(p-1)*Z)
    b = scale*scale*F(15,37)*(F(297,250)*ln(1/scale)[1]+F(86,125))
    geo = F(3,8)+(j*j+F(j,2) if p==5 else 0)
    e = F(50,9)*G/Z*(1/c+geo/c**2)
    return (root(b)+root(e))**2+26*(1+2*u)/(Z*c)

def revised(F,root,ln,Z,c,u,G,WI,T,f,V,high,S,mode):
    p5 = marked(F,root,ln,Z,c,u,G,5)
    raw = f*V*(F(119,135)*high+F(16,135)*p5)
    s5 = F(13,15)*S+root(F(27,10))/15*S+2*f*root(F(2,75))*root(T)*root(F(2,5)*WI)/(F(3,5)*c)
    if mode=="split5":
        return raw,s5
    if mode=="split5_parity":
        return raw,(F(43,50)+root(F(6))/30)*S+2*f*root(T)*root(WI)/(15*F(3,5)*c)
    assert mode=="split17"
    p17 = marked(F,root,ln,Z,c,u,G,17)
    gamma = F(3788911,4647375)
    sigma = F(1109,520200)*F(7,9)
    return (f*V*(gamma*high+(1-gamma)*(p5+p17)),
            F(81,85)*s5+root(sigma*F(27,40))*S+
            2*f*root(sigma*T)*root(F(47,1700)*WI)/(F(3,5)*c))

def engines():
    a = verified("root_s66_window_replay.py",
                 "f9b484cc86007f5f7274e666ea140799613d942a228035e0e8a9a06805234533")
    a = a.split("assert gate(66")[0]
    a = a.replace("44 < L < U < 52 and Z > 2**64","40 < L < U < 52 and Z > 2**57 and Z>=3**31")
    a = a.replace("4*60001+400","4*60011+400").replace("BH=F(2880,10**18)","BH=INPUT_TAIL")
    a = a.replace("    payment =", "    costs[1],costs[5]=revised(F,root,ln,Z,c,u,Gs,WI,Dtest,f,V,high,costs[5],MODE)\n    payment =")
    b = verified("independent_s66_gate.py",
                 "6c57305fe707e543cea1889a93330dbd6b223502f02667ed2fb213239bfa81a7")
    b = b.replace("44<L<U<52 and Z>2**64","40<L<U<52 and Z>2**57 and Z>=3**31")
    b = b.replace("4*60001+400","4*60011+400")
    b = b.replace("    ticks=", "    ledger[1],ledger[5]=revised(Q,sqrtq,logq,Z,c,uc,G,WI,test,f,V,high,ledger[5],MODE)\n    ticks=")
    ns,nt = {"revised":revised},{"__name__":"audit","revised":revised}
    exec(compile(a,"max slope","exec"),ns)
    exec(compile(b,"adjacent pools","exec"),nt)
    return ns,nt

def control_window():
    assert 2**(65-13)>4*60011+400 and Z>=3**31
    assert F(1,420*40)+F(1,2**57)<F(1,10**4)
    assert F(10001,10000)+F(51,50)*(F(1,2**28)+F(76,2**38))<F(1001,1000)
    assert (35*2**58).bit_length()==64 and 17**15<=Z<17**16 and 5**27<=Z<5**28
    floor = lambda x:x.numerator//x.denominator
    example = 10**5
    labels = Counter(3**c+5**d for c in range(4) for d in range(3))
    assert labels[28]==2 and sum(labels.values())==12
    for y in (F(example),F(example*2+1,2),F(3*example+1,3),F(3*example+2,3)):
        n = floor(2*y)-floor(y)
        assert abs(n-y)<=F(1,2)
        assert all(floor(2*y-t)-floor(y-t)==n for t in labels)
        assert all((2*y-t)-(y-t)==y for t in labels)
    print("endpoint controls actual count, 2 copies of shift 28",flush=True)

if __name__=="__main__":
    control_window()
    ns,nt = engines()
    targets = [
        (1886000000,"split17",695458703),
        (1837406215,"split17",689528228),
        (1775069970,"split17",None),
        (1635120103,"split5",687777242),
        (1635120103,"split5_parity",673353662),
        (1635120103,"split17",664809860),
        (1577360025,"split5",680135282),
        (1577360025,"split5_parity",665711701),
        (1577360025,"split17",657741832),
    ]
    for tail,mode,value in targets:
        ns["INPUT_TAIL"] = F(tail,D)
        ns["MODE"] = nt["MODE"] = mode
        with redirect_stdout(StringIO()):
            v = ns["gate"](65,Z,53000,1000)
            other = nt["run"](65,Z,H3,H5,BH=F(tail,D),assert_default=False)
        assert other["payment"]==v and v<=TARGET
        if value is not None:
            assert v==value
        assert BASE+v+2==other["cap"]
        print("both exact",tail,mode,v,other["cap"],"margin",TARGET-v,
              "ledger",other["ticks"],flush=True)
