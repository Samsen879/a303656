from ast import parse,literal_eval,Name,NodeTransformer,Constant,Call
from itertools import combinations,product
from math import gcd,isqrt,prod
from pathlib import Path

B=114399845016951322909879911366867541743002035181
small=(37,41,67362697)
bases=small+(B,)
factors=(3,1627)+bases
Q=25000
u=Q*3**269
v,rem=divmod(8*5**140-4*5**70-1,3)
assert not rem
c,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not rem and c.bit_length()==832
n=Q*Q*49*39929*c
r=u*u+v*v-n
assert r==prod(factors) and r.bit_length()==206 and gcd(c,r)==gcd(n,r)==1
assert n%128==64 and n%49==0 and (n//49)%7==2 and r%16==1 and r%7==3
assert all(p%4==1 for p in bases)

class Decode(NodeTransformer):
    def visit_Name(self,x):
        return Constant(B) if x.id=='P' else x
    def visit_Call(self,x):
        assert isinstance(x.func,Name) and x.func.id=='int' and len(x.args)==1
        return Constant(int(literal_eval(x.args[0])))
here=Path(__file__).resolve().parent
def data(pr,name):
    module=parse((here/f'sources/{pr}/verify.py').read_text())
    x,=[stmt.value for stmt in module.body if hasattr(stmt,'targets') and
        any(isinstance(t,Name) and t.id==name for t in stmt.targets)]
    return literal_eval(Decode().visit(x))

# Check signs and shifts against actual assigned blocks in every orientation,
# rather than assuming all assignments use the canonical factor split.
for bb in combinations(bases,3):
    p,q,s=bb
    exponents=(3,5,2)
    for orientations in product((1,-1),repeat=3):
        A=prod(t**(j+1) for t,j,e in zip(bb,exponents,orientations) if e==1)
        B0=prod(t**(j+1) for t,j,e in zip(bb,exponents,orientations) if e==-1)
        m=112
        t=q*s*pow(p,-1,m)*A*pow(B0,-1,m)%m
        a,b,c0=(e*(j+1)+f for e,j,f in zip(orientations,exponents,(-1,1,1)))
        assert t==pow(p,a,m)*pow(q,b,m)*pow(s,c0,m)%m
        assert (t*B0**2-A*B0*(q*s)*pow(p,-1,m))%m==0

def allocations(bb,half):
    others=[p for p in factors if p not in bb]
    prod0=prod(others)
    out=[prod(f) for j in range(4) for f in combinations(others,j)]
    return sorted(bb[0]*d for d in out if not half or d<prod0//d)

def orbit_mod(base,m,M):
    out=[1]
    x=base%m
    while x!=1:
        out.append(x)
        x=x*base%m
    assert len(out)<=M and M%len(out)==0
    return out* (M//len(out))

def cover(bb,stages,half):
    p,q,s=bb
    ds=allocations(bb,half)
    assert len(ds)==(4 if half else 8)
    seed={}
    pp,qq,ss=[orbit_mod(g,112,12) for g in (p,pow(q,-1,112),pow(s,-1,112))]
    for d in ds:
        e=r//d
        seed[d]=[]
        for a,b,c0 in product(range(12),repeat=3):
            t=pp[a]*qq[b]*ss[c0]%112
            if t%8==1 and pow(t%7,3,7)==6 and (d*t-e)%112==0:
                seed[d].append((a,b,c0))
        assert len(seed[d])==72
    old=12
    for M,mods,expected in stages:
        R=M//old
        assert R>=1 and M==R*old
        raw=[]
        for m in mods:
            assert gcd(p*q*s,m)==1 and all(pow(z,M,m)==1 for z in bb)
            pp,qq,ss=[orbit_mod(g,m,M) for g in (p,pow(q,-1,m),pow(s,-1,m))]
            raw.append((m,pp,qq,ss,set(4*x*x%m for x in range(m))))
        # Independent first-axis lifting. The pinned verifier masks the
        # third coordinate. Here b and c are enumerated and a is masked.
        for d in ds:
            e=r//d
            tables=[]
            for m,pp,qq,ss,squares in raw:
                good=[]
                dm,em,nm=d%m,e%m,4*n%m
                for t in range(m):
                    good.append((nm*t-(dm*t-em)**2)%m in squares)
                mask=[sum(1<<i for i in range(R) if good[t*pp[i*old]%m])
                      for t in range(m)]
                tables.append((m,pp,qq,ss,mask))
            tables.sort(key=lambda z:sum(m.bit_count() for m in z[-1])/z[0])
            out=[]
            for a,b,c0 in seed[d]:
                Bsteps=range(b,M,old);Csteps=range(c0,M,old)
                for j in Bsteps:
                    for k in Csteps:
                        mask=(1<<R)-1
                        for m,pp,qq,ss,passer in tables:
                            mask &= passer[pp[a]*qq[j]*ss[k]%m]
                            if not mask:
                                break
                        while mask:
                            i=mask&-mask
                            out.append((a+(i.bit_length()-1)*old,j,k))
                            mask-=i
            seed[d]=out
        assert sum(map(len,seed.values()))==expected,(bb,M)
        old=M
    assert not any(seed.values())
    return old

assert cover(small,data(2161,'stages'),False)==151200
periods,pool=data(2162,'periods'),data(2162,'pool')
for bb,counts,final in data(2162,'cases'):
    used=set()
    stages=[]
    for M,count in zip(periods,counts):
        mods=[m for m in pool if m not in used and all(pow(p,M,m)==1 for p in bb)]
        used.update(mods)
        stages.append((M,mods,count))
    assert cover(bb,stages+[(120960,final,0)],True)==120960
print('First-axis lift replay reproduces every count for all four triple supports')

M=120960
def maximal(period):
    b0,b1,b2,b3=bases
    g=gcd(b0**period-1,b1**period-1)
    for p in (b2,b3):
        g=gcd(g,pow(p,period,g)-1)
    return g
G,H=maximal(M),maximal(2*M)
extra=(257,769,23041,26881,241921)
assert H==2*G*prod(extra)
assert G%512==0 and G%1024!=0 and gcd(G,prod(extra))==1
for m in extra:
    assert all(m%k for k in range(2,isqrt(m)+1))
    assert {pow(p,M,m) for p in bases} <= {1,m-1}
    assert m-1 in {pow(p,M,m) for p in bases}
assert {pow(p,M,1024) for p in bases}<={1,513}
def ratio(a,m):
    return prod(pow(p,e,m) for p,e in zip(bases,(a[0],-a[1],-a[2],-a[3])))%m
def form(d,t,m):
    return (4*n*t-(d*t-r//d)**2)%m
for d,a,v,m,expected in data(2168,'rows'):
    t=ratio(a,G)
    assert (d*t-r//d)%112==0 and t%8==1 and pow(t%7,3,7)==6
    assert form(d,t,G)==4*v*v%G
    for z in range(1,1024,2):
        assert form(d,z,1024)==form(d,513*z,1024)
    vals={form(d,ratio(tuple(a[i]+M*j for i,j in enumerate(bits)),m),m)
          for bits in product((0,1),repeat=4)}
    assert vals==set(expected) and not vals&{4*y*y%m for y in range(m)}
print('Direct four-base gcd certifies both witnesses and all sixteen rejected lifts for each')
