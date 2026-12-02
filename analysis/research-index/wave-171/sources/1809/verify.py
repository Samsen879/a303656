from fractions import Fraction as F
from math import gcd, isqrt, prod
from hashlib import sha256
from itertools import product, combinations
from collections import Counter

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def pm(a,b,m):
    x,y=a
    z,w=b
    return (x*z+250*y*w)%m,(x*w+y*z)%m

def power(b,n,m):
    a=(1,0)
    while n:
        if n&1:
            a=pm(a,b,m)
        b=pm(b,b,m)
        n//=2
    return a

def pell(n,m):
    return power(BASE,n,m)

def primes(n):
    f=bytearray(b"\1")*(n+1)
    f[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

ps=primes(504821)

def pf(n):
    for p in ps:
        if p*p>n:
            break
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n

def leg(x,p):
    r=pow(x%p,(p-1)//2,p)
    return -1 if r==p-1 else r

def order(b,p):
    n=p-leg(10,p)
    assert power(b,n,p)==(1,0)
    for f in pf(n):
        while n%f==0 and power(b,n//f,p)==(1,0):
            n//=f
    return n

def sqrtmod(a,p):
    a%=p
    if not a:
        return 0
    if leg(a,p)!=1:
        return None
    s,t=0,p-1
    while t%2==0:
        s+=1
        t//=2
    z=2
    while leg(z,p)!=-1:
        z+=1
    c,x,b=pow(z,t,p),pow(a,(t+1)//2,p),pow(a,t,p)
    while b!=1:
        i,u=0,b
        while u!=1:
            i+=1
            u=u*u%p
        g=pow(c,1<<(s-i-1),p)
        x=x*g%p
        c=g*g%p
        b=b*c%p
        s=i
    return x

def table(p):
    step=pell(2*S,p)
    n=order(step,p)
    k=min(n,isqrt(n)+1)
    baby={}
    x=(1,0)
    for i in range(k):
        baby[x]=i
        x=pm(x,step,p)
    gi=power((step[0],-step[1]),k,p)
    a,b=pell(2*E,p)
    root=sqrtmod(-11,p)
    out=set()
    for tau in (-178+40*root,-178-40*root):
        u=tau*pow(2,-1,p)%p
        v=sqrtmod((u*u-1)*pow(250,-1,p),p)
        if v is None:
            continue
        for y in (v,-v):
            x=pm((a,-b),(u,y),p)
            for j in range((n+k-1)//k):
                if x in baby:
                    t=(j*k+baby[x])%n
                    assert pm((a,b),power(step,t,p),p)==(u,y%p)
                    out.add(t)
                    break
                x=pm(x,gi,p)
    return n,tuple(sorted(out))

d=gcd(E,S)
Js=sorted(2**a*3**b*prod(p**v for p,v in zip((7,11,19,23,31),bb))
          for a in range(7) for b in range(3)
          for bb in product((0,1),repeat=5))
assert len(Js)==672 and Js[-1]==d==600836544
idx={j:i for i,j in enumerate(Js)}
tree=[]
for j in Js[1:]:
    p=next(p for p in (2,3,7,11,19,23,31) if j%p==0)
    tree.append((idx[j//p],p))

def Zrow(j):
    den=1
    for p in (2,5):
        m=p
        while pell(j,m)[1]==0:
            den*=p
            m*=p
    z,rem=divmod(pell(j,5*den)[1],den)
    assert not rem and z
    return den,int(leg(z,5)==-1)

def bits(seq):
    return sum(b<<i for i,b in enumerate(seq))

def bit(x):
    return x.bit_count()%2

def reduce(v,w,bas):
    while v and v.bit_length() in bas:
        a,b=bas[v.bit_length()]
        v^=a
        w^=b
    return v,w

assert pell(E,5)[1]==3 and pell(S,5)==(1,0)
source_rows=[Zrow(j) for j in Js]
rhs=bits(s for _,s in source_rows)
bas,ker,qs,ts={},[],[],[]
for p in ps:
    if p==5 or p%4!=1 or leg(-11,p)!=1:
        continue
    n,A=table(p)
    if not A:
        continue
    if p==504821:
        assert (len(qs),len(bas))==(676,671) and reduce(rhs,0,bas)[0]
    vals=[BASE]
    for i,k in tree:
        vals.append(power(vals[i],k,p))
    signs=[leg(z*pow(den,-1,p),p)
           for (_,z),(den,_) in zip(vals,source_rows)]
    assert all(signs)
    v,w=reduce(bits(int(s==-1) for s in signs),1<<len(qs),bas)
    qs.append(p)
    ts.append((n,A))
    if v:
        bas[v.bit_length()]=(v,w)
    else:
        ker.append(w)
assert (len(qs),len(bas),len(ker),qs[-1])==(677,672,5,504821)
r,sol=reduce(rhs,0,bas)
assert not r
assert sha256(','.join(map(str,qs)).encode()).hexdigest()==(
    '21f5f8f06a822dca04e9c16207f2883549b52697854791eb6f0843938739ab86')
forms=[(bits((k>>i)&1 for k in ker),(sol>>i)&1)
       for i in range(len(qs))]

# This truth table is only for the exhaustive minimum/uniqueness audit.
rows=[bits(bit(a&x)^b for x in range(32)) for a,b in forms]
edges=[]
ng=0
for i,(n,A) in enumerate(ts):
    for j,(m,B) in enumerate(ts[:i]):
        g=gcd(n,m)
        if g>1 and {x%g for x in A}.isdisjoint(y%g for y in B):
            ng+=1
            v=rows[i]&rows[j]
            if v:
                edges.append((v,qs[j],qs[i]))
patterns={v for v,_,_ in edges}
assert (ng,len(edges),len(patterns))==(63,62,54)
assert Counter(v.bit_count() for v in patterns)=={8:52,16:2}
print('edges',ng,len(edges),len(patterns))

full=(1<<32)-1
assert not any(a[0]|b[0]|c[0]==full for a,b,c in combinations(edges,3))
covers=[]
for a,b,c,d in combinations(edges,4):
    if a[0]|b[0]|c[0]|d[0]==full:
        covers.append((a,b,c,d))

chart=[(69697,139397),(375533,386237),(158129,395321),(283501,485021)]
assert len(covers)==1 and [e[1:] for e in covers[0]]==chart
assert len({p for e in chart for p in e})==8
print('minimum',4,len(covers),8)
for v,p,q in covers[0]:
    n,A=ts[qs.index(p)]
    m,B=ts[qs.index(q)]
    for prime,period,residues in ((p,n,A),(q,m,B)):
        for t in residues:
            assert W(pell(E+S*t,prime)[1])%prime==0
    g=gcd(n,m)
    print(p,q,g,sorted({a%g for a in A}),sorted({b%g for b in B}),
          v.bit_count())

def affine_add(B,f,v):
    a,b=f
    a,b=reduce(a,v^b,B)
    if not a:
        return None if b else B
    return B | {a.bit_length():(a,b)}

def point(B):
    x=0
    for i,(a,b) in sorted(B.items()):
        x|=(b^bit(a&x))<<(i-1)
    return x

def address_sat(ids,data):
    if not ids:
        return True
    i,*rest=ids
    n,A=data[i]
    for a in A:
        sub=[]
        for j in rest:
            m,C=data[j]
            g=gcd(n,m)
            D=tuple(b for b in C if (a-b)%g==0)
            if not D:
                break
            sub.append((m,D))
        else:
            if address_sat(tuple(range(len(sub))),tuple(sub)):
                return True
    return False

def joint(forms,data,edges=()):
    counts=[0,0]

    def go(B):
        counts[0]+=1
        p=point(B)
        on=tuple(i for i,(a,b) in enumerate(forms) if bit(a&p)^b)
        selected=set(on)
        core=next((list(e) for e in edges if selected.issuperset(e)),None)
        if core is None:
            counts[1]+=1
            if address_sat(on,data):
                return p
            core=list(on)
            for i in on:
                test=[j for j in core if j!=i]
                if not address_sat(test,data):
                    core=test
        for i in core:
            left=affine_add(B,forms[i],0)
            if left is not None:
                w=go(left)
                if w is not None:
                    return w
            B=affine_add(B,forms[i],1)
            if B is None:
                break
        return None

    return go({}),counts

ii=tuple(sorted({qs.index(p) for e in chart for p in e}))
remap={j:i for i,j in enumerate(ii)}
result=joint([forms[i] for i in ii],[ts[i] for i in ii],
             [tuple(remap[qs.index(p)] for p in e) for e in chart])
assert result==(None,[4,0])
print('branch',result)
D=((6,(0,1)),(15,(0,1)),(10,(5,6)))
assert all(address_sat(e,D) for e in combinations(range(3),2))
assert joint([(0,1)]*3,D)==(None,[1,1])
assert joint([(0,1)]*2+[(1,1)],D)==(1,[2,2])
print('triple control passed')

negative=[
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991)]
for c,d,p,r,n in negative:
    assert p in ps and p%4==3 and (E//2-r)%n==0 and (S//2)%n==0
    assert pell(n,p*p)==(1,0)
    a,b=pell(r,p*p)
    v=(c*target(2*a*b)+d)%(p*p)
    assert v%p==0 and v

small=(3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p)==pell(S//2,p*p)==(1,0)
negset={(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
negset|={(2,d) for d in range(-31,90,4)}

def val(d,p):
    k=0
    while d%p==0:
        d//=p
        k+=1
    return k

for c,d in negset-{(c,d) for c,d,*_ in negative}:
    k=val(d,2)
    assert (d//2**k%4==3 and k+2<=6) or any(
        val(d,p)%2 and val(d,p)<4 for p in small)
assert len(negset)==47 and E%4==S%4==0
assert BASE[0]%25==24 and BASE[1]%2==0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2==4259*4017

# After substituting w,y below, a common denominator is h**8
# and each norm identity has numerator degree at most 16.
for i in range(17):
    h=1-250*i*i
    w,y=F(2*i,h),F(1+250*i*i,h)
    z=2*y*w
    u=-60*w*w+(9+16*y)/25
    v=80*w*w+(-12+12*y)/25
    c,d=200*w*w+2,-100*w*w+3
    points={
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),
        18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),
        29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(a*a+b*b==target(z)+j for j,(a,b) in points.items())
print('9/47/e73 replayed')
