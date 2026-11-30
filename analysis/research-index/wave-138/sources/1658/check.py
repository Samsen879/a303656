from hashlib import sha256
from math import comb

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def add(a, b):
    out = [0]*max(len(a),len(b))
    for f in (a,b):
        for i,x in enumerate(f):
            out[i] += x
    return out

def trim(a,p):
    a = [v%p for v in a]
    while a and not a[-1]:
        a.pop()
    return a

def rem(a,f,p):
    a = trim(a,p)
    inv = pow(f[-1],-1,p)
    while len(a) >= len(f):
        q = a[-1]*inv%p
        off = len(a)-len(f)
        for i,v in enumerate(f):
            a[i+off] -= q*v
        a = trim(a,p)
    return a

def gcd_degree(a,b,p):
    a,b = trim(a,p),trim(b,p)
    while b:
        a,b = b,rem(a,b,p)
    return len(a)-1

def power(a,e,f,p):
    v = [1]
    while e:
        if e&1:
            v = rem(mul(v,a),f,p)
        a = rem(mul(a,a),f,p)
        e //= 2
    return v

def degrees(f,p):
    f = trim(f,p)
    u,out = [0,1],[]
    for i in range(1,len(f)):
        u = power(u,p,f,p)
        n = gcd_degree(f,add(u,[0,-1]),p)
        n -= sum(k for k in out if i%k == 0)
        assert n >= 0 and n%i == 0
        out.extend([i]*(n//i))
    assert sum(out) == len(f)-1
    return out

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
g = [sum(comb(j,i)*G[j]*t**(j-i)
         for j in range(i,28)) for i in range(28)]
C,r = divmod(g[0],441*39929)
assert r == 0 and C.bit_length() == 832
assert degrees(G,2) == [8,19] and degrees(G,5) == [10,17]

# Same fixed J, in ascending powers of d=X-t.
J = [
    1262378016842056331057095518900,
    11537212789122740103355209,
    96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904,
]
assert sha256(",".join(map(str,J)).encode()).hexdigest() == (
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
assert J[-1]%73 and degrees(J,73) == [6]

p = 11
F = mul(g,J)
h = [0]+F
assert F[0]%p and h[-1]%p
assert gcd_degree(h,[i*h[i] for i in range(1,35)],p) == 0
for factor,want in (([8,1],(10,10)),([2,2,0,1],(1,10))):
    m = len(factor)-1
    assert rem(g,factor,p) == [] and degrees(factor,p) == [m]
    torsion = rem([a*pow(J[0],-1,p) for a in J],factor,p)
    target = rem([0,-F[0]],factor,p)  # -F(0)/d times the square d^2.
    got = tuple(power(a,(p**m-1)//2,factor,p)
                for a in (torsion,target))
    assert got == ([want[0]],[want[1]])
    print("factor:",factor,"characters:",want)

assert add([49],mul([0,1],mul([1,1],[1,1]))) == [49,1,2,1]
assert (49+5*7+7**3)%49 == 35 and pow(5,3,7) == 6
