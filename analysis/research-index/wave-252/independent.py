from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO

s = 75
Z = 21 * 2**69
C0 = F(693147, 10**6) * 2**s
lo, hi = 50, 51
# Bound log 2 and log(21/16) using the convergent atanh expansion.
def logs(x):
    u = (x-1)/(x+1)
    v = 2*sum(u**(2*j+1)/(2*j+1) for j in range(20))
    return v, v+2*u**41/(41*(1-u*u))
a,b = logs(F(2))
c,d = logs(F(21,16))
assert F(693147,10**6) < a < b < F(693148,10**6)
assert lo < 73*a+c < 73*b+d < hi
assert C0 >= 2*Z and F(104,69)*Z+230 < F(3,5)*2**s
assert max(2*2**20+4*2**68-2**74,
           2**20+4*2**68-F(2**75,3),3*2**20+8*2**68-2**75) < -224

upper_tail = F(12,isqrt(isqrt(Z**3)))+F(168,isqrt(isqrt(isqrt(Z**7))))
upper_tail += (6019+10*hi+F(37,lo))/Z
tail = F(101,100)*(24*upper_tail+F(3936,25*Z))*F(2500,24649)
bridge = (20000*(1+F(25,18)*s)+512)/C0
head_hist = F(891,500)*(hi+F(1,2*lo))
phi = F(50,9)/C0*(F(3,2)*(head_hist-lo)+F(8,5))
phi += (F(325,108)*Z+F(775,72)*head_hist)/C0**2
base, sep, eps0 = (F(n,10**24) for n in
                  (271772074279126736580,759407019371064967,291803558458345998))
A = 1/(1-eps0)
alpha, beta = A-1, (base-sep)*A
cstar, w, k0 = F(111,20), F(17,100), F(8,225)
assert cstar*cstar >= F(301,500)*hi
t = k0*w/cstar
delta = F(15,2)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
test = cstar*cstar/(k0*k0*A**3)*(alpha*F(7,20)+beta*F(31,100))+delta/t**2
grid = 2**300
rad = phi*test
mixed = 2*F(isqrt(rad.numerator*grid*grid//rad.denominator)+1,grid)
eps, factor = F(1,2**220), 1+F(1,10**18)
R = tail+bridge+phi
pay = delta+factor*(R/t**2+mixed+4*eps/t**2+6*eps/t)
budget = F(224202369437801-224201585006408-2,10**18)
need = (pay-budget)*t**2/factor
assert F(1181012151,10**18) < pay < F(1181012152,10**18)
assert F(4703,10**19) < need < F(4704,10**19)
assert F(525,1000) < need/R < F(527,1000)
print("s=75: payment ceiling 1181012152 ticks, available 784431391 ticks")
print("s=75: strict sufficient uniform refund 4704/10^19; no lower-bound proof")

with redirect_stdout(StringIO()):
    data = run_path(str(Path(__file__).resolve().parent/'sources/2141/verify.py'))
D,R2,q,b,K = (data[k] for k in ("D","R2","q","b","K"))
# Use the continued-fraction complete quotient as a symbolic pair,
# deriving floors by integer square comparisons instead of the published recurrence.
a,den = 0,1
num0,num1,den0,den1 = 0,1,1,0
rows = []
for _ in range(5):
    c = (a+isqrt(D))//den
    assert c*den-a < 0 or (c*den-a)**2 < D
    assert ((c+1)*den-a)**2 > D and (c+1)*den-a > 0
    P,Q = c*num1+num0,c*den1+den0
    rows.append((Q,abs(P*P-D*Q*Q)))
    num0,num1,den0,den1 = num1,P,den1,Q
    a = c*den-a
    den,rem = divmod(D-a*a,den)
    assert not rem
assert [Q for Q,val in rows if val <= R2] == [q]
assert rows[-1][0] == data["Qstar"]
# The numerator gap for fractions strictly above b/q, including Q<=q.
assert b*b > q*q*K and F(2*b,q*q) > R2
print("literal C: fifth continued-fraction residual exceeds R2; Qstar included")
print("literal C: upper comparison 2*b/q^2 > R2")

from math import gcd
def norm(z):
    return z[0]**2+z[1]**2
def times(x,y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def divround(x,y):
    a,b = times(x,(y[0],-y[1]))
    m = norm(y)
    return ((2*a+m)//(2*m),(2*b+m)//(2*m))
def gauss_gcd(x,y):
    while norm(y):
        a,b = times(y,divround(x,y))
        x,y = y,(x[0]-a,x[1]-b)
    return x
for a,b,U,V,W in [(2,2,1,-2,-2),(2,3,3,-1,-5),(3,5,8,-1,-21)]:
    L = a*a+b*b
    n0 = 5
    r0 = L-n0
    assert L*U*U+r0*V*V == n0*W*W
    z = F(U-W,r0)
    S = F(L*U-n0*W,r0)
    x,y = (a*S+b*V)/L,(b*S-a*V)/L
    assert (x,y,z) == (1,2,1)
    k = (U*U+V*V)//n0
    assert gcd(U,V,W) == 1
    g = gauss_gcd((k,0),(U,V))
    quotient = divround((U,V),g)
    assert norm(g) == k and times(g,quotient) == (U,V) and norm(quotient) == n0
n,r = data['n'],data['r']
assert n%3 == 1 and data['C']%3 == 2 and r%9 == 3
assert n%49 == 0 and n%343 and r%7 == 3 and pow(r,3,7) == 6
assert 4*(n-isqrt(n)**2)>r*r
assert (data['A0']-1)**2 < data['A0']**2-3**113
assert (6*3**157+1).bit_length() == 252
print("literal C: primitive Gaussian decoding k=1,2,13; correct bridge k=1 veto at 7")
print("literal C: 252-bit sector floor; raw-r donor C and n have opposite 3-adic tests")
