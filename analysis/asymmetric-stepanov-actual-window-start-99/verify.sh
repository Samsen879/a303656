python3 -I -B - <<'PY'
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

assert F(141,100)*(1+F(141,200)) < F(999999,10**6)*F(9989,10**4)*F(24199,10**4)
assert (F(999,1000)+F(242,100)+F(1,10**8))/F(1409999,10**6) < F(243,100)
assert F(16,9)*F(243,100)**3 < (F(51,10)-F(1,10**6))**2
a=F(7,20)*F(11,10)**2+F(1,2)*F(10,11)**2+F(51,50)
assert a**7*F(51,10)**4 < F(19,4)**7
assert F(190,11)**3 < F(17,2)**4
pref=F(1000001,1000000)
assert pref*F(133,12)*F(17,2)*(F(9,10)+F(16,5*64)) < 90
e=F(22,5)*pref/64
def eup(t):
    return 1+t+t*t/(2*(1-t/3))
assert eup(2*e)<F(23,20) and F(9,5)*eup(e)<F(193,100)
for s in (99,100):
    x=2**s
    assert F(51,10)**4*(F(11,190)*x)**7 > (F(11,10)*10**12)**14

def root(n,k):
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while hi-lo>1:
        m=(lo+hi)//2
        if m**k<=n:
            lo=m
        else:
            hi=m
    return lo

p=Path("finite_threshold/verify_finite_final.py")
raw=p.read_bytes()
assert sha256(raw).hexdigest()== \
    "c3fd9f880083f54fc98097d17c1f76e7d767ce57b421bf73fe61f9351f7cbc20"
src=raw.decode()
for old,new in [
    ("z=21*2**(s-6)","z=2**(s-4)"),
    ("logz=F(69,100)*(s-2)","logz=F(69,100)*(s-4)"),
    ("z>=3**99","z>=2**90 and logz>=64"),
    ("B=(F(227,200)+F(547,100)/logz)/r",
     "W=root(z**4,5); B=F(909,10*root(x**3,4))+F(5,W)+F(5,4*z)"),
    ("B+=F(427,1000)/(z*logz)+F(5*3**40,4*z)","assert W>=isqrt(z)"),
    ("F(104,69)*z","F(104,69)*(z+W)+F(55,138)*x"),
    ("Csp*Csp>=F(51,50)*L","Csp*Csp>=F(51,50)*F(23,20)*L"),
    ("S=F(15,8)*L","S=F(193,100)*F(25,36)*(s-4)"),
    ("Phi=9*S/C","Phi=S*(F(25,3)/C+F(1475,216)/C**2)"),
    ("139*(1+","20000*(1+"),
    ("A=COEF[scope]*Csp","A=F(0)"),
    ("0<t<F(48,10**9)","0<t and F(225,8)*t*Csp<=lam*beta"),
]:
    assert src.count(old)==1
    src=src.replace(old,new)

beta=F(271772074279126736580-759407019371064967,
       10**24-291803558458345998)
g={"__name__":"gate_only","root":root,"beta":beta,"lam":F(23,4)}
exec(compile(src,str(p),"exec"),g)
original=g["BASE"]
target=224202369437801
for s,head,paid,cap in [
    (99,224201493278458,837571817,224202330850277),
    (100,original[0],536912073,224202363996148),
]:
    g["BASE"]=(head,*original[1:])
    loss=g["gate"](s,F(75,2**24),F(123,10),0,F(target-head-2,10**18))
    assert g["ceil18"](loss)==paid and head+paid+2==cap<target
PY
