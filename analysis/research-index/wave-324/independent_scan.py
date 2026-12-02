"""Segmented sieve and independent order stream into the exact degree ledger."""
from pathlib import Path

path=Path(__file__).resolve().parent/"sources/wave-313/sources/2471/low_degree.py"
raw=path.read_text()
preamble=r'''
from array import array
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, factorial
from struct import pack

B,Y,J,V=2**27,35801,180,10**30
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
ledger=ledger.replace("((2048,) if cutoff==2**26 else (2048,1850,1750,1700))",
                       "((F(1,1048576),) if cutoff==2**26 else (F(1,524288),))")
ledger=ledger.replace("(2**28,1700):(159062551,102533793)}",
    "(2**28,1700):(159062551,102533793),"
    "(2**26,F(1,1048576)):(56100970643092,36166707939866),"
    "(2**27,F(1,524288)):(40030362336800,25806107023654)}")
assert ledger.count("F(1,1048576)")==2 and ledger.count("F(1,524288)")==2
ledger=ledger.replace("assert count==7313707","assert count==3800016")
old="""for p in range(7,B+1,4):
    if p==2**26+3:
        report(2**26,count)
    if not prime[p//2]:
        continue"""
new="""checked=False
for p in segmented():
    if not checked and p>2**26:
        report(2**26,count)
        print("independent 2^26 prefix SHA-256",digest.hexdigest(),flush=True)
        checked=True"""
assert ledger.count(old)==1
ledger=ledger.replace(old,new)
info=r'''
assert scanned[0]>Y and scanned[1]<B
print("independent order stream",count,*scanned,digest.hexdigest(),flush=True)
'''
exec(compile(preamble+ledger+info,str(path),"exec"),{"__name__":"audit"})
