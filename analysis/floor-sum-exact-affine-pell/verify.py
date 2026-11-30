from math import gcd, isqrt

def fs(n,m,a,b):
    out = 0
    while True:
        q,a = divmod(a,m)
        out += q*n*(n-1)//2
        q,b = divmod(b,m)
        out += q*n
        y = a*n+b
        if y < m:
            return out
        n,b = divmod(y,m)
        a,m = m,a

def count(s,L,U):
    D = s*s+1
    assert s>=2 and 1<=L<=U and 8*U<=D*L
    Q = 1 << (64*D*s*U*U-1).bit_length()
    a = isqrt(D*Q*Q)
    lo = s*Q*Q//(a+1)
    hi = (s*Q*Q+a-1)//a
    h = 2*D*s*L
    pad = (Q+h-1)//h
    n = U-L+1
    return fs(n,Q,a+1,(a+1)*L+hi+pad)-fs(n,Q,a,a*L+lo)

def counts(s,K):
    stride = ((s*s+1)//8).bit_length()-1
    return [count(s,1<<e,min(K,(1<<(e+stride))-1))
            for e in range(0,K.bit_length(),stride)]

def pell(s,J):
    D = s*s+1
    x,y = s,1
    a,b = 8*s**4+8*s*s+1,8*s**3+4*s   # epsilon^4
    assert a*a-D*b*b==1
    out = []
    for _ in range(J):
        x,y = a*x+D*b*y,b*x+a*y
        k,r = divmod(x-s,D)
        assert r==0 and y*y==D*k*k+2*s*k+1
        out.append((k,y))
    return out

for s in range(4,10):
    vals = [(s*s+1)*k*k+2*s*k+1 for k in range(1,301)]
    assert sum(counts(s,300))==sum(isqrt(v)**2==v for v in vals)

s = (1<<256)+221
ref = pell(s,8)
K = ref[-1][0]
assert ref[0][0]==4*s*(4*s*s+1)
assert sum(counts(s,ref[0][0]-1))==0
got = counts(s,K)
assert got==[0,1]*8

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0
assert tuple(gcd(C,n) for n in (9**270+5**270,5**70-1,3**427-1))==(1,1,1)
print(K.bit_length(),got)

