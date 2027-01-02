"""Here: python3 -I -B -S code/spike.py"""
from fractions import Fraction as F
from math import isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rational_fee import kappa,shape
from rays import invI,price
from needle import read,series
from moments import logbounds
E=5*3**20
d=F('0.0478')
I=F(16,9);K=F(4,3)
B=F('.0698')*shape(3)*shape(5)*shape(7)*F(35,16)
assert B==F(175896,486875)<F('.362')
assert B/(7*E)==F(2792,943126752909375)
assert price(E)==F(11*3**20,8) and K==kappa(7) and I==1/invI(E)
for u,v in ((478,336296),(471,331371)):
    w=F(v,10**12)-B/(7*E)
    assert K*price(E)*(I*w)**2>F(u,10000)**2
    assert K*price(E)*(I*(w-F(1,10**12)))**2<=F(u,10000)**2
z=K*I*I*F(3,70)
assert z==F(512,2835)
assert z*F('.11248')**2>d*d
assert z*(1-B/1000)**2>F('.424')**2
assert K*I/7==F(64,189)
assert 2*K*I<5 and 10*K*I<24
for a in range(2,30):
    for b in range(2,23):
        r=3**a*5**b
        assert K*price(r)*I*I==7*r*z
V=10**18
assert logbounds(V)[1]<42 and V>4*10**6*42
# D>exp(V/(10^4 L)), so sqrt(D)>exp(V/(20000 L))>(V/(20000 L))^4/24.
assert V**3>240000*(20000*42)**4
assert F(48,105)*10000/3000>1+F(1,1000)
print('B',B,'z',z,'native necessary constants, formal separation PASS')
rows=read('code/receipts/needle_0_96_20.csv')
one=sum(F(1,r[0]) for p,r in rows.items() if p<=2**38)
assert one==F(1,244074908071//2)
from needle import gamma16
n=sum(F(gamma16(r[0],r[2],r[3]),16*r[0]) for p,r in rows.items() if p>2**38)
g=F(21,8)*2**19*series(2,3)
print('up/unit 1e-24, rational after prefix',ceil(n*10**24),'all D',ceil((g+n)*10**24))
assert g+n<F('3.60659e-11')
