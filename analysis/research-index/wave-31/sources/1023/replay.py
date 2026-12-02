from hashlib import sha256
from math import gcd, isqrt

class Factor(Exception):
    pass

def inverses(xs,n):
    pref = [1]
    for a in xs:
        pref.append(pref[-1]*a%n)
    g = gcd(pref[-1],n)
    if g != 1:
        if g < n:
            raise Factor(g)
        for a in xs:
            h = gcd(n,a)
            if 1 < h < n:
                raise Factor(h)
        raise ValueError("zero interpolation denominator")
    u = pow(pref[-1],-1,n)
    out = [0]*len(xs)
    for j in range(len(xs)-1,-1,-1):
        out[j] = u*pref[j]%n
        u = u*xs[j]%n
    return out

def convolution(a,b,n):
    w = (2*n.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    def pack(v):
        return int.from_bytes(
            b"".join(x.to_bytes(w,"little") for x in v),"little"
        )
    z = (pack(a)*pack(b)).to_bytes((len(a)+len(b)-1)*w,"little")
    z = memoryview(z)
    return [int.from_bytes(z[i:i+w],"little")%n
            for i in range(0,len(z),w)]

def fast_product(n,a,L,B=None):
    assert n>1 and n%2 and L>=1
    if B is None:
        B = 1 << isqrt(L-1).bit_length()
    assert B>0 and (B&(B-1))==0 and L<=B*B and 2*B*B<n

    fac = [1]
    for u in inverses(list(range(1,B+1)),n):
        fac.append(fac[-1]*u%n)
    invB = pow(B,-1,n)

    def shift(v,s,count):
        d = len(v)-1
        ds = [(s-d+j)%n for j in range(d+count)]
        inv = inverses(ds,n)
        coeff = [(-y if (d-j)&1 else y)*fac[j]*fac[d-j]%n
                 for j,y in enumerate(v)]
        cor = convolution(coeff,inv,n)
        P = 1
        for a in ds[:d+1]:
            P = P*a%n
        out = []
        for j in range(count):
            out.append(P*cor[d+j]%n)
            if j+1<count:
                P = P*ds[d+j+1]*inv[j]%n
        return out

    v,d = [a%n,(a+B)%n],1
    while d<B:
        left = v+shift(v,d+1,d)
        right = shift(v,d*invB%n,2*d+1)
        v = [x*y%n for x,y in zip(left,right)]
        d *= 2

    q,r = divmod(L,B)
    result = 1
    for x in v[:q]:
        result = result*x%n
    for j in range(r):
        result = result*((a+q*B+j)%n)%n
    return result,B

def slow(n,a,L):
    p = 1
    for j in range(a,a+L):
        p = p*j%n
    return p

assert 2929 == 48**2+25**2
p,_ = fast_product(2929,28,10)
assert p == slow(2929,28,10) and gcd(2929,p) == 29
try:
    fast_product(707,28,50)
except Factor as e:
    assert e.args == (7,) and 707%49 == 21
else:
    raise AssertionError("the nonunit denominator must expose 7")

C,rem = divmod(
    3**540+5**270+7986363-3**113-5**200,441*39929
)
assert rem == 0 and C.bit_length() == 832
D = 5**180

for R,L0,B0,digest in (
    (256,7727,128,
     "3954559ef417465a13e33c5f993b027f5227895ec4ea1e23cfbfdc83a549ba25"),
    (4096,1978330,2048,
     "f1ec8f57e67fe61b2fa9d934e3dfe1602164b680aa2785c43a4bb0a5d8e986f7"),
):
    a,b = (2*C+D+R*R-1)//(D+R*R),2*C//D
    a1,b1 = (C+D+R*R-1)//(D+R*R),C//D
    assert a <= 2*a1 <= 2*b1 <= b
    assert isqrt(a-1)==isqrt(b) and isqrt(a1-1)==isqrt(b1)
    L = b-a+1
    p,B = fast_product(C,a,L)
    assert (L,B,gcd(C,p)) == (L0,B0,1)
    assert sha256(str(p).encode()).hexdigest() == digest
    if R == 256:
        assert p == slow(C,a,L)
    else:
        assert p == fast_product(C,a,L,B=4096)[0]
    print(R,L,B,1)

print("literal C UNKNOWN")
