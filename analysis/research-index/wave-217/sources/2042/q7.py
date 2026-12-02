from pathlib import Path
from itertools import product
import re,sys

_q7_args=sys.argv
sys.argv=["joint.py","1181"]
exec(re.split(r'^if (?:mode|MODE)\s*==\s*"controls":',
              Path("joint.py").read_text(),maxsplit=1,flags=re.M)[0])
sys.argv=_q7_args

new=(16417,40801,149873,205633,651169,1155169,1326817,2084833)
orders=(8208,816,5168,816,2736,432,2448,8208)
for p,m in zip(new,orders):
    assert all(p%i for i in range(2,isqrt(p)+1))
    assert val(S,p)==1 and pow(3,69768,p)==p-1
    assert next(i for i in divisors(139536) if pow(3,i,p)==1)==m

fresh=refine([q for q,e in right[0]]+list(new))
assert len(fresh)==29 and prod(q**val(S,q) for q in fresh)==S//C
K0=K//gcd(K,P0*P1)
for a in seed_a[4:]:
    z=a//gcd(a,G)
    assert z//gcd(z,P0*P1)==K0
cuts=[K0*j for j in (1,P0,P1,P0*P1)]

dold=seed(right,34308075221)
assert val(dold,3)==20534 and dold%40801==0
assert (S//dold)%6529==0
dstar=dold//3**20534//40801*6529*3**20535
assert S%dstar==0 and dstar<=S//dstar
oldblock=next(q for q,e in right[0] if q%40801==0)
assert oldblock>40801 and dstar%40801 and dstar%(oldblock//40801)==0

def verify(d,b,l,r):
    a=cuts[b]*product_at(half[0],l)*product_at(half[1],r)
    s,ar=divmod(A,a)
    t,dr=divmod(S,d)
    assert ar==dr==0 and (s-a)%2==(t-d)%2==0
    x,y=(s-a)//2,(t-d)//2
    U=B+2*(x*x+y*y)
    assert 2*U==a*a+s*s+d*d+t*t and (U%64,U%3)==(27,2)
    if not B<U<=V:
        return None
    assert sum(c*c for c in twice_mul(x,y,x+a,y+d))==U*U-B*B
    assert sum(c*c for c in twice_mul(x+a,y,x,y+d))==U*U-C*C
    pp=tuple(p for j,p in enumerate(F,1) if row(U,j,p))
    bb=tuple(p for p in I if any((U*U-pow(3,e,p))%p==0 for e in E))
    return U,a,s,pp,bb

if sys.argv[1]=="controls":
    goal=(73,1181,29,53,P1)
    for b,l,r,tag,h,ff,bb in (
        (0,4946561,2897952,465571739,13016,goal,()),
        (0,9493441,15839996,455738715,13589,goal,(7,23)),
        (2,13772341,1767442,3693759963,13218,(73,1181,53,P1),()),
    ):
        U,a,s,pp,bad=verify(dstar,b,l,r)
        assert (U%2**32,pp,bad)==(tag,ff,bb)
        assert 10000*(25+U*U)//(25+B*B)==h
        if tag==3693759963:
            assert U%29==1 and (U*U-pow(3,E[5],29**2))%(29**2)==0
        if tag==465571739:
            assert all(z not in (a,s) for z in seed_a[4:])
            assert tuple(U%(p*p) for p in goal)==(
                4235,1216431,726,425,7743673573383)
        print(tag,pp,bad)
    raise SystemExit

def rootcount(T,p):
    total=0
    for sig in (-1,1):
        c=(2*sig-T)%p
        if A%p:
            ww=[(c+z)*pow(2,-1,p)%p for z in roots(c*c-4*A*A,p)]
            total+=sum(bool(w) and bool(roots(w,p)) for w in ww)
        else:
            assert A%(p*p)
            total+=bool(c) and bool(roots(c,p))
    return total

lo,hi=window(S,A)
blo,bhi=logs(lo)[0],logs(hi)[1]
ds=(rows[0][3],rows[1][3],dold,seed(right,30801878797))
rank={}
for fi,d in enumerate(ds):
    z=d//3**val(d,3)
    t=(S//C)//z
    outs=[1]+[q for q in fresh if z%q==0]
    ins=[1]+[q for q in fresh if t%q==0]
    vl,vh=logs(z)
    for i,j in product(outs,ins):
        if i not in new and j not in new:
            continue
        il,ih=logs(i)
        jl,jh=logs(j)
        l,h=vl-ih+jl,vh-il+jh
        for k0 in range(max(1,ceil(blo-h,Q)),min(N-1,(bhi-l)//Q)+1):
            d2=z//i*j*3**k0
            if not lo<=d2<=hi:
                continue
            t2,rem=divmod(S,d2)
            assert not rem
            d2=min(d2,t2)
            if d2 in rank:
                continue
            T=d2*d2+(S//d2)**2
            al,ah=window(A,T//2)
            rc=tuple(rootcount(T%p,p) for p in (29,53,73,1181,P1))
            if not all(rc):
                continue
            score=(logs(ah)[1]-logs(al)[0])*prod(rc)
            rank[d2]=(score,fi,fresh.index(i)+1 if i!=1 else 0,
                               fresh.index(j)+1 if j!=1 else 0,k0,rc)
ordered=sorted(rank,key=lambda d:(rank[d],d),reverse=True)
assert len(ordered)==37 and ordered[0]==dstar
assert rank[dstar]==(15388416,2,8,6,20535,(4,4,2,4,2))

b,anchor=map(int,sys.argv[1:])
k=cuts[b]
j,rem=divmod(A,k*G)
assert not rem and val(k,2)==1 and k%3
M=32*P1*anchor
query=[]
shelves=ordered[:8]
for i,d in enumerate(shelves):
    T=d*d+(S//d)**2
    lo,hi=window(A,T//2)
    ll,hh=logs(ceil(lo,k))[0],logs(hi//k)[1]
    keys,m=[w for w in range(32) if (k*k*w+64+T)%128==54],32
    for p in (P1,anchor):
        rr=project(k*k%p,pow(A//k,2,p),T%p,p)
        keys,m=crt(keys,m,rr,p)
    assert keys and m==M
    query.extend(f"{w} {i} {ll} {hh}" for w in keys)

lines=[f"{M} {len(query)}",*query]
for side in half:
    lines.append(str(len(side)))
    for q,e in reversed(side):
        lo,hi=logs(q)
        lines.append(f"{e} {pow(q,2,M)} {pow(q,-2,M)} {lo} {hi}")
cp=run(["./batch"],input="\n".join(lines)+"\n",capture_output=True,
       text=True,check=True)

M0=prod(F)
pw={(q,h):pow(q,2*h,M0) for q,e in active for h in range(e+1)}
T0=[(d*d+(S//d)**2)%M0 for d in shelves]
count,hist=Counter(),Counter()
for line in cp.stdout.splitlines():
    i,l,r=map(int,line.split())
    a2,s2=pow(k,2,M0),pow(j,2,M0)
    for side,num in zip(half,(l,r)):
        for q,e in side:
            num,h=divmod(num,e+1)
            a2=a2*pw[q,h]%M0
            s2=s2*pw[q,e-h]%M0
        assert num==0
    u=(a2+s2+T0[i])*pow(2,-1,M0)%M0
    assert u%P1 in (1,P1-1) and u%anchor in (1,anchor-1)
    size=sum(u%p in (1,p-1) for p in F)
    hist[size]+=1
    if size<5:
        continue
    out=verify(shelves[i],b,l,r)
    if out is None:
        continue
    U,a,s,pp,bad=out
    if len(pp)>=5 and {anchor,P1}<=set(pp):
        count["five physical"]+=1
        if not bad:
            count["five accepted"]+=1
            if len(pp)>=6:
                count["six accepted"]+=1
    print(i,b,l,r,U%2**32,pp,bad)
print("base histogram",dict(sorted(hist.items())),dict(count))
