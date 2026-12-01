"""Independent exact certificate for two new all-even-index exclusions.

Python standard library only. The accompanying proof uses these identities
and the true denominator18 to exclude every positive even original Pell
index; finite samples here are controls, not substitutes for that proof.
"""
from fractions import Fraction as F
from math import isqrt

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

# Sparse ring Z[T,Y]/(Y²-250T²-1), using (T exponent,Y exponent) keys.
def add(*polys):
    out={}
    for p in polys:
        for k,v in p.items(): out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}

def scale(p,c): return {k:v*c for k,v in p.items() if v*c}

def mul(p,q):
    out={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():
            terms={(i+k,j+l):a*b} if j+l<2 else {(i+k,0):a*b,(i+k+2,0):250*a*b}
            out=add(out,terms)
    return out

def val(p,Y,T): return sum(v*T**i*Y**j for (i,j),v in p.items())

def pell(n,mod=None):
    X,Z=1,0
    for _ in range(n):
        X,Z=39480499*X+624241500*Z,2496966*X+39480499*Z
        if mod: X,Z=X%mod,Z%mod
    return X,Z

C={(4,0):200000,(2,0):800,(0,0):36}
data=[
 (1,{(2,0):5500,(1,1):200,(0,0):12},
  {(3,0):180000,(2,1):36000,(1,0):77245,(0,1):6475},
  {(2,0):16234125875,(1,1):980882750,(0,0):41277625},10000,10000,32000000000),
 (11,{(2,0):60500,(1,1):2200,(0,0):162},
  {(3,0):1980000,(2,1):396000,(1,0):849095,(0,1):71345},
  {(2,0):1954659240875,(1,1):118334677550,(0,0):4976417425},110000,120000,4*10**12)
]
for L,P,Q,D,lead,gap,cap in data:
    rad=add(scale(mul(P,P),11),scale(mul(C,P),L),{(0,0):-16*L*L})
    assert add(mul(Q,Q),scale(rad,-324))==D
    assert sum(v*(16 if j else 1) for (i,j),v in D.items())<cap
    assert cap<324*lead*gap and 2496966>18*gap
    for m in (1,2,6):
        Y,T=pell(m); X,Z=pell(2*m)
        assert X==1+500*T*T and Z==2*Y*T and 15*T<Y<16*T
        qnum=val(Q,Y,T); f=val(rad,Y,T)
        assert (qnum-1)**2<324*f<qnum*qnum and isqrt(f)**2!=f
assert E%12==S%12==0 and pell(12,11)==(1,0)
assert 39480499%10==9 and 250%10==0   # X_even=1 modulo10

# Both independent specialization obstructions, without floating point.
X,Z=F(1001,999),F(4,999)
assert X*X-250*Z*Z==1
W=lambda z:100*z**4+36*z*z+5
w=W(Z)
assert w.numerator%121==33 and w.denominator%11==5
unit=100*(w.numerator//11)*pow(w.denominator,-1,11)%11
assert unit==5 and pow(-unit%11,5,11)==10
w2=W(2*X*Z)
assert w2.numerator%(179**2)==24*179 and w2.denominator%179==156
assert pow(11,89,179)==178
assert 4*10**229<E<10**230 and S>0
assert 39480499+15*2496966>2**26
print('PASS two formal residual identities, both true denominators, actual n=2,4,12 controls')
print('PASS all-frozen parity/residue gates and independent 11/179-adic obstructions')
print('No tenth frozen norm witness is asserted.')
