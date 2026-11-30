from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha1,sha256
from itertools import product
from json import dumps,loads
from math import gcd,isqrt,lcm
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
SEED={7,19,31,11,71}


def pins():
    for row in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    m=ROOT/"manifest.json"
    if m.exists():
        for row in loads(m.read_text())["files"]:
            b=(ROOT/row["path"]).read_bytes()
            assert (len(b),sha256(b).hexdigest())==(row["bytes"],row["sha256"])


def factor(n):
    out={}
    p=2
    while p*p<=n:
        while n%p==0:
            n//=p
            out[p]=out.get(p,0)+1
        p+=1
    if n>1:
        out[n]=1
    return out


@cache
def order(a,p):
    x=a
    j=1
    while x!=1:
        x=x*a%p
        j+=1
        assert j<p
    return j


def plot_rows(n):
    sieve=bytearray(b"\1")*(n+1)
    sieve[:2]=b"\0\0"
    for i in range(2,isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i]=b"\0"*((n-i*i)//i+1)
    rows={}
    for p in range(7,n+1,4):
        if not sieve[p] or p in SEED:
            continue
        a,b=order(9,p),order(pow(5,18,p),p)
        y=max([p]+[l**(e+1) for t in (a,b) for l,e in factor(t).items()])
        u,v=order(pow(3,630,p),p),order(pow(5,90,p),p)
        assert (u,v)==(a//gcd(a,315),b//gcd(b,5))
        rows[p]=(y,a,b,u,v)
    return rows


def read(p,i,j):
    return (pow(9,315*i,p)+pow(5,5+90*j,p))%p


def haar():
    Y=10**8
    x=isqrt((Y-1)//2)
    rows=plot_rows(x)
    # Check the complete actual prefix preceding 199 and positive complement target completion.
    old={p:r for p,r in rows.items() if r[0]<199}
    assert rows[199][0]==199
    block=[p for p,r in old.items() if r[3]%11==0 or r[4]%11==0]
    assert block==[23,67] and all(old[p][-2:]==(11,11) for p in block)
    assert rows[199][-2:]==(11,11)
    assert all(read(p,0,0) for p in block)
    targets={p:next(t for t in (0,1) if t!=read(p,0,0)) for p in old if p not in block}
    assert all(read(p,0,0)!=t for p,t in targets.items())
    h=Counter()
    for i,j in product(range(11),repeat=2):
        if read(23,i,j)!=0 and read(67,i,j)!=0:
            h[read(199,i,j)]+=1
    assert sum(h.values())==100
    increments=[F(199*(100-h[t]),198*100) for t in range(199)]
    assert sum(increments)==199
    assert (increments[141],increments[0],sum((r-1)**2 for r in increments)/199)==(
             F(9751,9900),F(199,198),F(4067,98010000))
    delayed=[p for p,r in rows.items() if p<=199<r[0]]
    assert delayed
    print("1279 all literal old rows before 199; exact one-step ratios and variance")

    panel={p:r for p,r in rows.items() if r[0]<=463}
    cap={17:[],19:[]}
    retained={}
    for p,(y,a,b,u,v) in panel.items():
        gs=[l for l in cap if u%l==0 or v%l==0]
        assert len(gs)<=1
        if not gs:
            retained[p]=(u,v)
            continue
        l,=gs
        assert 463/2<l*l<=463 and u%(l*l) and v%(l*l)
        # Simultaneous residue deletion uses coprime CRT complements.
        ku,kv=u//gcd(u,l),v//gcd(v,l)
        boxes={}
        for i,j in product(range(u),range(v)):
            h=boxes.setdefault((i%ku,j%kv),Counter())
            h[read(p,i,j)]+=1
        biggest=max(max(h.values()) for h in boxes.values())
        assert all(sum(h.values())==l*l for h in boxes.values())
        cap[l].append([p,biggest])
    assert cap=={17:[[103,4],[239,6],[307,3],[443,17]],19:[[191,6],[419,4]]}
    A,B=(lcm(*(r[i] for r in retained.values())) for i in (0,1))
    U,V=(lcm(*(r[i] for r in panel.values())) for i in (3,4))
    assert (A,B,U*V//(A*B))==(6435,15015,104329)
    P=F(1)
    for l,data in cap.items():
        P*=1-sum(F(m,l*l) for _,m in data)
    assert P==F(90909,104329)
    print("1282 native simultaneous 17/19 peel",P,"state reduction",U*V//(A*B))

    # All these rows activate sufficiently early, and cannot read an allowed top digit.
    assert (len(rows),max(r[0] for r in rows.values()))==(455,12187081)
    assert all(p*p<Y for p in rows)
    C,D=(lcm(*(r[i] for r in rows.values())) for i in (3,4))
    sizes=[z.bit_length() for z in (C,D,C*D)]
    assert sizes==[1631,1637,3268]
    print("1284 mandatory rows",len(rows),"axis and product bit lengths",sizes)
    return {"1279":{"old_retained_before_199":sorted(old),"delayed_primes_at_199":delayed,
                     "normalization_ratio_141":"9751/9900","normalization_ratio_0":"199/198",
                     "variance":"4067/98010000"},
            "1282":{"row_caps":cap,"core_periods":[A,B],"full_periods":[U,V],
                    "mass_ratio_lower":str(P),"state_reduction":U*V//(A*B)},
            "1284":{"mandatory_rows":len(rows),"largest_mandatory_activation":max(r[0] for r in rows.values()),
                    "axis_and_product_bits":sizes,"axis_product_mod_1000000007":[v%1000000007 for v in (C,D,C*D)]}}


def pell_coefficients():
    D,d=2396217167350200,2662463519278
    data=loads((ROOT/"inputs/wave65-arithmetic.json").read_text())["protected"]
    index,step=int(data["base"]),int(data["step"])
    q0=41*40*123
    N=30*q0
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

    y0,w0=power(index,q0)
    z0=(2*y0*w0)%q0
    j,r=divmod((50*z0*z0+9-41*9)%q0,41*40)
    assert not r and power(4*step,41)==(1,0)
    A,B=122+533*j,19+83*j
    coeff=(122**2-41*19**2,2*(122*533-41*19*83),533**2-41*83**2)
    assert coeff==(83,738,1640)
    W=(A*A-41*B*B)%123
    assert A%41==40 and W%3==2
    assert (328*W-raw(index,1,8,328*123))%(328*123)==0

    # lambda in the integral basis of the biquadratic ring; rational and theta coefficients of its norm.
    nr=F(7*7+5*5+2*41,4)
    ni=F(2*(7+5),4)
    assert (nr,ni,nr*nr-41*ni*ni)==(39,6,45)
    for x,y,z,w in product(range(4),repeat=4):
        if (x-y)%2==0 and (z-w)%2==0 and (x*x+z*z+41*(y*y+w*w))%4==0:
            assert (y*y+w*w)%2==0 and (z*y-x*w)%2==0

    # The earlier j=11, d=3 nonprotected control goes both ways through the ellipse.
    A1,B1=122+533*11,19+83*11
    x,y,z,w=204,32,244,42
    H=y*y+w*w
    l=(z*y-x*w)//2
    X=41*(H//2)-9*A1
    assert X*X+41*l*l==81*(A1*A1-41*B1*B1)
    # G = y-iw, with explicitly checked F_g and recovered first coordinate.
    assert (x*y+z*w,z*y-x*w)==(18*B1,2*l)
    assert (x-y)%2==(z-w)%2==0
    print("1285 exact Norm 45, norm-line coefficients, protected residues, ellipse parity")
    return {"j_mod123":j,"A_mod123":A%123,"B_mod123":B%123,"W_mod123":W,
            "norm_lambda_coefficients":[39,6],"absolute_norm_lambda":45,
            "norm_line_coefficients_ascending":coeff,"other_ellipse_control":{"j":11,"d":3,"X":X,"ell":l}}


if __name__=="__main__":
    pins()
    r=haar()
    r["1285"]=pell_coefficients()
    path=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        path.write_text(dumps(r,indent=2)+"\n")
    elif path.exists():
        assert loads(dumps(r))==loads(path.read_text())
