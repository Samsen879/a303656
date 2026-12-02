"""Independent adjacent-pooling reconstruction of the fixed s=61 diagnostic."""
from fractions import Fraction as F
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
SRC=ROOT/"sources"/"2458"/"bundle.py"
snapshot=[]
confirmed=[]
rows=[]


def capture(R,d):
    snapshot.append((R.copy(),d.copy()))


def pool(R,d,root,lower=False):
    blocks=[]
    for a,b,norm in zip(R,R[1:],d):
        blocks.append((a-b,norm))
        while len(blocks)>1:
            t1,d1=blocks[-2]
            t2,d2=blocks[-1]
            if t1*d2>=t2*d1:
                break
            blocks[-2:]=[(t1+t2,d1+d2)]
    return 2*sum(root(t*v,lower=lower) for t,v in blocks)


def invoice(root,c,WI,Dtest,f,costs):
    R,d=snapshot[-1]
    assert len(d)==62 and len(R)==63
    assert len(confirmed)<2
    sig=F(1109,520200)
    def signed_price(rr,dd,trans=True,lower=False):
        def r(x):
            return root(x,lower=lower)
        mult=F(81,85)*(13+r(F(27,10)))/15+r(sig*F(7,9)*F(27,40))
        transient=F(81,85)*2*f*r(F(2,75))*r(Dtest)*r(F(2,5)*WI)/(F(3,5)*c)
        transient+=2*f*r(sig*F(7,9))*r(Dtest)*r(F(47,1700)*WI)/(F(3,5)*c)
        return f*mult*pool(rr,dd,root,lower)+(transient if trans else 0)
    alt=signed_price(R,d)
    assert abs(alt-costs[5])<F(1,10**26), (ceil(alt*10**18),ceil(costs[5]*10**18))
    assert ceil(alt*10**18)==ceil(costs[5]*10**18)
    confirmed.append(ceil(costs[5]*10**18))
    if len(confirmed)==1:
        return 0
    assert confirmed==[1144992732,996950186]
    before=signed_price(R,[*d[:-1],d[-1]*F(500,47)])
    assert ceil(10**18*before)-confirmed[-1]==2024157
    # d[0] is through 2^20. d[12] is the band ending at sqrt(2^52).
    e=13
    low=signed_price(R[:e]+[F(0)],d[:e])
    low_lb=signed_price(R[:e]+[F(0)],d[:e],lower=True)
    high=signed_price(R[e:],d[e:])
    assert ceil(signed_price(R[e:],d[e:],False)*10**18)==425645688
    fixed=sum(costs)-costs[5]
    target=1068922941
    budget=(target-10**18*fixed).__floor__()
    assert budget==550708623
    assert ceil(low*10**18)==623404533
    assert ceil(low_lb*10**18)==623404533
    assert ceil(high*10**18)==425645689
    assert ceil((fixed+low)*10**18)==1141618850
    assert budget-ceil(high*10**18)==125062934
    rows.append(("tight terminal saving",ceil(10**18*before)-confirmed[-1]))
    rows.append(("signed budget, first block, latter block, first block target",
                 budget,ceil(low*10**18),ceil(high*10**18),budget-ceil(high*10**18)))
    rows.append(("tight minimum using the low-block relaxation alone",
                 ceil((fixed+low)*10**18)))
    return 0


def ceil(f):
    return -(-f.numerator//f.denominator)


src=SRC.read_text().split("\nfor L, Z, i, j, B, safe, tight, ea, ep in cases:",1)[0]
key="    return a, b\n"
inject="""    a = edit(a, "    P = [F()]", "    capture(R,d)\\n    P = [F()]")
    a = edit(a, "    payment = up(", "    payment = invoice(root,c,WI,Dtest,f,costs)+up(")
"""
assert src.count(key)==1
src=src.replace(key,inject+key)
key="'ns.update(smooth=smooth,prefix=prefix)'"
assert src.count(key)==1
src=src.replace(key,"'ns.update(smooth=smooth,prefix=prefix,capture=capture,invoice=invoice)'")
key='env.update(kernels=kernels,smooth=smooth,prefix=prefix)'
assert src.count(key)==1
src=src.replace(key,'env.update(kernels=kernels,smooth=smooth,prefix=prefix,capture=capture,invoice=invoice)')
key='kernels=kernels, smooth=smooth, prefix=prefix)'
assert src.count(key)==1
src=src.replace(key,'kernels=kernels, smooth=smooth, prefix=prefix,capture=capture,invoice=invoice)')
sys.argv=[str(SRC),str(ROOT/"sources"/"updates")]
exec(compile(src+"\nwindow(2048, 2**59, 27554, 15092, 2620000000, 1663207049, 1515164503)\n",
             str(SRC),"exec"),
     {"__name__":"audit","capture":capture,"invoice":invoice})
assert len(snapshot)==len(confirmed)==2

for row in rows:
    print(*row)
