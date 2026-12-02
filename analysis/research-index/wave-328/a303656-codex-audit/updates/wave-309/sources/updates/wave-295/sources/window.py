import contextlib
import io
import json
import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import isqrt

wave, posterior = (Path(p).resolve() for p in sys.argv[1:3])

def read(path,digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw.decode()

def edit(text,old,new):
    assert text.count(old)==1, old
    return text.replace(old,new,1)

src = read(wave,
    "751e4d6d3ce15c50ea6130bd817b0d1d2fd694ec388924d9ae9c3031b541eb22")
src = src.split("    for bh, expected in ",1)[0]
src = edit(src,"    for p,j in ((5,27),(17,15)):", """    for p in (5,17):
        j = 1
        while p**j <= Z:
            j += 1""")
src = edit(src,"    ns, nt =", """    a=edit(a,
        "return min(Dtest,F(31,100)*F(217,100)*(cs/k0)**2",
        "return min(Dtest,(cs/k0)**2*cap(x),F(31,100)*F(217,100)*(cs/k0)**2")
    b=edit(b,"return min(Dtest,z/sqrtq",
        "return min(Dtest,(cs/Q(8,225))**2*cap(x),z/sqrtq")
    a=edit(a,"512*C/(c*c*t*t)","7*C/(c*c*t*t)")
    b=edit(b,"512*C/(c*c*t*t)","7*C/(c*c*t*t)")
    ns, nt =""") + "    return ns, nt\n"
env = {"__file__":str(wave), "__name__":"hybrid", "edit":edit}
exec(compile(src,str(wave),"exec"),env)
ns,nt = env["gates"]()

data = json.loads(read(posterior,
    "17f42ebd535032243eadb2cb4e751f7b1312fae34f94d9911b84d2247015317a"))
assert data["cap_denominator"]==10**24
assert data["lambda_factor"]=="lambda^-2 excluded"

# Uniform coefficient-7 diagonal check at c >= 2^55.
assert F(20,9*2**55)*(55*F(7,10)+2)**2<F(1,10**12)
assert (1+F(1,10**12))*(32+F(240,2**55))*F(50,27)/F(157,50)**2<7

Y=35801
ps=[p for p in range(7,Y+1,4) if all(p%z for z in range(2,isqrt(p)+1))]
assert len(ps)==1913
U0=F(1)
for p in ps: U0*=F(p,p-1)
assert F(2484485958,10**9)<U0<F(2484485959,10**9)
U0=F(2484485959,10**9)
L2=sum(F(1,j*2**j) for j in range(1,121))

for col,expected in (
    ("caps_safe_K42_lt_2_over_3",(1178254234,755475800,976697880)),
    ("caps_finite_K42_lt_277_over_1000",(1075643706,684974481,874087352)),
):
    table = {int(j):F(v,10**24) for j,v in data[col].items()}
    assert set(table)==set(range(20,51))
    assert all(table[j]>=table[j+1] for j in range(20,50))

    A={j:table[j]*min(F(1),ns["root"](U0**2/(F(3,5)*j*L2))) for j in table}
    def cap(x):
        j=x.bit_length()-1
        g=F(877845847 if j<24 else 803457356,10**9)
        return g*A[j]+(1-g)*A[50]

    ns["cap"]=nt["cap"]=cap
    cases = ((62,2**60,32768,17947,1458936283),
             (63,18*2**57,35000,1000,915887981),
             (62,2**60,32768,17947,0))
    for (s,Z,j3,j5,B),paid in zip(cases,expected):
        c = F(99,100)*F(693147,10**6)*2**s
        a,b = F(91,100)*c,F(621,1000)*c
        assert c>=2**55 and a>b
        assert ns["ln"](3)[1]*(a+4)+ns["ln"](4)[1]<c
        assert ns["ln"](5)[1]*(b+4)+ns["ln"](4)[1]<c
        for p in (5,17):
            e=0
            while p**(e+1)<=Z:
                e+=1
            assert (p-1)*p**e>max(j3**2,j5**2)

        ns["TEST_BH"]=F(B,10**24)
        with contextlib.redirect_stdout(io.StringIO()) as log:
            x=ns["gate"](s,Z,j3,j5)
        with contextlib.redirect_stdout(io.StringIO()):
            y=nt["run"](s,Z,j3**2,j5**2,BH=F(B,10**24),
                        assert_default=False)
        assert x==y["payment"]==paid
        assert str(y["ticks"]) in log.getvalue()
        assert y["cap"]==224201585006408+paid+2
        print(col,s,B,x,y["ticks"],y["cap"])

