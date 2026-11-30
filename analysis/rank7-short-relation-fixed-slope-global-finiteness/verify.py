def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def add(a, b):
    out = [0]*max(len(a),len(b))
    for z in (a,b):
        for i,x in enumerate(z):
            out[i] += x
    return out

def rem(a, g, m=0):
    n = len(g)-1
    a = (a+[0]*n)[:max(n,len(a))]
    for i in range(len(a)-1,n-1,-1):
        q = a[i]%m if m else a[i]
        for j,c in enumerate(g[:-1]):
            a[i-n+j] -= q*c
    return [x%m for x in a[:n]] if m else a[:n]

def pack(v):
    return sum((x&1)<<i for i,x in enumerate(v))

def bits(x,n):
    return [(x>>i)&1 for i in range(n)]

def linear(columns,rhs):
    basis,ker = {},[]
    for i,v in enumerate(columns):
        tag = 1<<i
        while v and v.bit_length() in basis:
            w,b = basis[v.bit_length()]
            v ^= w
            tag ^= b
        if v:
            basis[v.bit_length()] = v,tag
        else:
            ker.append(tag)
    tag = 0
    while rhs:
        if rhs.bit_length() not in basis:
            return None
        v,b = basis[rhs.bit_length()]
        rhs ^= v
        tag ^= b
    return tag,ker

def degrees(g,p):
    def trim(a):
        a = [x%p for x in a]
        while a and not a[-1]:
            a.pop()
        return a

    def gcd_degree(a,b):
        a,b = trim(a),trim(b)
        while b:
            u = pow(b[-1],-1,p)
            b = [u*x%p for x in b]
            a,b = b,trim(rem(a,b,p))
        return len(a)-1

    u,out = [0,1],[]
    for k in range(1,len(g)):
        v = [1]
        for _ in range(p):
            v = rem(mul(v,u),g,p)
        u = v
        d = gcd_degree(g,add(u,[0,-1]))-sum(i for i in out if k%i == 0)
        assert d >= 0 and d%k == 0
        out += [k]*(d//k)
    assert sum(out) == len(g)-1
    return out

t,A = 5**10,3**540-3**113+7986363
G = [A]+[0]*26+[1]
G[20] = -1
C,r = divmod(t**27-t**20+A,441*39929)
assert r == 0 and C.bit_length() == 832
assert degrees(G,2) == [8,19] and degrees(G,5) == [10,17]

a = [3,2,1,6,3,5,7,0,7]
b = [0,6,6,2,2,4,7,2]
c = [0,6,5,0,4,6,6,1]
P = [1,0,3,2,2,0,2,3,1,0,3,1,3,2,2,1,0]
Q = [3,0,3,2,2,0,2,3,1,2,1,3,3,2,0,0,1]
D = bits(36868,17)
assert tuple(map(pack,(a,b,c))) == (373,64,132)
assert all(x%8 == 0 for x in add(add(mul(a,D),mul(b,P)),mul(c,Q)))

def prod(a,b,m=0):
    return rem(mul(a,b),G,m)

base = [bits(1<<i,27) for i in range(27)]
square = [pack(prod(e,e,2)) for e in base]
assert linear([pack(prod(e,a,2)) for e in base],1) is not None
f = mul([t,-1],add(mul(b,b),mul(c,c)))
for odd in (0,1):
    delta = rem(add(f,[-odd*v for v in mul(a,a)]),G)
    tag,ker = linear(square,pack(delta))
    assert not ker
    w = bits(tag,27)
    v = [x-y for x,y in zip(prod(w,w),delta)]
    if not odd:
        assert v[6]%4 == 2
        continue
    columns = [pack(prod(e,w,2)) for e in base]
    assert linear(columns,1) is not None and all(x%4 == 0 for x in v)
    _,ker = linear([x^y for x,y in zip(square,columns)],
                   pack([x//4 for x in v]))
    assert len(ker) == 2

R,L = 3**20,3**20-1
assert L**27+L**20 < A < R**27+R**20
assert (7*L-sum(a[:-1]))**2*L**2 > 180000**2*(t+R)*(
    (2*R+sum(b[:-1]))**2+(R+sum(c[:-1]))**2)
assert (L-1-41000)**2 > 2*41000**2*(t+R)

H = [0]*28
for i,v in ((0,1),(10,2),(20,1),(26,-2),(27,1)):
    H[i] = v
u = [1]+[0]*9+[1]
# At t=3 and (a,b,c)=(1,0,1), slope s=1 gives delta=2-X.
assert add([0]*26+[2,-1],[-v for v in mul(u,u)]) == [-v for v in H]
assert sum(v*3**i for i,v in enumerate(H)) == 59050**2+1594323**2
print("four dyadic branches; native denominator > 180000; genus 26")
