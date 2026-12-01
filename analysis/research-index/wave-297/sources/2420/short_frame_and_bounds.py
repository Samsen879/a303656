from itertools import combinations
from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E,S)
B = S//g
T = (0,1)
t1 = (4*39480499**2-2,0)
assert g == 600836544

def dot(x,y): return sum(a*b for a,b in zip(x,y))
u,v = (8,54*(E%S)),(0,54*S)
while True:
    if dot(v,v)<dot(u,u): u,v=v,u
    k=(2*dot(u,v)+dot(u,u))//(2*dot(u,u))
    if not k: break
    v=tuple(y-k*x for x,y in zip(u,v))

def decode(w):
    a,b=w[0]//8,w[1]//54
    return (a,b) if a>0 else (-a,-b)

u,v=decode(u),decode(v)
w=tuple(x+y for x,y in zip(u,v))
def det(x,y): return x[0]*y[1]-x[1]*y[0]
c=pow(E//g,-1,B)
short=(u,v,w)
native=((B,0),(c,g),(B+c,g))
assert det(u,v)==-S and det(*native[:2])==S
assert all((a*E-b)%S==0 for a,b in short+native)
coord=tuple(((a-c*(b//g))//B,b//g) for a,b in short[:2])
assert all((B*i+c*j,g*j)==row for (i,j),row in zip(coord,short[:2]))
assert det(*coord)==-1
assert [(a.bit_length(),abs(b).bit_length()) for a,b in short]==[(402,396),(396,400),(402,400)]
assert [gcd(a,B) for a,b in short]==[657,1,1]

def mul(x,y,m):
    a,b=x
    c,d=y
    return (a*c-49284*b*d)%m,(a*d+b*c-356*b*d)%m
def add(x,y,m): return (x[0]+y[0])%m,(x[1]+y[1])%m
def sub(x,y,m): return (x[0]-y[0])%m,(x[1]-y[1])%m
def norm(x):
    a,b=x
    return a*a-356*a*b+49284*b*b
def D(n,x,m):
    a,b=(2,0),x
    for bit in bin(abs(n))[2:]:
        z=sub(mul(a,b,m),x,m)
        if bit=="1": a,b=z,sub(mul(b,b,m),(2,0),m)
        else: a,b=sub(mul(a,a,m),(2,0),m),z
    return a

def matrix_trace(n,x,m):
    def pair(r,s):
        return add(mul(r[0],s[0],m),mul(r[1],s[1],m),m)
    def prod(A,B):
        return tuple(tuple(pair(r,col) for col in zip(*B)) for r in A)
    z,o=(0,0),(1,0)
    R=((o,z),(z,o))
    A=((x,(-1,0)),(o,z))
    n=abs(n)
    while n:
        if n&1: R=prod(R,A)
        A=prod(A,A)
        n//=2
    return add(R[0][0],R[1][1],m)

def pell_trace(n,m):
    def pair(x,y):
        a,b=x
        c,d=y
        return (a*c+250*b*d)%m,(a*d+b*c)%m
    x,y=(1,0),(39480499,2496966)
    n=2*abs(n)
    while n:
        if n&1: x=pair(x,y)
        y=pair(y,y)
        n//=2
    return 2*x[0]%m,0

def residues(frame,m):
    rows=[]
    for a,b in frame:
        x,y=matrix_trace(a,T,m),pell_trace(b,m)
        assert x==D(a,T,m) and y==D(b,t1,m)
        rows.append(sub(x,y,m))
    cols=[v for r in rows for v in (r,mul(T,r,m))]
    d15=gcd(m,*(det(x,y) for x,y in combinations(cols,2)))
    d9=gcd(m,*(norm(r) for r in rows),
           *(v for x,y in combinations(rows,2)
             for v in (det(x,y),det(x,mul(T,y,m)))))
    assert d9==d15
    return rows,d9

for p in (2,5):
    ans=[residues(frame,p**5) for frame in (short,native)]
    assert all(z==p**4 for rows,z in ans)
    print(p,ans)

a,b=short[0]
s=657
assert a>0 and b>0 and gcd(a,b//g)==s and gcd(B//s,s)==1 and B%2
n=(a*E-b)//S
assert (a*E-b)==n*S and gcd(n,s)==1
A,C=a//s,b//s
assert 54*C+1<=7*A-2 and 223**16<2**125
for j,phi,lo,hi in zip((1,3,9,73,219,657),(1,2,6,72,144,432),(396,397,398,402,403,404),(397,398,399,403,404,405)):
    assert phi*(14*A-4)>2**lo
    assert phi*(125*A+32)<8*2**hi
    print(j,lo,hi)
def F(t): return t*t+356*t+49284
assert [(p,F(pell_trace(E,p)[0])%p) for p in (3,11,73)]==[(3,2),(11,5),(73,16)]
