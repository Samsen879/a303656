from math import isqrt

X,R,p = 442368,432,5881
lo,hi = X//4,X//2
N,T = hi-lo,(hi-lo)//R
assert N == R*T and X**2 < p**3 and p**4 <= X**3 and p%4 == 1

def prime(n):
    return all(n%d for d in range(2,isqrt(n)+1))

assert prime(p)
s,t,a = 32,368,4
assert (a-s)%16 == (a-t)%16 == 4
r = ((a-t)//4)%108

b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1
target = [int(b[u] and u%4==1 and u%3==2) for u in range(lo+1,hi+1)]
source = [int(u%108==r and u%p==0 and b[u//p]) for u in range(lo+1,hi+1)]

P = next(k*N+1 for k in range(1,100) if prime(k*N+1))
root = next(w for a in range(2,100)
            if (w:=pow(a,(P-1)//N,P))!=1
            and pow(w,N//2,P)!=1 and pow(w,N//3,P)!=1)

def poly(seq,z):
    ans = 0
    for a in reversed(seq):
        ans = (ans*z+a)%P
    return ans

for raw in (source,target):
    e,prefix = [0]*N,[]
    for v in range(R):
        f = raw[v::R]
        total,run,S = sum(f),0,[]
        for n,fn in enumerate(f):
            e[v+R*n] = T*fn-total
            run += e[v+R*n]
            S.append(run)
        assert run == 0
        prefix.append(S)
    values = []
    for k,j in ((0,1),(17,2),(R//2,-1)):
        z = pow(root,-(k*T+j),P)
        w = pow(z,R,P)
        recon = (1-w)*poly([poly(S,w) for S in prefix],z)%P
        assert recon == poly(e,z) == T*poly(raw,z)%P
        values.append(recon)
    print(sum(raw),sum(v*v for v in e),values)
print(N,R,T,P,root)
