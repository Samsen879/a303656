"""Refactor S using a sieve, then verify each undoubled Pell state."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
data=dict(line.split(" = ") for line in Path("sources/1943/h91_crossphase.py").read_text().splitlines()
          if line.startswith(("E = ","S = ")))
E,S=(int(data[n]) for n in "ES")

def power(n,m):
    x,y=1,0
    for b in bin(n)[2:]:
        x,y=(x*x+250*y*y)%m,2*x*y%m
        if b=="1":
            x,y=(x*39480499+250*y*2496966)%m,(x*2496966+y*39480499)%m
    return x,y

def W(z):
    return 100*z**4+36*z*z+5

upper=18000
sieve=bytearray([1])*(upper+1)
for p in range(2,isqrt(upper)+1):
    if sieve[p]:
        sieve[p*p::p]=bytes((upper-p*p)//p+1)
factor=[]
left=S
for p in range(2,upper+1):
    if not sieve[p] or left%p: continue
    e=0
    while left%p==0:
        left//=p
        e+=1
    factor.append((p,e))
assert left==1 and len(factor)==98

packet=[]
for p,e in factor:
    if p%4!=3: continue
    a,b=power(S,p)
    x,y=seed=power(E,p)
    for d in range(1,p+2):
        assert W(y)%p
        x,y=(a*x+250*b*y)%p,(b*x+a*y)%p
        if (x,y)==seed: break
    else: raise AssertionError(p)
    packet.append((p,e,d))
assert (len(packet),sum(d for _,_,d in packet))==(74,75)
assert {3,11,23}<={p for p,_,_ in packet}
assert sha256(repr(packet).encode()).hexdigest()==(
    "add442aedf4515965b5e9592bef5085fd2fbcbfdcfb9139e85065636aefe341d")
print("step factorization and inert period packet",len(factor),len(packet),sum(d for _,_,d in packet))

p,d,r=1439,719,205
x,y=power(S*d,p*p)
assert x%p==1 and y%p==0 and y%(p*p)
z,w=power(E+S*r,p*p)
u=W(w)%(p*p)
s=(400*w**3+72*w)*z*(y//p)%p
digit=(-u//p)*pow(s,-1,p)%p
t=r+d*digit
assert (u//p,s,digit,t)==(276,516,1405,1010400)
assert W(power(E+S*t,p**3)[1])%p**3==757*p*p
print("actual 1439 carry",r,t,1,2)
