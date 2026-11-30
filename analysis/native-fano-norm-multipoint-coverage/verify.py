from math import gcd, isqrt, prod

def mul(A,B,n):
    w = (2*n.bit_length()+min(len(A),len(B)).bit_length()+7)//8
    def pack(a):
        return int.from_bytes(
            b"".join(x.to_bytes(w,"little") for x in a),"little")
    z = (pack(A)*pack(B)).to_bytes((len(A)+len(B)-1)*w,"little")
    return [int.from_bytes(z[i:i+w],"little")%n
            for i in range(0,len(z),w)]

def inverse(F,d,n):
    assert F[0]==1
    G = [1]
    while len(G)<d:
        t = min(2*len(G),d)
        A = mul(F[:t],G,n)[:t]
        A += [0]*(t-len(A))
        G = mul(G,[((2 if i==0 else 0)-x)%n
                   for i,x in enumerate(A)],n)[:t]
    return G

def rem(F,B,n):
    d = len(F)-len(B)+1
    if d<=0:
        return F
    Q = mul(F[::-1][:d],inverse(B[::-1],d,n),n)[:d][::-1]
    H = mul(Q,B,n)
    return [(F[i]-H[i])%n for i in range(len(B)-1)]

def tree(xs,n):
    if len(xs)==1:
        return ([-xs[0]%n,1],None,None)
    h = len(xs)//2
    l,r = tree(xs[:h],n),tree(xs[h:],n)
    return mul(l[0],r[0],n),l,r

def values(F,T,n):
    G = rem(F,T[0],n)
    if T[1] is None:
        yield G[0]
    else:
        yield from values(G,T[1],n)
        yield from values(G,T[2],n)

def hit(n,start,step,count):
    if not count:
        return None
    m = isqrt(count-1)+1
    full = count//m
    if full:
        P = tree([-start-step*i for i in range(m)],n)[0]
        points = tree([step*m*j for j in range(full)],n)
        for j,v in enumerate(values(P,points,n)):
            if gcd(n,v)>1:
                return next(start+step*i for i in range(m*j,m*(j+1))
                            if gcd(n,start+step*i)>1)
    return next((start+step*i for i in range(m*full,count)
                 if gcd(n,start+step*i)>1),None)

def norm(n):
    assert n>0
    while n%2==0:
        n//=2
    while n>1:
        if n%4==3:
            return False
        if isqrt(n)**2==n:
            return True
        d = hit(n,3,4,(isqrt(n)+1)//4)
        if d is None:
            return True
        g = gcd(d,n)
        p = hit(g,2,1,isqrt(g)-1) or g
        e = 0
        while n%p==0:
            n//=p
            e+=1
        if p%4==3 and e%2:
            return False
    return True

S = {x*x+y*y for x in range(71) for y in range(71)}
assert all(norm(n)==(n in S) for n in range(1,5000))

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
T = 2*prod(p*p for p in P)
k = 8732953510580026147810689787569370037240378698023
for p in range(3,101400,4):
    if any(p%d==0 for d in range(3,isqrt(p)+1,2)):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {x for v in a for x in (v,-v%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

b = 3**46189
U = b*b+2*k*k
N = (U-3**22610)//2
p = 86975743
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert hit(N,p-16,4,9)==p and N%p==0 and N%(p*p)!=0
m = isqrt((isqrt(N)+1)//4-1)+1
assert (N.bit_length(),m.bit_length())==(146415,36603)

def branches(p,b,a,k,T):
    out = set()
    for sign in (-1,1):
        z = (sign*a-b*b)*pow(2,-1,p)%p
        r = pow(z,(p+1)//4,p)
        if r*r%p==z:
            out |= {(x-k)*pow(T,-1,p)%p for x in (r,-r)}
    return {t for t in out if t<89}

assert (-2*k*pow(T,-1,p))%p==72723179
assert [(j,t) for j,c in enumerate(C,1) if j!=4
        for t in branches(p,b,pow(3,c//2,p),k,T)]==[(2,0)]

q,B,A = 103,3**103,3**12
J = sorted(branches(q,B,A,q,516))
assert J==[18,39,64,85]
assert [((B*B+2*(q+516*t)**2)**2-A*A)%(q*q)//q
        for t in J]==[21,86,25,65]
for t in (0,88):
    V = B*B+2*(q+516*t)**2
    assert 25+B**4<25+V*V<=2*(25+B**4)
print("PASS: exact batch gate, native rejection, sharp four-root cap")
