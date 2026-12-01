from math import gcd, isqrt

P = 39929
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*P)
assert rem == 0 and C.bit_length() == 832

def sat(n,k):
    return gcd(n,pow(k,n.bit_length(),n))

def packet(n,X,Z=1):
    assert X and Z>0 and gcd(X,Z)==gcd(P,n)==1
    T = P*n
    g = gcd(n,X)
    J = gcd(g,n//g)
    G = gcd(X*X,T)
    U,V = X*X//G,T*Z*Z//G
    L = gcd(n,U*V)
    assert n == J*J*L
    H = J//sat(J,L)
    B = sat(L,U)
    assert gcd(B,L//B)==1 and X%(J*B)==0
    assert sat(n,U)*sat(n,V)*H*H == n
    return J,L,H,B,U,V

def jacobi(a,n):
    a,k = a%n,1
    while a:
        while a%2==0:
            a //= 2
            if n%8 in (3,5):
                k = -k
        a,n = n,a
        if a%4==n%4==3:
            k = -k
        a %= n
    return k if n==1 else 0

def word(n):
    v = jacobi(n,3)*jacobi(n,P)
    return v*jacobi(n,1327),v*jacobi(n,2287)

def min_block(blocks,target):
    if target==(1,1):
        return 1
    best = {}
    for b in blocks:
        w = word(b)
        best[w] = min(b,best.get(w,b))
    w1,w2 = [w for w in ((-1,1),(1,-1),(-1,-1)) if w!=target]
    choices = [best[target]] if target in best else []
    if w1 in best and w2 in best:
        choices.append(best[w1]*best[w2])
    return min(choices) if choices else None

assert word(C)==(-1,-1)
assert packet(C,C)[:4] == (1,C,1,C)
assert packet(C,1)[:4] == (1,C,1,1)
assert isqrt(C)**2 != C

p,q,r = 37,61,7
n = p**3*q**3*r*r
J,L = p*q*r,p*q
assert (word(p),word(q)) == ((1,-1),(-1,1))
B = min_block((p,q),(-1,-1))
assert B == L
X = J*B
assert (J,L,X) == (15799,2257,35658343)
assert packet(n,X)[:4] == (J,L,r,L)
assert packet(n,J)[:4] == (J,L,r,1)
assert packet(n,J*p)[:4] == (J,L,r,p)

T = P*n
a = isqrt(T)
assert gcd(a,n)==1
_,_,H,_,U,V = packet(n,X)
root = next(t for t in range(L) if (t*t+1)%L==0)
Y0 = root*a*(U+2*V)%L
assert (Y0*Y0-(T-a*a)*(U-V)*(U-4*V))%L==0
S = sat(n,L)
for _ in range(n.bit_length().bit_length()):
    root = (root-(root*root+1)*pow(2*root,-1,S))%S
assert (root*root+1)%S==0

def ggcd(z,w):
    while w!=(0,0):
        x,y = z
        a,b = w
        N = a*a+b*b
        r = (2*(x*a+y*b)+N)//(2*N)
        s = (2*(y*a-x*b)+N)//(2*N)
        z,w = w,(x-r*a+s*b,y-r*b-s*a)
    return z

x,y = (H*t for t in ggcd((S,0),(root,1)))
assert x*x+y*y==n and gcd(x,y)==7
assert packet(245,7)[:4] == (7,5,7,1)
print("PASS",n,J,L,H,B,X,(x,y))
# PASS 563366161057 15799 2257 7 2257 35658343 (-635159, -399924)
