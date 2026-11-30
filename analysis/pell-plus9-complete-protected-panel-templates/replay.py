import hashlib
import json
import sys
from collections import Counter
from math import gcd, isqrt, lcm, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
depth = {2:15,3:7,7:4,11:4,19:4,23:4,31:4}
L = 990

def power(e,n):
    def mul(x,y):
        return ((x[0]*y[0]+250*x[1]*y[1])%n,
                (x[0]*y[1]+x[1]*y[0])%n)
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        e //= 2
        b = mul(b,b)
    return a

base_A = dict.fromkeys(depth,1)
for p in (2,7,11,19,23,31):
    n = 128 if p==2 else p*p
    assert power(2*R,n)==power(2*M,n)==(1,0)
Y,Z = power(2*M,3**8)
assert Y==1 and Z%3**5==0
Z = power(2*R,3**8)[1]
assert Z%27==0 and Z%81!=0
base_A[3] = (1+30*(Z//3)**2)%3**7
assert base_A[3]==1702
base_B = {p:5*A-4 for p,A in base_A.items()}

def order_list(p,e):
    seq=[1,next(i for i in range(1,p) if pow(79,i,p)==1)]
    for j in range(2,e+1):
        d=seq[-1]
        seq.append(d if pow(79,d,p**j)==1 else d*p)
    return seq

orders = {p:order_list(p,e) for p,e in depth.items()}
T = {p:v[-1] for p,v in orders.items()}
G = {p:gcd(L,d) for p,d in T.items()}
assert T=={2:2048,3:729,7:147,11:13310,19:123462,23:267674,31:893730}
assert L % gcd(*T.values()) == 0 and lcm(L,*T.values())==lcm(*T.values())
assert all(L%gcd(T[p],T[r])==0 for p in T for r in T if p!=r)
slopes = {p:[x for x in range(p) if pow(1+x*x,(p-1)//2,p)==1]
          for p in depth if p!=2}

def correction(mu,s,u,v):
    a,b,c,d = -mu*u*u,-mu*u*v-5*s,-mu*u*v+5*s,-mu*v*v
    raw=(a-2*c,b-2*d,2*a+c,2*b+d)
    assert all(x%5==0 for x in raw)
    return tuple(x//5 for x in raw)

def templates():
    directions={}
    for x in range(-6,7):
        for y in range(-6,7):
            n=x*x+y*y
            u,v=x+2*y,y-2*x
            if 0<n<=44 and gcd(u,v)==1:
                directions.setdefault(n,(u,v))
    assert sorted(directions)==[1,2,5,10,13,17,25,26,29,34,37,41]
    for n,(u,v) in directions.items():
        for mu in range(1,44//n+1):
            if mu%5==0:
                continue
            b=mu*n
            for s in range(1,isqrt((10000-5*b*b)//10)+1):
                C=correction(mu,s,u,v)
                assert sum(x*x for x in C)==5*b*b+10*s*s
                yield (mu,b,s),C

def gram(C,q):
    a,b,c,d=C
    a,b,c,d=q+a,-2*q+b,2*q+c,q+d
    return a*a+c*c,a*b+c*d,b*b+d*d

def vp(x,p,e):
    d=0
    while d<e and x%p==0:
        x//=p
        d+=1
    return d

# 0: no root at this precision; 1: finite root only;
# 2: this precision certifies a full local root for all coefficient lifts.
def status(a,b,c,p,e):
    d=min(vp(v,p,e) for v in (a,b,c))
    if d==e:
        return 1
    a,b,c=(v//p**d for v in (a,b,c))
    e-=d
    if p==2:
        if b%2:
            return 2 if c%2==0 or (a+b+c)%2==0 else 0
        if not a%2:
            return 0
        if e==1:
            return 1
        D=(b//2)**2-a*c
    else:
        if not a%p:
            return 2 if b%p else 0
        D=b*b-4*a*c
    v=vp(D,p,e)
    if v==e:
        return 1
    if v%2:
        return 0
    u=D//p**v
    if p==2:
        if u%2**min(3,e-v)!=1:
            return 0
        return 2 if e-v>=3 else 1
    return 2 if pow(u%p,(p-1)//2,p)==1 else 0

def gate(C,q,p,e):
    f,g,j=gram(C,q)
    A,B=base_A[p],base_B[p]
    a,b,c=A*f-q*q*B,2*A*g,A*j-q*q*B
    if p==2:
        return max(status(16*c,4*b,a,p,e),status(16*a,4*b,c,p,e))
    possible=0
    for x,z in ((a,c),(c,a)):
        for t in slopes[p]:
            r=z*t*t+b*t+x
            if r%p:
                continue
            v=2*z*t+b
            if v%p:
                return 2
            st=status(z*p*p,v*p,r,p,e)
            if st==2:
                return 2
            possible=max(possible,st)
    return possible

def cells(C,p,limit):
    def walk(r,i):
        d=orders[p][i]
        for h in range(r,orders[p][i+1],d):
            st=gate(C,pow(79,h,p**(i+1)),p,i+1)
            if not st:
                continue
            if st==2 or i+1==limit:
                yield h,orders[p][i+1],st
            else:
                yield from walk(h,i+1)
    return list(walk(0,0))

def sizes(c,p,h):
    n0=n1=0
    for r,d,st in c:
        if (h-r)%gcd(G[p],d)==0:
            n=T[p]//lcm(G[p],d)
            n0+=n
            n1+=n*(st==2)
    return n0,n1

def census():
    first=Counter()
    stats=Counter()
    output=[]
    all_templates=sorted(templates())
    assert len(all_templates)==1818
    for tpl,C in all_templates:
        scan=list(range(L))
        for p in depth:
            e=5 if p==2 else 1
            d=orders[p][e]
            allowed={h for h in range(d) if gate(C,pow(79,h,p**e),p,e)}
            scan=[h for h in scan if h%d in allowed]
            if not scan:
                first[p]+=1
                break
        if not scan:
            continue
        cc={p:cells(C,p,e) for p,e in depth.items()}
        ns={p:[sizes(cc[p],p,h) for h in range(G[p])] for p in depth}
        hs=[]
        for h in scan:
            a=prod(ns[p][h%G[p]][0] for p in depth)
            b=prod(ns[p][h%G[p]][1] for p in depth)
            assert bool(a)==bool(b)
            if a:
                hs.append(h)
                stats['base']+=1
                stats['finite']+=a
                stats['robust']+=b
        if hs:
            if '--list' in sys.argv:
                print(tpl,hs)
            if '--fine' in sys.argv:
                print(tpl,[(p,cc[p]) for p in depth])
            output.append([tpl,[cc[p] for p in depth]])
    assert sum(first.values())==1626
    assert len(output)==141 and stats['base']==1687
    assert stats['finite']==1808957853465622148265984
    assert stats['robust']==1808766542419795843670016
    blob=json.dumps(output,separators=(',',':')).encode()
    assert hashlib.sha256(blob).hexdigest()==(
        '36c628a06279a64935aab0248ff572e4877e7cb3e5e501b4f5b7a3cb8470a578')
    print("1818 templates; 1677 excluded; 141 locally realizable; 1687 projected classes")

def jacobi(a,n):
    result=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                result=-result
        if a%4==n%4==3:
            result=-result
        a,n=n%a,a
    return result if n==1 else 0

def control():
    h,k=5,475615042029447126
    q=79**h
    n=79**11
    Z=power(2*(R+M*k),n)[1]
    assert (1+30*(Z*pow(3,-1,n))**2)%n==54*79**10
    for mu,u,v,expected,swap0,ts,swap7,t79 in [
        (1,-8,11,(-50,65,-7,9),1,(0,0,6,15,7,3),1,21),
        (37,-1,2,(-39,73,1,-2),0,(0,6,2,9,5,0),0,58)]:
        C=correction(mu,1,u,v)
        assert C==expected and mu*(u*u+v*v)==185
        f,g,j=gram(C,q)
        assert ((j if swap0 else f)-q*q)%8==0 and vp(2*g,2,4)==1
        for p,swap,t in zip((3,7,11,19,23,31),(swap0,swap7,0,0,0,1-swap0),ts):
            a,c=(f-q*q,j-q*q) if not swap else (j-q*q,f-q*q)
            assert t in slopes[p]
            assert (a+2*g*t+c*t*t)%p==0 and (2*g+2*c*t)%p!=0
        p,t=79,t79
        f,g,j=gram(C,0)
        a,b,c=54*f+4,108*g,54*j+4
        assert pow(54*pow(1+t*t,-1,p)%p,39,p)==1
        assert (a+b*t+c*t*t)%p==0 and (b+2*c*t)%p!=0

    D=q*q-37*q+1
    Z=power(2*(R+M*k),3*D)[1]
    B=(1+150*(Z//3)**2)%D
    assert (D,B)==(9468275968775760439,1098632613857475712)
    assert gcd(10*37*q*B,D)==1
    assert (jacobi(B,D),jacobi(q,D),jacobi(37*q,D))==(-1,-1,1)
    n,E=4259**2,1209556
    assert R%E==40 and M%E==0 and power(E,n)==(1,0)
    Z=power(80,n)[1]
    assert (2*(500*Z**4+180*Z*Z)+73)%n==4259*4017
    print("two full-depth literal controls; Jacobi rejects mu=37; e=73 passes")

census()
control()
