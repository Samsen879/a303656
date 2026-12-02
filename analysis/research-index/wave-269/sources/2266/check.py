from math import gcd, isqrt
from base64 import b85decode
from hashlib import sha256
from pathlib import Path
from zlib import decompress

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
T = 39929*C

# Frozen support fixtures. L is d/w.
A = 8889196491761195113529488478252918622782631953533422731719387754749906069142460017591552914658111355451579279763409096647
L = 61217729676458047208115399548427891231566399296381932301156714459453715639013689842384908448396440158694096267146373486891776574107274304534118937051455893664654923190903293
N = 83715578908991962210978219368422842470960506246892183340211891239827215592889695959236850888301735528781146517984929119
B, rem = divmod(L*L-4*T, 10665)
assert rem == 0 and (A.bit_length(), B.bit_length()) == (402,1135)

p, r, u = 11265730327297, 3539, 435350268697
q, rem_a = divmod(A,p)
R, rem_b = divmod(B,r*u)
assert rem_a == rem_b == 0
assert (q.bit_length(),R.bit_length()) == (359,1085)
assert gcd(3*5*79*A*B,C) == 1

H = 66689722406635564919
J = 26803213782076803194751774727367011363822409182355511811938834203575808894963
leaf = 453215838933130453

proven = set()
for n in (2,3,5,11,61,79,557,r,12591767,202277,35747051,422215957,4889639899):
    assert all(n%i for i in range(2,isqrt(n)+1))
    proven.add(n)

def certify(n, factors):
    F = 1
    for ell in factors:
        assert ell in proven and (n-1)%ell == 0
        k = n-1
        while k%ell == 0:
            k //= ell
            F *= ell
        assert any(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//ell,n)-1,n)==1
                   for a in range(2,64))
    assert (n-1)%F == 0 and F**3 > n
    c2,c1 = divmod((n-1)//F,F)
    delta = c1*c1-4*c2
    assert F*F > n or delta < 0 or isqrt(delta)**2 != delta
    proven.add(n)

certify(p,[4889639899])
certify(u,[557,202277])
certify(H,[2,11,12591767])
certify(822433618208387,[422215957])
certify(J,[2,822433618208387,H])
certify(q,[J])
certify(921170404335631,[35747051])
certify(leaf,[921170404335631])

def root(a,n):
    a %= n
    assert a and pow(a,(n-1)//2,n)==1
    e = ((n-1)&-(n-1)).bit_length()-1
    odd = (n-1)>>e
    z = next(z for z in range(2,256) if pow(z,(n-1)//2,n)==n-1)
    c,x,t = pow(z,odd,n),pow(a,(odd+1)//2,n),pow(a,odd,n)
    while t != 1:
        w = t
        for i in range(1,e):
            w = w*w%n
            if w == 1:
                break
        else:
            raise ValueError("Invalid square-root data")
        b = pow(c,1<<(e-i-1),n)
        c,x,t,e = b*b%n,x*b%n,t*b*b%n,i
    assert x*x%n == a
    return x

def curve(n,j,d):
    if j == 0:
        return 0,d
    if j == 1728:
        return d,0
    k = j*pow(1728-j,-1,n)%n
    return 3*k*d*d%n,2*k*d**3%n

def mul(k,P,a,n):
    def add(P,Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y = P
        u,v = Q
        if x == u:
            if (y+v)%n == 0:
                return None
            assert y == v
            h = (3*x*x+a)*pow(2*y,-1,n)%n
        else:
            h = (v-y)*pow(u-x,-1,n)%n
        r = (h*h-x-u)%n
        return r,(h*(x-r)-y)%n
    O = None
    for bit in bin(k)[2:]:
        O = add(O,O)
        if bit == "1":
            O = add(O,P)
    return O

def integers(data):
    value = shift = 0
    for b in data:
        value |= (b&127)<<shift
        if b < 128:
            yield -(value//2+1) if value&1 else value//2
            value = shift = 0
        else:
            shift += 7
    assert shift == 0

payload = Path(__file__).with_name("B_ecpp.b85").read_bytes()
data = decompress(b85decode(b"".join(payload.split())))
assert sha256(data).hexdigest() == (
    "e39c95916e83b2622749d90b77c850d348ce8b710fc1abbd3a137d8bf19da62e"
)
values = list(integers(data))
assert len(values) == 43*5
n = R
for i in range(0,len(values),5):
    t,s,j,d,x = values[i:i+5]
    assert t*t < 4*n and s > 0
    ell,rem = divmod(n+1-t,s)
    assert rem == 0 and (isqrt(isqrt(n))+2)**2 < ell < n
    a,b = curve(n,j,d)
    assert gcd(4*a**3+27*b*b,n) == 1
    y = root(x**3+a*x+b,n)
    P = mul(s,(x,y),a,n)
    assert P is not None and mul(ell,P,a,n) is None
    n = ell
assert n == leaf and n in proven

def jacobi(a,n):
    a,k = a%n,1
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                k = -k
        a,n = n,a
        if a%4 == n%4 == 3:
            k = -k
        a %= n
    return k if n == 1 else 0

assert [[jacobi(t,l) for t in (T,-6)] for l in (p,q)] == [[-1,1],[1,-1]]
support = (3,5,79,p,q,r,u,R)
assert [(jacobi(l,61),jacobi(l,N)) for l in support] == [
    (1,1),(1,1),(-1,-1),(-1,-1),(-1,-1),(1,1),(1,1),(1,1)
]
print("PASS: complete prime support and all eight character products +1")
