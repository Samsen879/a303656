from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path
from sys import argv

fixture = Path(argv[1])
assert sha256(fixture.read_bytes()).hexdigest() == 'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'
s = run_path(str(fixture))
s['frozen_controls']()
E,S,pell,W,prime,join = (s[k] for k in ('E','S','pell','W','prime','join'))
A = E+S*64631324164245514393583497656027420890866667
B = S*280022543739129545452861894442299335787885807
Q = 1621*(10079*1439*90227)**2


def V(u,m):
    return W(pell(A+B*u,m)[1])*pow(Q,-1,m)%m


for p,e,unit in ((10079,2,6247),(1439,2,1006),(90227,2,79139),(1621,1,1224)):
    m = p**(e+1)
    assert pell(B,m)==(1,0) and W(pell(A,m)[1])%m==p**e*unit
assert pell(B,440)==(1,0) and V(0,440)==361
assert pell(A,25)[1]==8 and pell(B,25)==(1,0) and V(0,5)==1

p,q,h,d = 28411,7103,5399,2699
assert all(map(prime,(p,q,h,d))) and gcd(p*h,Q)==1
for r,chi in ((p,-1),(h,1)):
    assert pow(10,(r-1)//2,r)==chi%r
    assert pow(11,(r-1)//2,r)==r-1
assert pow(-1,(h-1)//2,h)==pow(-10,(h-1)//2,h)==h-1
assert (13926**2+10)%p==0 and 10*14805**2%p==11

u,period = join((1075,q*p),(562,d*h))
assert (u,period)==(1347535903811918,2940658189946033)
M = p*q*d
assert pell(B*M,p*p)==(1,0) and pell(B*M,h*h)==(1,28247568)
assert V(u,h*h)==h*2848
slope = (V(u+M,h*h)-V(u,h*h))//h%h
assert slope==3996
j = -2848*pow(slope,-1,h)%h
w = u+j*M
assert (j,w)==(383,1556143439790679)
assert V(u,p*p)==V(w,p*p)==p*15040
assert V(u,440)==V(w,440)==361
assert V(w,h**3)==h*h*3895
assert (3063**2-11)%h==3895 and 2*3063%h!=0
print('matched frozen residues; at 5399: odd veto versus actual local norm; hidden veto retained')
