from hashlib import sha256
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
import sys
p=Path(sys.argv[1])
assert sha256(p.read_bytes()).hexdigest()=='ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd'
v=run_path(str(p)); R,M,pell=(v[k] for k in ('R','M','powring'))
assert 2*R>10**116
h,r=17,5**5*37**2
assert 2*h*r*r==622280019531250
for q,w,z in [(3,1,1),(7,4,2),(11,1,1),(19,4,2),(23,4,2),(31,9,3),(4259,3982,1310)]:
    Z=pell(2*R,q*q)[1]
    # Either the full orbit phase freezes or the squared Pell coordinate is identically frozen modulo q.
    assert pell(2*M,q)==(1,0) or pell(2*M,q)==(q-1,0)
    x=h*r*r
    assert (11*x*x+(100*Z*Z+18)*x-4)%q==w==z*z%q and w
    if q==4259:
        assert pell(2*M,q*q)==(1,0)
        assert (2*(500*Z**4+180*Z*Z)+73)%(q*q)==q*4017
H,B=10**82,10**46
# ln(10)<7/3, ln(4)<3/2.
u=20*10**41*(1+F(3,2)+82*F(7,3))**2
assert u<8*10**46
assert u+1+82*F(7,3)+B<10**47
assert F(16,10)*10**19*(8*10**46)*10**47*(6+116*F(7,3)) < F(36,100)*10**116
assert 292*H<10**86 and 86*F(7,3)+2*B < 10**116
assert 2*30**6*3**4*2*4**2*3<10**16
print('Uniform Pell-height constants and seven locally passing native gates verified.')
