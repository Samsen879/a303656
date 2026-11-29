from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm, prod

def cubic(x): return x*(x-70)*(x+300)

def classes(a,b,primes,mods,positive=False):
    D={1}
    for p in primes: D |= {p*d for d in D}
    if not positive: D |= {-d for d in D}
    for mod in mods:
        squares={x*x%mod for x in range(mod)}
        D={d for d in D if any((c+a*x*x+e*x**4)%mod in squares
              for c,e in ((d,b//d),(b//d,d)) for x in range(mod))}
    return D

assert classes(230,-21000,(2,3,5,7),(37,)) == {
    s*d for s in (-1,1) for d in (1,3,7,10,21,30,70,210)}
assert classes(-460,136900,(2,5,37),(32,9),True)=={1}

G=((-4,296),(-250,2000),(0,0),(70,0))
D=(5250,-388500)
assert all(y*y==cubic(x) for x,y in G+(D,))

def sf(n):
    s,n=(-1 if n<0 else 1),abs(n)
    for p in range(2,isqrt(n)+1):
        while n%(p*p)==0: n//=p*p
    return s*n

k=(-1,-10,-210,70)
assert len({sf(prod(d for d,b in zip(k,v) if b))
            for v in product((0,1),repeat=4)})==16
assert sf(D[0])==sf(k[0]*k[2])==210

def field(p):
    assert all(p%d for d in range(2,isqrt(p)+1)) and (70*300*370)%p
    def add(A,B):
        if A is None: return B
        if B is None: return A
        x,y=A
        z,w=B
        if x==z and (y+w)%p==0: return None
        if x==z: m=(3*x*x+460*x-21000)*pow(2*y,-1,p)%p
        else: m=(w-y)*pow(z-x,-1,p)%p
        u=(m*m-230-x-z)%p
        return u,(m*(x-u)-y)%p
    def mult(n,P):
        A=None
        while n:
            if n%2: A=add(A,P)
            n//=2
            if n: P=add(P,P)
        return A
    E=[None]+[(x,y) for x,y in product(range(p),repeat=2)
              if (y*y-cubic(x))%p==0]
    return add,mult,E

def ker(p,l):
    add,mult,E=field(p)
    P,Q0=[(x%p,y%p) for x,y in G[:2]]
    lE={mult(l,T) for T in E}
    return {(m,n) for m,n in product(range(l),repeat=2)
            if add(mult(m,P),mult(n,Q0)) in lE}

assert ker(31,3)=={(0,i) for i in range(3)}
assert ker(41,3)=={(i,i) for i in range(3)}
assert ker(71,5)=={(i,0) for i in range(5)}
assert ker(83,5)=={(i,3*i%5) for i in range(5)}

primes=(31,41,61,71)
assert [len(field(p)[2]) for p in primes]==[24,36,48,80]
def panel(p,two_only):
    add,mult,E=field(p)
    odd=len(E)
    while odd%2==0: odd//=2
    c=odd if two_only else 1
    orbits=[]
    for x,y in G:
        P=mult(c,(x%p,y%p))
        O=[None]
        while (T:=add(O[-1],P)) is not None: O.append(T)
        orbits.append(O)
    target=mult(c,(D[0]%p,D[1]%p))
    assert target is not None
    periods=tuple(map(len,orbits))
    out={}
    for digits in product(*(range(n) for n in periods)):
        R=None
        for O,i in zip(orbits,digits): R=add(R,O[i])
        if R is None or R==target: out[digits]=1 if R is None else -1
    return periods,out

def join(two_only):
    data=[panel(p,two_only) for p in primes]
    period=tuple(lcm(*v) for v in zip(*(d for d,_ in data)))
    out={}
    for c in product(*(range(n) for n in period)):
        residues=[tuple(a%m for a,m in zip(c,d)) for d,_ in data]
        if all(r in S for r,(_,S) in zip(residues,data)):
            out[c]=tuple(S[r] for r,(_,S) in zip(residues,data))
    return period,out

m,V=join(True)
assert m==(4,4,2,2) and len(V)==4 and V[2,2,0,0]==(1,1,-1,1)
m,V=join(False)
assert m==(36,180,2,2)
assert V=={(0,0,0,0):(1,)*4, (11,120,1,0):(-1,)*4,
           (12,120,0,0):(1,)*4, (23,60,1,0):(-1,)*4,
           (24,60,0,0):(1,)*4, (35,0,1,0):(-1,)*4}

q,d=Q(2,69),Q(-15959,4761)
assert d*d==25*q**4+1500*q**3+1790*q*q+300*q+1
h=(d+1+150*q)/q**2
x=(h+145)/2
assert (x,x-70,x+300)==tuple(Q(j,2)**2 for j in (71,69,79))
assert 1-5*q*q==Q(4741,4761) and 68**2<4741<69**2

def forms(a,b):
    g=a*a-5*b*b
    X=a**4+20*a**3*b+30*a*a*b*b+100*a*b**3+25*b**4
    return g,15*X*X-14*g**4

M=prod(primes)
assert forms(1,0)==(1,1) and forms(0,1)==(-5,625)
a,b=M//61,61
assert gcd(a,b)==1 and a*b==M
for p in primes:
    g,d2=forms(a,b)
    s=a*a+5*b*b
    assert s%p and d2%p==s**4%p
    assert (g-s)%p==0 if p==61 else (g+s)%p==0
assert forms(1,M)[1]%17==5 and pow(5,8,17)==16
assert M==5504701 and (M*M+5)//2==15150866549703
print("PASS", m, V, (M*M+5)//2)

