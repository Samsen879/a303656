"""Independently generate small matching models and verify entire source hulls."""
from json import loads
from math import gcd
from pathlib import Path

root=Path(__file__).resolve().parent
S=sorted({3**c+5**d for c in range(3) for d in range(3)})
D=[s//2-1 for s in S]
R={ (i*i+j*j)%16 for i in range(16) for j in range(16) }
assert S==[2,4,6,8,10,14,26,28,34]
assert len({n for n in range(36) if n%4==1 and n%9 not in (3,6)})==7
assert [sum(s%4==r for s in S) for r in (0,2)]==[3,6]

def triple_one_phase(phase):
    # Ordinary augmenting paths, not the supplied fixed matching bitmasks.
    rows=[r for r in range(17) if (r+phase)%16 in R]
    partner={}
    def add(k,seen):
        r=rows[k//3]
        for d in D:
            v=r+d
            if v in seen: continue
            seen.add(v)
            if v not in partner or add(partner[v],seen):
                partner[v]=k
                return True
        return False
    for k in range(3*len(rows)):
        assert add(k,set()),(phase,k)
    assert len(partner)==len(set(partner.values()))==3*len(rows)
    assert all(v-rows[k//3] in D for v,k in partner.items())
    return len(rows)

assert sum(triple_one_phase(phase) for phase in range(16))==153
print("PASS all 16 normalized even phases have triple matchings")

def reconstruct(d):
    x,H,b=d['x'],d['H'],d['base']
    hull=list(range(x+1-max(S),x+H-min(S)+1))
    offsets=[r[0] for r in d['sources']]
    assert all(type(n) is int for n in (x,H,b,*offsets))
    assert hull==[b+j for j in offsets]
    B=set()
    for j,u,v in d['sources']:
        n=b+j
        assert n>0 and type(u) is int and type(v) is int and v>=0
        if u>=0:
            assert n==u*u+v*v
            B.add(n)
        else:
            u=-u
            assert v>0 and u%4==3 and n==u*v and gcd(u,v)==1
    I=set(range(x+1,x+H+1))
    J=set(range(x+1-min(S),x+H-max(S)+1))
    # Rebuild by visiting every target and each actual allowed shift.
    U={y for y in I if any(y-s in B for s in S)}
    A=J&B
    assert {(y+s) for y in A for s in S}<=U
    return x,H,len(A),len(U),len(B),len(hull)

got=[reconstruct(d) for d in loads((root/'actual_source_rows.json').read_text())]
assert got==[(6151989838943952001,67,11,32,12,99),
             (728124478262287756417,73,13,35,16,105)],got
print("PASS specified windows, inner sources, actual targets, all sources, source hull:",got)

x,H,*_=got[-1]
data=loads((root/'full_box_positive_control.json').read_text())
assert [r[0] for r in data]==list(range(x+1,x+H+1))
for n,a,b,c,d in data:
    assert min(a,b,c,d)>=0 and n==a*a+b*b+3**c+5**d
print("PASS all 73 integers in the stronger window have a full-box representation")
