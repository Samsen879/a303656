from fractions import Fraction as Fr
from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
L = 1 << 16
E3 = 22610

def divisors(d):
    return sorted({r for s in range(1,isqrt(d)+1) if d%s==0
                   for r in (s,d//s)})

@cache
def phi(g,d):
    x = 3**(g*d)-1
    for j in divisors(d)[:-1]:
        x,r = divmod(x,phi(g,j))
        assert r==0
    return x

def odd(x):
    return x//(x&-x)

def blocks(g,ds):
    return prod(odd(phi(g,d)) for d in ds)

aa,r = divmod(
    2*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)),7)
bb0 = 97*blocks(1,(432,816,912,2448,5168,139536))
assert r==0 and (A//C)%aa==0 and (S//C)%bb0==0

da = divisors(69768)
ds = [d for d in divisors(139536) if 69768%d]
WA = [phi(1,d) for d in da]
WS = [odd(phi(1,d)) for d in ds]
assert prod(WA)==2*A//C and prod(WS)==S//C

signed = []
for d in da:
    if d%12!=6:
        continue
    k=d//6
    a,b=3**k+1,3**((k+1)//2)
    x,y=gcd(phi(1,d),a-b),gcd(phi(1,d),a+b)
    assert x*y==phi(1,d) and gcd(x,y)==1
    signed.extend((x,y))
assert len(signed)==24 and sum(x>1 for x in signed)==23
assert sorted(gcd(phi(1,54),3**9+1+s*3**5) for s in (-1,1))==[19441,19927]
for p in (19441,19927):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert pow(3,54,p)==1 and pow(3,27,p)!=1 and pow(3,18,p)!=1

def refine(values):
    values=set(values)-{1}
    while True:
        seq=sorted(values)
        hit=next(((a,b,g) for i,a in enumerate(seq) for b in seq[:i]
                  if (g:=gcd(a,b))>1),None)
        if hit is None:
            return seq
        a,b,g=hit
        values.difference_update((a,b))
        values.update({g,a//g,b//g}-{1})

allA=refine(set(WA)|set(signed)|{aa,(A//C)//aa})
moveA=[q for q in allA if any(w%q==0 for w in signed)]
allS=refine(set(WS)|{bb0,(S//C)//bb0})
assert (len(moveA),len(allS))==(23,18)

def stock(whole,chosen,atoms):
    factors=[]
    for q in atoms:
        e,t=0,whole
        while t%q==0:
            e+=1
            t//=q
        assert e
        factors.append((q,e))
    pool=prod(q**e for q,e in factors)
    other=whole//chosen
    x=chosen//gcd(chosen,pool)
    y=other//gcd(other,pool)
    assert x*y*pool==whole and gcd(x*y,pool)==1
    return sorted(factors,reverse=True),x,y

SA=stock(A//C,aa,moveA)
SB=stock(S//C,bb0,allS)
assert prod(e+1 for _,e in SA[0])==12582912
assert prod(e+1 for _,e in SB[0])==393216

def ceil(a,b):
    return -(-a//b)

def log_series(x):
    t=(x-1)/(x+1)
    value,y=Fr(0),t
    for k in range(34):
        value+=2*y/(2*k+1)
        y*=t*t
    # y is t^69. Bound the uncomputed positive tail geometrically.
    return value,value+2*y/(69*(1-t*t))

LN2,LN3=log_series(Fr(2)),log_series(Fr(3))
def logs(x):
    # Lower and upper integer bounds for L*log_3(x).
    e=x.bit_length()-1
    k=max(0,e-34)
    n=x>>k
    lo=log_series(Fr(n,2**(e-k)))[0]
    hi=log_series(Fr(n+int(k>0),2**(e-k)))[1]
    lo=L*(e*LN2[0]+lo)/LN3[1]
    hi=L*(e*LN2[1]+hi)/LN3[0]
    return lo.numerator//lo.denominator,ceil(hi.numerator,hi.denominator)

def merge(rs,m,ss,n):
    v=pow(m,-1,n)
    return [a+m*((b-a)*v%n) for a in rs for b in ss],m*n

targets,M=merge([26*27],26*64,[26*2%3],3)
for j,p in enumerate(F[:5],1):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))
    targets,M=merge(targets,M,[26%p,-26%p],p)
assert len(set(targets))==32

p3=[1]
for _ in range(E3):
    p3.append(3*p3[-1]%M)

def states(whole,data):
    atoms,x,y=data
    low=logs(ceil(whole,isqrt(26*V)))[0]
    high=logs(isqrt(2*V//13))[1]
    rows=[(e,logs(q),[pow(q,j,M) for j in range(e+1)])
          for q,e in atoms]
    tail=[0]*(len(rows)+1)
    for i in range(len(rows)-1,-1,-1):
        e,(_,h),_=rows[i]
        tail[i]=tail[i+1]+e*h

    def visit(i,x,y,lo,hi,code):
        if lo>high or hi+tail[i]+E3*L<low:
            return
        if i==len(rows):
            for k in range(max(0,ceil(low-hi,L)),
                           min(E3,(high-lo)//L)+1):
                a,b=x*p3[k]%M,y*p3[E3-k]%M
                yield (169*a*a+b*b)%M,code,k
            return
        e,(l,h),powers=rows[i]
        for j in range(e+1):
            yield from visit(i+1,x*powers[j]%M,y*powers[e-j]%M,
                             lo+j*l,hi+j*h,code*(e+1)+j)
    yield from visit(0,x%M,y%M,*logs(x),0)

def decode(data,code,k):
    atoms,x,_=data
    for q,e in reversed(atoms):
        code,j=divmod(code,e+1)
        x*=q**j
    assert code==0
    return x*3**k

lookup={}
nr=0
for r,j,k in states(S,SB):
    lookup.setdefault(r,[]).append((j,k))
    nr+=1
nl=0
matches=[]
for r,j,k in states(A,SA):
    nl+=1
    for target in targets:
        matches.extend((j,k,t,h) for t,h in lookup.get((target-r)%M,()))
assert (nl,nr,len(matches))==(9825,75384,1)
print("exact modular counts",nl,nr,len(matches))

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]**2+z[1]**2

def mark(U,j,p):
    return all((v%p==0)==bool((i&j).bit_count()%2) and v!=0
               for i,e in enumerate(E,1)
               for v in [(U*U-pow(3,e,p*p))%(p*p)])

seen=[]
for i,k,j,l in matches:
    a,d=decode(SA,i,k),decode(SB,j,l)
    assert A%a==S%d==0 and (a,d)==(aa,bb0*3**951)
    x,y=A//a,S//d
    U,r=divmod(169*(a*a+d*d)+x*x+y*y,26)
    assert r==0 and U%3==2 and U%64==27
    assert B*B<U*U<=2*B*B+25
    assert all((U*U-pow(3,e,p))%p for p in I for e in E)
    for r,j in ((3,-2),(3,2)):
        X=r*x-j*y-13*(r*a-j*d)
        Y=j*x+r*y-13*(j*a+r*d)
        if X%26 or Y%26:
            continue
        X//=26
        Y//=26
        assert U==B+2*(X*X+Y*Y)
        pairs=((4,((X,Y),(X+r*a-j*d,Y+j*a+r*d))),
               (2,((X+r*a,Y+j*a),(X-j*d,Y+r*d))))
        for label,pair in pairs:
            assert norm(mul((2,0),mul(*pair)))==U*U-3**E[label-1]
        rows=tuple(p for j0,p in enumerate(F,1) if mark(U,j0,p))
        seen.append((j,U%2**32,rows))

assert seen==[(-2,174009051,F[:5])]
print("genuine witnesses",seen)
