"""Two directed Wave 284 arithmetic paths on frozen s=66 inputs."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F

HERE=Path(__file__).resolve().parent
Z=37*2**59
BASE=224201585006408
EXPECTED=685620850
CAP=224202270627260

def load(name,digest):
    raw=(HERE/"sources"/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw.decode()

original=load("root_s66_window_replay.py",
              "f9b484cc86007f5f7274e666ea140799613d942a228035e0e8a9a06805234533")
src=original.split("assert gate(66",1)[0]
assert src.count("    payment =")==1
head="""    j=1
    while 5**j<=Z:
        j+=1
    assert j==28 and 4*5**27>H3
    b5=F(5,4*Z)
    BH5=b5*b5*F(15,37)*(F(297,250)*ln(1/b5)[1]+F(86,125))
    EH5=F(50,9)*Gs/Z*(1/c+(j*j+F(j,2)+F(3,8))/c**2)
    RH5=26*(1+2*u)/(Z*c)
    costs[1]=f*V*(F(119,135)*high+F(16,135)*((root(BH5)+root(EH5))**2+RH5))
    assert 2**(s-13)>4*60004+400
"""
signed="""    zero=2*f*root(Dtest)*root(WI)/(15*F(3,5)*c)
    assert zero*TICKS<1
    costs[5]=(F(43,50)+root(F(6))/30)*costs[5]+zero
"""
for delta,v in (("",755123149),
                (head+"""    costs[5]=((13+root(F(27,10)))/15*costs[5]
                    +2*f*root(F(6))/15*root(Dtest)*root(F(2,5)*WI)/(F(3,5)*c))
""",695459221),(head+signed,EXPECTED)):
    ns={}
    exec(src.replace("    payment =",delta+"    payment ="),ns)
    assert ns["gate"](66,Z,59000,1000)==v
assert BASE+EXPECTED+2==CAP
assert 695459221-EXPECTED==9838371
assert 755123149-EXPECTED==69502299

pava=load("independent_s66_gate.py",
          "6c57305fe707e543cea1889a93330dbd6b223502f02667ed2fb213239bfa81a7")
assert pava.count("    ticks=")==1
impl=pava.replace("    ticks=", """    j=0
    while 5**j<=Z:
        j+=1
    t5=Q(5,4*Z)
    eventual5=Q(15,37)*t5*t5*(Q(297,250)*logq(1/t5)[1]+Q(86,125))
    smooth5=Q(50,9)*G*(c+j*j+Q(j,2)+Q(3,8))/(Z*c*c)
    rough5=26*(1+2*uc)/(Z*c)
    payment5=(sqrtq(eventual5)+sqrtq(smooth5))**2+rough5
    ledger[1]=f*V*(high-Q(16,135)*(high-payment5))
    zero=Q(2,9)*f*sqrtq(test*WI)/c
    assert zero*TICKS<1
    ledger[5]=ledger[5]*(Q(43,50)+sqrtq(Q(1,150)))+zero
    ticks=""")
ns={}
exec(impl.split("if __name__",1)[0],ns)
r=ns["run"](assert_default=False)
assert (r["payment"],r["cap"])==(EXPECTED,CAP)
assert r["ticks"]==[3690276,393385300,1,12919120,7573752,268052403,1]
assert load("root_s66_window_replay.py",
            "f9b484cc86007f5f7274e666ea140799613d942a228035e0e8a9a06805234533")==original
print("both outward paths passed; original input bytes unchanged")

