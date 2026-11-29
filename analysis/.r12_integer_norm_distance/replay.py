from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 176461474920910931941810569527860928370828363064621083539311483076163467530
beta = (39480499,2496966)
one = (1,0)

def pell(e, n):
    def mul(a, b):
        x,y = a
        u,v = b
        return (x*u+250*y*v)%n, (x*v+y*u)%n
    a,b = one,beta
    while e:
        if e&1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a

def t(k, n):
    y,w = pell(R+M*k,n)
    z = 2*y*w%n
    return (500*z**4+180*z*z)%n

def inert(p):
    return p%4==3 and all(p%d for d in range(2,isqrt(p)+1))

def qr(x,p):
    return pow(x%p,(p-1)//2,p) in (0,1)

def primitive_pair(n):
    for x in range(isqrt(n//2)+1):
        y = isqrt(n-x*x)
        if x*x+y*y==n and gcd(x,y)==1:
            return x,y
    return None

def norm(a):
    return sum(x*x for x in a)

def divrem(a,b):
    x,y = a
    u,v = b
    n = norm(b)
    r = (2*(x*u+y*v)+n)//(2*n)
    s = (2*(y*u-x*v)+n)//(2*n)
    return (r,s),(x-r*u+s*v,y-r*v-s*u)

def recover(A,Q,J):
    assert Q>0 and Q%2
    b = (1-Q)//2
    assert J*J+b*b==Q*A
    g,r = (Q,0),(b,J)
    while r != (0,0):
        g,r = r,divrem(g,r)[1]
    w,remainder = divrem((b,J),g)
    assert remainder==(0,0) and norm(g)==Q
    out = w[0]+g[0],w[1]-g[1]
    assert (norm(w),norm(out))==(A,A+1)
    return w,out

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
assert pell(R,9)==pell(M,9)==one
guards = (7,11,19,23,31)
assert all(inert(p) and pell(R,p*p)==pell(M,p*p)==one for p in guards)

p = 79
assert inert(p) and pell(M*p*p,p**3)==one
assert (t(205,p**3)+9)%p**3==40*p*p and not qr(-5,p)
assert 1421%24==5 and 1421%79==78 and 0<=1421<24*79
assert primitive_pair(9005)==(13,94)
assert (-160-(9006//79)**2)%79==37 and not qr(37,79)

def passes(Q):
    return (Q%5 in (0,4) and qr(-160-((Q+1)//79)**2,79)
            and (4*Q-((Q+1)//3)**2)%9 in (0,1,4,7)
            and all(qr(32*Q-(Q-1)**2,p) for p in guards)
            and primitive_pair(Q) is not None)

first = next(Q for Q in range(1421,509550,24*79) if passes(Q))
assert first==509549 and primitive_pair(first)==(310,643)

a,m = 5,24
for p,o,c in ((79,9,28),(10374487,9,7091029),(9887,9,7103),
              (352951,9,138734),(77171,8,22821),(128551,8,81362)):
    assert inert(p) and 0<c<p and (t(K,p**3)+o)%p**3==c*p*p
    sign = 1 if o==8 else -1
    a += m*((sign-a)*pow(m,-1,p)%p)
    m *= p
assert [(t(K,83)+o)%83 for o in (8,9)]==[72,73]
assert (a,m)==(93330901470347664213012123413,680947299714955222812613661304)
assert [(a+j*m)%5 for j in range(4)]==[3,2,1,0]
assert a+3*m==2136172800615213332650853107325

assert tuple(map(norm,recover(8,5,6)))==(8,9)
Z = 24
A = 500*Z**4+180*Z**2+8
assert tuple(map(norm,recover(A,20129909,56921826)))==(A,A+1)
H = 1+250*Z*Z
assert isqrt(H)**2!=H

p = 4259
assert inert(p) and pell(M,p*p)==one
assert (2*t(0,p*p)+73)%(p*p)==p*4017
print("PASS", first, a+3*m, "Gaussian recovery and e=73")
