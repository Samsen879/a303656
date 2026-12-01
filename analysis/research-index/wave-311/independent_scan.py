"""Segmented sieve and independent order stream into the exact degree ledger."""
from pathlib import Path

path=Path(__file__).resolve().parent/"sources/2464/low_degree.py"
raw=path.read_text()
preamble=r'''
from array import array
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, factorial
from struct import pack

B,Y,J,V=2**26,35801,180,10**30
small=bytearray(b"\1")*(isqrt(B)+1)
small[:2]=b"\0\0"
for p in range(2,isqrt(len(small)-1)+1):
    if small[p]:
        small[p*p::p]=bytes((len(small)-1-p*p)//p+1)
seeds=[p for p in range(3,len(small),2) if small[p]]
least=array("H",[0])*(B//4)
for p in reversed(seeds):
    start=p*p//2
    if start<len(least):
        least[start::p]=array("H",[p])*((len(least)-1-start)//p+1)
digest=sha256()
scanned=[]

def segmented():
    for j0 in range(0,B//4,2**19):
        size=min(2**19,B//4-j0)
        first=4*j0+3
        flags=bytearray(b"\1")*size
        for p in seeds:
            multiple=max(p*p,((first+p-1)//p)*p)
            multiple+=((3-multiple)*pow(p,-1,4)%4)*p
            offset=(multiple-first)//4
            if offset<size:
                assert offset>=0
                flags[offset::p]=bytes((size-1-offset)//p+1)
        for j,ok in enumerate(flags):
            if ok and first+4*j>=7:
                yield first+4*j

def orders(p):
    order=(p-1)//2
    n=order
    ds=[]
    while n>1:
        q=least[n//2] or n
        ds.append(q)
        n//=q
        while n%q==0:
            n//=q
    b=pow(5,18,p)
    u=v=order
    for q in reversed(ds):
        while u%q==0 and pow(9,u//q,p)==1:
            u//=q
        while v%q==0 and pow(b,v//q,p)==1:
            v//=q
    assert pow(9,u,p)==pow(b,v,p)==1
    digest.update(pack(">III",p,u,v))
    if not scanned:
        scanned.append(p)
    scanned[1:]=[p]
    return u,v
'''
ledger=raw[raw.index("def up(n,d):"):]
old="for p in range(7,B+1,4):\n    if not prime[p//2]:\n        continue"
assert ledger.count(old)==1
ledger=ledger.replace(old,"for p in segmented():")
info=r'''
tickvec=[2*f*10**18*rt(mark*F(u,V)*v) for u,v in zip(test,D)]
degree=[ceil(x) for x in tickvec[:4]]+[ceil(sum(tickvec[4:]))]
assert all(i<=j for i,j in zip(degree,[725528,44226059,22962095,4148869,238169])),degree
print("independent scan count",count,"first and last",*scanned,
      "order-stream SHA-256",digest.hexdigest())
print("degree payment ceilings",degree)
assert ceil(sum(tickvec))==72300716
'''
exec(compile(preamble+ledger+info,str(path),"exec"),{"__name__":"audit"})
