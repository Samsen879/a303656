from math import gcd, isqrt
import warnings
from sympy import symbols, factor_list
T=symbols("T")
A=3**540-3**113+7986363
T0=5**5
D=441*39929
G=T**27-T**20+A
def F(t): return t**54-t**40+A
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    def degrees(p):
        return sorted((g.as_poly(T).degree(),e) for g,e in factor_list(G, modulus=p)[1])
    assert degrees(2)==[(8,1),(19,1)] and degrees(5)==[(10,1),(17,1)]
assert A%9==6 and A>1 and F(T0)%D==0
s=101871
R=F(T0+s)*F(T0-s)
q=isqrt(R)
assert R.bit_length()==1797 and q*q<R<(q+1)**2
assert gcd(F(T0)//D,3*7*11)==1
assert (1+2)**2==9 and isqrt(6)**2!=6
assert -2*3**2==-18
from sympy import expand
assert expand((T*T-1+6*T)**2+(T*T-1-6*T)**2-2*(1+T*T)**2-(8*T)**2)==0
print("degree 27; 101871 resultant strictly between squares; exact controls pass")
