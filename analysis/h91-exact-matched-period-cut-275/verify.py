from math import gcd, isqrt

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g=gcd(E,S)
C=S//(657*g)
d=C//275
assert g==2**6*3**2*7*11*19*23*31==600836544
assert S==657*g*C and C==275*d and gcd(d,330)==1
F=lambda t:t*t+356*t+49284

def mul(x,y,m,A=-356,B=-49284):
    a,b=x
    c,d=y
    return (a*c+B*b*d)%m,(a*d+b*c+A*b*d)%m

def pp(n,x,m,A=0,B=10):
    r=(1,0)
    while n:
        if n&1: r=mul(r,x,m,A,B)
        x=mul(x,x,m,A,B)
        n//=2
    return r

def D(n,x,m):
    a,b=(2,0),x
    for j in bin(n)[2:]:
        z=tuple((s-t)%m for s,t in zip(mul(a,b,m),x))
        if j=='1':
            a,b=z,mul(b,b,m)
            b=((b[0]-2)%m,b[1])
        else:
            a,b=mul(a,a,m),z
            a=((a[0]-2)%m,a[1])
    return a

def pell(n,m):
    return pp(n,(39480499,12484830),m)

guard=2*3*5*11*23*C
assert gcd(2*pell(3*g*C,guard)[0]-1,guard)==1
assert 356**2-4*49284==-11*80**2
assert 9*9%23==(-11)%23
assert (88-89*9)%23==0 and (88+89*9)%23!=0
assert 88**2+11*89**2==3*5**3*11*23
assert 160**2*(88**2+11*89**2)==800**2*3795
assert 5**11>224*3**11 and 4*16**2<11*15**2
assert 7**3>224 and 4*7**2<11*5**2 and 3**5>7*2**5

# Exact scaled Dickson values for the bounded odd-power trace check.
for q in (3,5,7):
    for a in range(-16,17):
        for b in range(-4,5):
            if not b or (a-b)%2:
                continue
            x,y=(2,0),(a,b)
            for _ in range(2,q+1):
                c,e=a*y[0]-11*b*y[1],a*y[1]+b*y[0]
                x,y=y,(c-4*x[0],e-4*x[1])
            assert y!=(-178*2**q,40*2**q)

rows=(
 (8566145281,19,5*7*11*29*37,(2,3,5,7,11,29,37),
  1073,(29,37),(4706502153,1680348962),2397345324,
  ({0},{0}),(set(),set())),
 (67763063787851521,14,5*11*29*43*137*293*1187,
  (2,3,5,11,29,43,137,293,1187),1381773643,(29,137,293,1187),
  (25041164466548384,51647144227538272),3660932877745965,
  ({1},set()),(set(),{1})),
)
t=(0,1)
for p,base,m,qs,r,ps,alpha,eps,symbol,exact in rows:
    assert all(all(q%i for i in range(2,isqrt(q)+1)) for q in qs)
    assert p-1==256*81*m and pow(base,p-1,p)==1
    assert all(pow(base,(p-1)//q,p)!=1 for q in qs)
    assert d%r==0 and (eps-3)**2%p==10
    n=18*g*r
    assert pell(n,p)==(1,0)
    assert all(pell(n//q,p)!=(1,0) for q in (2,3,*ps))
    assert gcd(p*p,2*pell(3*g*d,p*p)[0]-1)==p
    assert F(2*pell(2*E,p)[0])%p!=0
    ts=tuple((a+pow(a,-1,p))%p for a in alpha)
    assert ts[0]!=ts[1] and all(F(s)%p==0 for s in ts)
    assert all((p-1)%q==0 and (p-1)%(q*q)!=0 for q in (5,11))
    assert tuple({j for j,a in enumerate(alpha)
                  if pow(a,(p-1)//q,p)==1} for q in (5,11))==symbol

    def cap(n):
        a,b=D(n,t,p)
        return {i for i,s in enumerate(ts) if (a+b*s-2)%p==0}

    A,B,K=(gcd(9*d*c,p-1) for c in (25,11,1))
    assert (cap(A)-cap(A//3)-cap(K),cap(B)-cap(B//3)-cap(K))==exact

    def ind(n):
        a,b=D(n,t,p)
        a,b=pp(p-1,((a-2)%p,b),p,-356,-49284)
        return (1-a)%p,-b%p

    def negate(x):
        return (1-x[0])%p,-x[1]%p

    def selection(n):
        return mul(mul(ind(n),negate(ind(n//3)),p),negate(ind(K)),p)

    x,y=selection(A),selection(B)
    other=((y[0]-356*y[1])%p,-y[1]%p)
    assert mul(x,other,p)==(0,0)

    z,h=D(p-1,t,p**4)
    assert gcd(p**4,z-2,h)==p*p
    assert gcd(p**4,D(p-1,(78960998,0),p**4)[0]-2)==p*p
    print(p, "marginal", symbol, "exact", exact, "depth caps", (1,1))

M=256*81*55
classes=[1+M*k for k in range(55) if gcd(1+M*k,55*M)==1]
assert len(classes)==55
assert sum((a-1)%25!=0 and (a-1)%121!=0 for a in classes)==40
counts=[0,0,0]
for a in range(55):
    for b in range(55):
        x,y,u,v=a%5==0,b%5==0,a%11==0,b%11==0
        counts[0]+=(x or y) and (u or v)
        counts[1]+=(x and v) or (y and u)
        counts[2]+=(x and v and not y and not u) or (y and u and not x and not v)
assert counts==[189,109,80]
