from fractions import Fraction as F
from math import gcd
X,t,s,p,d=1728000,19808,32,21433,7
h=(t-s)//4
A0,A1=F(X-s,4),F(2*X-s,4)
def unit(x): return x%1
def fold(x): return min(unit(x),1-unit(x))
save={}
for q,a,k0,ends,points in (
 (13,2,87761,(F(708901,1950403),F(276901,1950403)),()),
 (17,5,36853,(F(194509,2550527),F(2313036,2550527)),(36853,)),
):
    assert gcd(p,d*q)==1 and h%q
    k=(h*pow(q,-1,p))%p
    k+=p*((a-k)*pow(p,-1,d)%d)
    assert k==k0
    for A,w in zip((A0,A1),ends):
        exact=unit((k-A/q)/(d*p))
        assert exact==w
        approx=-F(h*pow(p,-1,q),d*q)+(h-A)/(p*d*q)
        assert (d*(exact-approx)).denominator==1
    assert tuple(x for x in range(k,1+int(A1/q),d*p) if x>A0/q)==points
    save[q]=ends
for i,A in enumerate((A0,A1)):
    assert fold(save[13][i]-save[17][i])>=fold((A-h)*4/p)/(d*13*17)
assert s+4*17*36853==2506036
print("Exact native endpoint phases, separation and two actual counts")
