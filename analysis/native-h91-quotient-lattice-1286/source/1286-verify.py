from math import gcd
from runpy import run_path

v = run_path("verify_nine.py")
R,M,power = v["R"],v["M"],v["power"]

def Zmod(m,q):
    y,w = power(m,q)
    return 2*y*w%q

def C(Z):
    return 100*Z**4+36*Z*Z+5

def norm(a,b):                  # N(a+b*omega)
    return a*a+a*b+3*b*b

assert Zmod(R,16)%4==0 and power(M,4)==(1,0)
assert power(R,11)==power(M,11)==(1,0)
assert power(4*M,25)==(1,0)
Z = Zmod(R,125)
assert (Z,C(Z)%125)==(33,59)
assert C(Zmod(R,121))%121==5
assert norm(-2,1)==5
u = Z*Z
assert gcd(3+2*u,1+6*u)==1
assert norm(-2-4*u,1+6*u)==C(Z)

p = 4259
z = Zmod(R,p*p)
assert (2*(500*z**4+180*z*z)+73)%(p*p)==p*4017
print(Z,C(Z)%125,C(Zmod(R,121))%121,norm(-2,1))
