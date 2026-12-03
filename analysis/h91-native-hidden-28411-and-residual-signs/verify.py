from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from runpy import run_path
import sys
path=Path(sys.argv[1])
paths=['h91_two_subfield_norm_check.py','h91_first_joint_odd_veto.py']
dig=['c8201886569b43c580512ca8d0118070c8be972b404c25832afed71368e9e953','d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c']
for n,h in zip(paths,dig):
    assert sha256((path/n).read_bytes()).hexdigest()==h
new,old=[run_path(str(path/n)) for n in paths]
old['frozen_controls']()
E,S,pell,W=(old[k] for k in ['E','S','pell','W'])
Q,T0,STEP=(new[k] for k in ['Q','T0','STEP'])
def f(u,m):
    z=pell(E+S*(T0+STEP*u),m)[1]
    return W(z)*pow(Q,-1,m)%m
p=28411
u,v=1075,2113970042289547
assert S>0 and STEP>0 and E+S*T0>0
assert p==4*7103-1 and p%4==3 and gcd(p,Q)==1
assert all(p%i for i in range(2,isqrt(p)+1))
assert all(pow(factor,(p-1)//2,p)==p-1 for factor in (10,11))
assert 261**2-110*19**2==p
assert f(u,p*p)==p*15040
assert v-u==7103*2699*5399*20424
assert f(v,p**3)==p*p*11295
assert pell(S*STEP,40)==(1,0)
assert f(u,40)==f(v,40)==1
assert f(u,5399**2)==f(v,5399**2)==4415948
R=pow(p,-1,40)
assert R==11 and R%4==3 and R%8 in (3,5) and R%5 in (1,4)
print("PASS: actual locked depth 1 vs 2, shared read 4415948, residual 11 mod 40.")
