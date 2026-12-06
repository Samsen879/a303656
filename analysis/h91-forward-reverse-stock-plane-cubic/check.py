from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
assert (g, rem, d.bit_length()) == (600836544, 0, 755)
assert d % 29 == 0 and gcd(d, 330) == 1 and 221**4 > 2**31

def D(n, x, two, mul, sub):
    a, b = two, x
    for bit in bin(n)[2:]:
        c = sub(mul(a,b), x)
        if bit == "1":
            a, b = c, sub(mul(b,b), two)
        else:
            a, b = sub(mul(a,a), two), c
    return a

def sc(n, M):
    return D(n,38,2,lambda x,y:x*y%M,lambda x,y:(x-y)%M)

def mul(u, v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e

def sub(u, v):
    return u[0]-v[0], u[1]-v[1]

def nm(u):
    a,b = u
    return a*a-356*a*b+49284*b*b

def ev(f, x):
    u = (0,0)
    for c in reversed(f):
        u = sub(mul(u,x), (-c,0))
    return u


from itertools import permutations
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def minus(a): return (-a[0],-a[1])
def det(A):
    ans=(0,0)
    for i in permutations(range(3)):
        z=mul(mul(A[0][i[0]],A[1][i[1]]),A[2][i[2]])
        sign=sum(i[r]>i[s] for r in range(3) for s in range(r+1,3))%2
        ans=plus(ans,minus(z) if sign else z)
    return ans
for a,expected in ((1,2058),(2,7015)):
    X=D(3*5**a,(0,1),(2,0),mul,sub);Y=D(22,(-356,-1),(2,0),mul,sub)
    b0=minus(mul(X,Y)); c0=sub(plus(mul(X,X),mul(Y,Y)),(4,0))
    cols=((c0,b0,(1,0)),((-1,0),plus(c0,(3,0)),b0),
          (minus(b0),sub(mul((3,0),b0),(1,0)),plus(c0,(3,0))))
    M=nm(det(tuple(zip(*cols))))
    assert M.bit_length()==expected and gcd(sc(15*g*d,M)-1,M)==1
    print(a,M.bit_length(),gcd(sc(15*g*d,M)-1,M))
