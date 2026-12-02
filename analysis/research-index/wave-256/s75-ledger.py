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

