from functools import cache
from math import gcd, isqrt, lcm, prod

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g=gcd(E,S)
C=S//(657*g)
d=C//275
assert g==600836544 and S==657*g*C and C==275*d and gcd(d,330)==1
H=5215595*d
guard=2*3*5*7*11*19*23*31*C

def D(n,t,m):
    a,b=2,t
    for bit in bin(n)[2:]:
        z=(a*b-t)%m
        a,b=(z,(b*b-2)%m) if bit=="1" else ((a*a-2)%m,z)
    return a

assert gcd(guard,D(15*g*d,38,guard)-1)==1

# Basis bits are sqrt(-11), alpha_1, alpha_2, sqrt(10).
@cache
def red(i,j,k,t):
    if i>=2:
        return {v:-11*c for v,c in red(i-2,j,k,t).items()}
    if t>=2:
        return {v:10*c for v,c in red(i,j,k,t-2).items()}
    if j<2 and k<2:
        return {i+2*j+4*k+8*t:1}
    terms=((-178,i,j-1,k,t),(40,i+1,j-1,k,t),(-1,i,j-2,k,t)) if j>=2 else (
           (-178,i,j,k-1,t),(-40,i+1,j,k-1,t),(-1,i,j,k-2,t))
    out={}
    for c,*es in terms:
        for v,b in red(*es).items():
            out[v]=out.get(v,0)+c*b
    return out

def basis(i):
    return tuple(int(i==j) for j in range(16))

bits=[tuple(i>>j&1 for j in range(4)) for i in range(16)]
table=[[tuple(red(*(a+b for a,b in zip(x,y))).items())
        for y in bits] for x in bits]
one=basis(0)
units=(tuple(19 if i==0 else 6 if i==8 else 0 for i in range(16)),
       basis(2),basis(4))

def egcd(a,b):
    s,t,u,v=1,0,0,1
    while b:
        q=a//b
        a,b,s,t,u,v=b,a%b,u,v,s-q*u,t-q*v
    return a,s,t

def colength(cols,m):
    ans=1
    for dim in range(16,0,-1):
        b,h=[0]*(dim-1),m
        zeros=[]
        for col in cols:
            a,last=col[:-1],col[-1]
            if last==0:
                zeros.append(a)
                continue
            q,u,v=egcd(h,last)
            zeros.append(tuple(((h//q)*x-(last//q)*y)%m
                               for x,y in zip(a,b)))
            b=[(u*y+v*x)%m for x,y in zip(a,b)]
            h=q
        ans*=h
        cols=zeros
    return ans

def modular(m,orders,prime_lists,ks=None):
    # Returns (unsaturated index, saturated index).
    m//=gcd(m,pow(guard,m.bit_length(),m))
    if m==1:
        return 1,1
    n0,n1,n2=orders
    assert n0%10368==0 and H%(n0//10368)==0
    assert n1!=n2 and all(n%9==0 and C%(n//9)==0 for n in (n1,n2))
    M=lcm(*orders)
    for n,ps in zip(orders,prime_lists):
        for q in ps:
            assert n%q==0 and all(q%i for i in range(2,isqrt(q)+1))
            while n%q==0:
                n//=q
        assert n==1

    def mul(a,b):
        out=[0]*16
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:
                        for k,c in table[i][j]:
                            out[k]+=c*x*y
        return tuple(a%m for a in out)

    def power(a,n):
        b=one
        while n:
            if n&1:
                b=mul(a,b)
            n//=2
            if n:
                a=mul(a,a)
        return b

    def sub(a,b):
        return tuple((x-y)%m for x,y in zip(a,b))

    def index(rows):
        return colength([mul(a,basis(i)) for a in rows
                         for i in range(16)],m)

    rows=[sub(power(a,n),one) for a,n in zip(units,orders)]
    if ks is not None:
        assert all(0<=k<M and M//gcd(M,k)==n for k,n in zip(ks,orders))
        D0,bs=M,[]
        for k in ks:
            D0,u,v=egcd(D0,k)
            bs=[u*a%M for a in bs]+[v%M]
        assert D0==1 and sum(a*k for a,k in zip(bs,ks))%M==1
        x=one
        for a,b in zip(units,bs):
            x=mul(x,power(a,b))
        rows.extend(sub(power(x,k),a) for k,a in zip(ks,units))

    raw=index(rows)
    if raw==1:
        return 1,1
    B=one
    for a,n,ps in zip(units,orders,prime_lists):
        for q in ps:
            B=mul(B,sub(power(a,n//q),one))
    co=index(rows+[power(B,16*m.bit_length())])
    assert raw%co==0
    return raw,raw//co

p=67763063787851521
qs=(2,3,5,11,29,43,137,293,1187)
assert p-1==20736*5*11*29*43*137*293*1187
assert all(all(q%i for i in range(2,isqrt(q)+1)) for q in qs)
assert pow(14,p-1,p)==1 and all(pow(14,(p-1)//q,p)!=1 for q in qs)
M=(p-1)//2

eps,a1,a2=3660932877745965,25041164466548384,51647144227538272
assert (eps-3)**2%p==10
for a in (a1,a2):
    t=(a+pow(a,-1,p))%p
    assert (t*t+356*t+49284)%p==0
ks=(10831468751568629,16657543595356416,32035000205093760)
assert tuple(pow(196,k,p) for k in ks)==(eps*eps%p,a1,a2)
ms=tuple(M//gcd(M,k) for k in ks)
r=29*137*293*1187
assert ms==(10368*55*r,45*11*43*r,9*11*43*r)
assert d%r==0 and gcd(p*p,D(15*g*d,38,p*p)-1)==p
pss=tuple(tuple(q for q in qs if n%q==0) for n in ms)
m=p*p*8566145281

assert modular(m,ms,pss,ks)==(p*p,p*p)
assert modular(m,ms,pss)==(p**8,p**8)
assert modular(m,ms,pss,ks[:2]+(2*ks[2]%M,))==(1,1)

big=13*M
lower=tuple(k+M*((bit-k)*pow(M,-1,13)%13)
            for k,bit in zip(ks,(0,1,0)))
large=(ms[0],13*ms[1],ms[2])
assert tuple(big//gcd(big,k) for k in lower)==large
assert modular(m,large,(pss[0],pss[1]+(13,),pss[2]),lower)==(p*p,1)

stock=(13,17,29,37,41,43,47,53,59,61,67,71,79,83,89,97,101,103,
       107,109,113,127,131,137,151,163,167,173,179,181,193,
       211,227,233,239,251,263,271,281,283,293,307,313,331,347,
       359,367,379,419,431,439,443,463,467,479,487,503,547,563,
       587,593,643,739,751,787,839,991,1051,1187,1423,1447,1451,
       1459,1543,1747,1879,2011,2083,2143,2179,2203,2243,2467,
       2539,3011,4007,4243,4259,17923)
assert d==prod(stock) and len(set(stock))==89
assert modular(m,(10368*d,225*d,99*d),
               ((2,3,*stock),(3,5,*stock),(3,11,*stock)))==(1,1)
print("modular joint-content controls passed")
