from itertools import combinations,product
from math import gcd,isqrt,prod

b=25000
C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832
n=b*b*49*39929*C
r,rem=divmod(b*b*(3**113-7986363)+8*5**70+1,9)
P=114399845016951322909879911366867541743002035181
Q=67362697
factors=(3,37,41,1627,Q,P)
assert rem==0 and r==prod(factors) and gcd(n,r)==gcd(C,r)==1
assert n%128==64 and n%49==0 and (n//49)%7==2
assert r%16==1 and r%7==3
def oriented(p,q):
    rem=[t for t in factors if t not in (p,q)]
    return [p*prod(v) for j in range(5) for v in combinations(rem,j)]
def seeds(p,q):
    assert pow(p,12,112)==pow(q,12,112)==1
    return [(d,a,b) for d in oriented(p,q)
            for a,b in product(range(12),repeat=2)
            if (x:=pow(p,a,112))*(y:=pow(q,b,112))%8==1
            and pow(x*y%7,3,7)==6 and (d*x-(r//d)*y)%112==0]
def tables(p,q,M,mods):
    result=[]
    for m in mods:
        assert pow(p,M,m)==pow(q,M,m)==1
        squares=frozenset(4*v*v%m for v in range(m))
        result.append((m,[pow(p,i,m) for i in range(M)],
                         [pow(q,i,m) for i in range(M)],squares,4*n%m))
    return sorted(result,key=lambda t:len(t[3])/t[0])
def extend(p,q,rows,S,T,mods):
    assert T%S==0
    ds={}
    for m,u,v,sq,nn in tables(p,q,T,mods):
        for d,_,_ in rows:
            ds.setdefault(d,[] if d not in ds else ds[d])
        for d in ds:
            ds[d].append((m,u,v,sq,nn,d%m,(r//d)%m))
    def accepts(a,b,conditions):
        for m,u,v,sq,nn,dm,em in conditions:
            x,y=u[a],v[b]
            if (nn*x*y-(dm*x-em*y)**2)%m not in sq:
                return False
        return True
    return [(d,i,j) for d,a,b in rows for i in range(a,T,S)
            for j in range(b,T,S) if accepts(i,j,ds[d])]

p,q=41,Q
rows=seeds(p,q)
assert len(rows)==192 and len({d for d,_,_ in rows})==8
for S,T,mods,count in (
    (12,2520,(9,25,49,11,13,31,19,29,37,43,61,71,73,127,181,211,281,421,631,2521),76),
    (2520,5040,(17,113,241,1009),6),
    (5040,15120,(109,),0),
):
    rows=extend(p,q,rows,S,T,mods)
    assert len(rows)==count
print('Earlier 41/67362697 proof recovers 76, 6, 0')

mesh=bytearray(b'\x01')*3001
mesh[0:2]=b'\x00\x00'
for p in range(2,isqrt(3000)+1):
    if mesh[p]:
        mesh[p*p::p]=bytes((3000-p*p)//p+1)
pool=[]
for p in range(2,3001):
    if mesh[p]:
        t=p
        while t<=3000:
            pool.append(t)
            t*=p
routes=(
    (37,41,(120,360,2520,7560),(624,330,16,0),()),
    (37,Q,(120,360),(24,0),()),
    (37,P,(120,360,2520,5040),(612,888,20,0),()),
    (41,P,(120,360,2520,5040),(544,256,2,0),()),
    (Q,P,(120,),(0,),()),
    (41,Q,(120,360,2520),(688,64,0),()),
    (37,P,(120,360,2520,7560),(612,888,20,2),(15121,)),
    (41,P,(120,360,2520,7560),(544,256,2,0),()),
)
for p,q,stages,counts,extra in routes:
    rows=seeds(p,q)
    assert len(rows)==(192 if (p,q)==(41,Q) else 96)
    M,remaining=12,set(pool)
    for T,count in zip(stages,counts):
        mods=[m for m in remaining if pow(p,T,m)==pow(q,T,m)==1]
        remaining.difference_update(mods)
        rows=extend(p,q,rows,M,T,mods)
        assert len(rows)==count
        M=T
    assert not extend(p,q,rows,M,M,extra)
assert all(7560%p==0 for p in (120,360,2520,7560))

p,q,d,T,a,b=37,41,2492419789,5040,4796,2387
assert (d,a%12,b%12) in seeds(p,q)
G=gcd(p**T-1,q**T-1)
assert G==1133297802769575799594508314805942729104635848370261460800
v=438333408131360475578840071258765470863069075319865438912
x,y=p**a,q**b
assert (4*n*x*y-(d*x-r//d*y)**2-4*v*v)%G==0
print('Six supports close with common period 7560; exact maximal 5040 control survives')
