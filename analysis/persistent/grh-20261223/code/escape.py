"""Here: python3 -I -B -S code/escape.py"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolution import actual
from moments import logbounds
V = 10**18
assert logbounds(V)[1] < 42
T = V//(20000*42)
assert T > 20 and T**3>V and 200*42+2 < V//10
assert F('2.02')*F('.12')+F('.425')+F('.001') == F('.6684')
assert (V+2)**2*10**4 < (1+V//12)**12
# Integer envelopes also check the first several exponents explicitly.
for t in range(21,400):
    for i,k in ((t,t),(2*t,t),(2*t,2*t)):
        m=i+k+1
        b=m.bit_length()-1
        assert comb(m-1,2) >= t*t and 2**b>t
        assert F(1,2**b*(b+1)*(b+2)*comb(m-1,2))+F(1,2*i*(i+1)*k*(k+1))<=F(2,t**3)
e=3**20
mass=F(4,3)*F(25,F(3,4)*(e-e//3))
assert mass==F(200,3*e) and mass<F('.00014')**2
negative=F('.00014')*(F('1.004')*F('.084637858')+F('.007297677'))
assert negative<F('.000013')
co=5*F(4,3)*F(4,3)**2
raw=co*F(48,105)
assert raw==F(1024,189) and raw-negative>F('5.41797')
assert (F('.0296')+F('.000013'))/co<F('.002499')
print('norm^2',mass,'cost',raw,'deduction <',negative,'necessary bound',(F('.0296')+F('.000013'))/co)
actual()
