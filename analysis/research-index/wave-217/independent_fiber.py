"""Exhaust sufficient residue classes and evaluate the two literal controls."""
from math import isqrt
from pathlib import Path

ns={}
for l in Path("sources/1943/h91_crossphase.py").read_text().splitlines():
    if l.startswith(("E = ","S = ")):
        name,val=l.split(" = ")
        ns[name]=int(val)
E,S=(ns[n] for n in "ES")
def pell_mod(n,p):
    x,y=1,0
    for digit in bin(n)[2:]:
        x,y=(x*x+250*y*y)%p,2*x*y%p
        if digit=="1":
            x,y=(x*39480499+250*y*2496966)%p,(x*2496966+y*39480499)%p
    return x,y
assert E>0 and S>0 and pell_mod(E,10)[1]==8 and pell_mod(S,10)==(1,0)

counts={}
for k in range(1600):
    if k%25 not in (3,22): continue
    c=(k*k-9)//5
    assert c%5==0
    for z in range(8,160,10):
        rad=4*k*k*z*z+5-c*c
        assert rad%5==4
        if k%2: assert rad%8==5
        elif k%4==0: assert rad%16==12
        else: assert rad%32==4 and c%32==31
        counts[k%4]=counts.get(k%4,0)+1
assert set(counts.values())=={512}
print("exhaustive local residue classes",sorted(counts.items()))

for k in range(22,1001):
    if k%25 not in (3,22) or k%4!=2: continue
    assert k**5<400*2496966**2
for j in range(30):
    k=78+300*j
    assert k%25==3 and k%4==2 and k%3==0
    assert {x*x%3 for x in range(3)}=={0,1} and 11%3==2

m=(95**2-5)//4
allowed=[d for d in range(1,isqrt(m)+1)
         if m%d==0 and (d+m//d)%44==0]
assert not allowed
k,z,y=542,60,27902
c=(k*k-9)//5
assert c%5==1 and y*y==(2*k*z)**2+5-c*c
e,f=k*z-y//2,k*z+y//2
assert e*f==(c*c-5)//4 and e+f==2*k*z and (25*e*e-11)%k==0
assert (10*z*z-c)**2+y*y==100*z**4+36*z*z+5
print("factor controls",22,m,allowed,542,z,e,f)
