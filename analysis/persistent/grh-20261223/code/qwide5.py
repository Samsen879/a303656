"""Here after qbench and qmask (DISJOINT §8.8): python3 -I -B -S code/qwide5.py | cmp - code/receipts/qwide5.txt"""
from pathlib import Path
from math import isqrt,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac
from qmask import pilot
from qgrant import read
s='4_16_299983_300001.txt'
u=4<<30;v=16<<30
primes=fk.primes_upto(max(300001,isqrt(2*v+1)))
top=[q for q in primes if 299983<=q<300001]
assert top==[299983,299993]
assert len(primes)==25997 and sum(200001<=q<300001 for q in primes)==8013
assert 2048*300001<2**32 and 300001*2**36<2**55
lines=(Path('.work')/('qbench_'+s)).read_text().splitlines()
data=[tuple(map(int,r.split()))for r in lines[:-2]]
assert len(set(data))==len(data)
actual=set(data)
small=allq=0
for q in top:
    l=u//q+1;r=(v-1)//q+1
    good=bytearray(b'\1')*(r-l)
    # Sieve p directly by its least possible divisor, independent of the factor recursion.
    for t in primes:
        if t in (2,q):continue
        a=(-pow(2*q,-1,t)-l)%t
        if a<len(good):good[a::t]=bytes(1+(len(good)-1-a)//t)
    for y in range(l|1,r,2):
        if not good[y-l] or max(fac(y))>q:continue
        p=2*q*y+1
        m=(p-1)//2
        h,g=fk.periods(p)
        d=lcm(h,g)
        if d*d<=p:small+=1;continue
        if d%q==0:
            actual.remove((p,q,m//d,d));allq+=1
assert not actual
print('top',*top,'checked',allq,'small D',small)
print('wide rows',len(read(Path('.work/qgrant_4_16_299857_300001.txt'))))
pilot(s)
