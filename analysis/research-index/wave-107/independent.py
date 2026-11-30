from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import ceil, floor, gcd, isqrt, lcm, prod
from pathlib import Path
import gzip
import json

B=(7,19,31,11,71)
P5=(43,127,211,631,883)
P6=P5+(271,)
P7=P6+(379,)
phases=list(product(range(2),range(18)))
M=prod(B)
d0=prod(F(p-1,p) for p in B)
rho=F(1095,1575)
cert=Path("inputs/sf35803_extension_certificate.json.gz").read_bytes()
assert sha256(cert).hexdigest()=="3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540"
log=json.loads(gzip.decompress(cert))
assert log["limit"]==35803
moves=list(reversed(log["moves"]))

def factors(n):
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n

@cache
def order(g,p):
    n=p-1
    for q in list(factors(n)):
        while n%q==0 and pow(g,n//q,p)==1:
            n//=q
    assert pow(g,n,p)==1
    return n

def orders(p):
    return order(9,p),order(pow(5,18,p),p)

def f(p,q):
    return 1+F(p-q,p*p*(q-1))

steps=[]
for move in moves:
    ps=sorted(p for p in move["rows"] if p%4==3)
    if "block" not in move:
        steps.extend((p,move["ell"]-i,f(p,move["ell"]-i)) for i,p in enumerate(ps))
    else:
        d=move["certificate"]
        ell=d["ell"]
        assert ps==sorted(d["rows"])
        V=prod(F(p*(p-2),(p-1)**2) for p in ps)*(
            1+(prod(F(p-1,p-2) for p in ps)-1)/ell)-1
        gap=1-F(d["axes_bound"]+d["nonzero_sum"],ell**2)-F(2,ell)
        factor=1+V/gap+F(ell**2,6*d["survivors_lower"])*sum(F(1,p) for p in ps)**3
        steps.append((tuple(ps),None,factor))
z=10**40
for _,_,value in steps:
    z=ceil(z*value)
assert len(steps)==1805 and z==11347356755922202906345218847573656980115
assert F(z,10**40)<F(1134736,10**6)
lead=[p for p,q,_ in steps[:22]]
assert lead==list(B+P5+(34651,23,67,199,331,463,991,2311,271,2971,379,4159))
assert [(p,q) for p,q,_ in steps[18:22]]==[(271,3),(2971,2),(379,3),(4159,2)]
K5=F(1134736,10**6)/prod(factor for _,_,factor in steps[:10])
ref=Path("sources/pr-367/replay.py").read_text()
assert "K=F(15007470831624601,14371504259765625)" in ref and "K5=K/prod(fac)" in ref
assert K5==F(15007470831624601,14371504259765625)/prod(row[2] for row in steps[5:10])
K6=K5/f(271,3)
K7=K6/f(379,3)
assert (f(271,3),f(379,3))==(F(73575,73441),F(143829,143641))

def scope(ps):
    return tuple(lcm(*axes) for axes in zip(*(orders(p) for p in ps)))
assert scope(lead[:10])==(315,35)
assert scope(lead[:18])==(3465,385)
assert scope(lead[:20])==(3465,1155)
assert scope(lead[:22])==(10395,1155)
assert scope(P6)==(315,105) and scope(P7)==(945,105)
assert orders(2971)==(495,165) and orders(379)==(189,7)
assert all(orders(p)[1]%3 for p in lead[:18])
assert all(orders(p)[0]%27 for p in lead[:20])
assert orders(271)[0]==15 and 315%15==0
assert orders(379)[1]==7 and 105%7==0
assert gcd(orders(379)[0],315)==63 and gcd(orders(271)[1],35)==1

def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

# Each cross retains its old fibre injectivity even after both early reveals.
after_x=scope(P7+(34651,))
after_y=scope(P7+tuple(lead[10:18]))
assert (after_x,after_y)==((10395,105),(10395,1155))
assert order(pow(9,945,34651),34651)==11
assert all(order(pow(5,18*105,p),p)==11 for p in lead[11:18])
assert order(pow(5,18*385,271),271)==order(pow(5,18*385,2971),2971)==3
assert 385%orders(379)[1]==0
assert order(pow(9,3465,379),379)==order(pow(9,3465,4159),4159)==3
assert all(3465%orders(p)[0]==0 for p in lead[:20])
assert scope(P7+tuple(lead[10:18])+(2971,4159))==scope(lead)
assert [tag(0,5,u,0,379) for u in (0,315,630)]==[94,41,144]
assert [tag(0,5,0,v,2971) for v in (0,105)]==[155,1015]
assert [tag(0,5,0,v,23) for v in (0,105)]==[21,11]
assert all(len({tag(0,5,0,105*j,p) for j in range(11)})==11
           for p in (23,2971))
print("Paid factor removals, original/reordered fibre layouts and controls pass; 4159 orders",orders(4159),flush=True)

A0=prod(F(p*(p-2),(p-1)**2) for p in P7)
U=prod(F(p,p-1) for p in P7)
phase_caps=[]
for c,d in phases:
    bounds=[]
    energies=[]
    for p in P7:
        a,b=orders(p)
        H=Counter(tag(c,d,u,v,p) for u,v in product(range(a),range(b)))
        # Compute the squared norm via sorted prefix capacity, independent of sequential fill.
        caps=sorted((F(h,a*b)/rho for h in H.values()),reverse=True)
        s=F(0)
        energy=F(0)
        for cap in caps:
            lo,hi=min(1,s),min(1,s+cap)
            energy+=(hi-lo)**2
            s+=cap
        assert s>=1
        bounds.append(min(1,caps[0]))
        energies.append(energy)
    ell=U*(1-sum(bounds))
    assert 0<ell<1
    V=A0-1
    for n in range(1,8):
        for I in combinations(range(7),n):
            V+=A0*min(energies[i] for i in I)/prod(P7[i]-2 for i in I)
    assert V>=0
    phase_caps.append((V*(1-ell)/(ell*(1-ell+V)),(c,d)))
peak,phase=max(phase_caps)
assert phase==(1,0) and ceil(peak*10**12)==926977884
g=F(926977884,10**12)
a1=K7*(1+g)
assert g<f(379,3)-1 and 1<a1<K6<K5
print("All 36 phases and full correlated subset expansion",phase,ceil(peak*10**12),flush=True)

C,D,E=(F(z,10**24) for z in (
   271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-E)
beta=(C-D)/(1-E)
U0=F(7,4)
ticks_scale=10**20

def envelope(m,a):
    upper=m*U0
    lower=m*(U0-1)/(U0*a-1)
    w=(upper-m)/(upper-lower)
    return 1-w*lower/(A*lower+beta)-(1-w)*upper/(A*upper+beta)

def difference(m,s,t,r_bound=None):
    u,v=[(U0-1)/(U0*x-1) for x in (s,t)]
    r=beta/(A*m) if r_bound is None else r_bound
    return beta*(U0-1)*(v-u)/(A*A*m*(r+U0)*(r+u)*(r+v))

ticks=[floor(difference(1/d0,a,a1,beta*d0/(A*rho))*ticks_scale) for a in (K5,K6)]
assert ticks==[43552679229342,7528989729041]
for a,tick in zip((K5,K6),ticks):
    for k in range(1095,1576):
        m=F(k,1575)/d0
        v,w=envelope(m,a),envelope(m,a1)
        assert v-w==difference(m,a,a1)
        assert ceil(v*ticks_scale)-ceil(w*ticks_scale)>=tick
print("Direct envelope equality and exact rounding over all 481 masses",ticks,flush=True)

@cache
def target_rows(c,d,p,length):
    a=[pow(3,c+2*u,p) for u in range(315)]
    b=[pow(5,d+18*v,p) for v in range(length)]
    return [[(x+y)%p for y in b] for x in a]

@cache
def active(seed,c,d):
    regs=[target_rows(c,d,p,5) for p in B]
    residues=[seed%p for p in B]
    return [(u,v) for u,v in product(range(315),range(5))
            if all(reg[u][v]!=v0 for reg,v0 in zip(regs,residues))]

def phase_at(seed,r):
    def eligible(c,d):
        bit=(r-3**c-5**d)%8
        tri=(r-5**d)%27
        return bit in (0,1,2,4,5) and (tri%3!=0 or tri in (9,18))
    return min(((c,d) for c,d in phases if eligible(c,d)),
               key=lambda a:(-len(active(seed,*a)),a))

@cache
def score271(seed,c,d,cut=F(0)):
    points=active(seed,c,d)
    tables=[target_rows(c,d,p,105) for p in P6]
    H=Counter(tuple(table[u][v+5*j] for table in tables)
              for u,v in points for j in range(21))
    n=sum(H.values())
    R=prod(F(p,p-1) for p in P6)
    B0=[]
    for i in range(6):
        h=Counter()
        for r,w in H.items():
            h[r[i]]+=w
        B0.append(max(h.values()))
    ell=R*(1-F(sum(B0),n))
    E2=0
    for r in range(7):
        for I in combinations(range(6),r):
            f0=Counter()
            for row,w in H.items():
                f0[tuple(row[i] for i in I)]+=w
            k=prod(p if j in I else p*(p-2) for j,p in enumerate(P6))
            E2+=k*sum(w*w for w in f0.values())
    V=F(E2,n*n*prod((p-1)**2 for p in P6))-1
    m=F(len(points),1575)/d0
    a=K6*(1+V*(1-ell)/(ell*(1-ell+V))-cut)
    return ceil(envelope(m,K5)*ticks_scale),ceil(envelope(m,a)*ticks_scale)

seeds=(566731091,511407899,657836027)
assert gcd(216,M)==1 and len({a%M for a in seeds})==3
assert phase_at(seeds[0],11)==(0,5) and seeds[0]%216==11
assert score271(seeds[0],0,5,F(5012838197,10**15))==(23272007886958585,23233606479743827)
print("Native signed AP",seeds[0],216*M,23233606479743827,flush=True)

raw=Path("inputs/slice-totals.json").read_bytes()
assert sha256(raw).hexdigest()=="3c2c5010f978435028031d830a1f1a34a7d7812ef95d45864f00291ef6805e95"
old=json.loads(raw)
assert [r["slice"] for r in old]==list(range(216))
r271,R7=[],[]
for r,row in enumerate(old):
    base=int(row["new"])
    deductions=[]
    for a in seeds:
        c,d=phase_at(a,r)
        assert 1095<=len(active(a,c,d))<=1575
        lo,hi=score271(a,c,d)
        deductions.append(max(0,lo-hi))
    reduction=sum(deductions)
    r271.append(base-reduction)
    R7.append(base-M*ticks[0])
    print("SLICE",r,base,reduction,r271[-1],M*ticks[0],R7[-1])
for label,values,expected in (
    ("Paid271",r271,(224883759935741,227576254529890)),
    ("Paid379",R7,(224448233498001,227140728090878))):
    assert [r for r,v in enumerate(values) if v==max(values)]==[35,143]
    out=(ceil(F(sum(values),216*100*M)),ceil(F(max(values),100*M)))
    assert out==expected
    print(label,"independent exact totals",sum(values),max(values),*out)
