from fractions import Fraction as F
from math import isqrt

X, z, y = 100000, 17, 173
T = isqrt(isqrt(X**3))
ps = [p for p in range(z+1,y+1) if p%4 == 1
      and all(p%d for d in range(2,isqrt(p)+1))]

def products(N, primes):
    out = {1:()}
    def add(P, j, fs):
        for k in range(j,len(primes)):
            p = primes[k]
            Q = P*p
            if Q>N:
                break
            out[Q] = fs+(p,)
            add(Q,k,fs+(p,))
    add(1,0,())
    return out

allp = products(T*y,ps)
stop = {P for P,fs in allp.items() if T<P and P//fs[0]<=T}
by_min = {}
for i,p in enumerate(ps):
    rest = products(T,ps[i:])
    shell = {Q for Q in rest if p*Q>T}
    by_min.update({p*Q:p for Q in shell})
    if p == 37:
        for q in ps[i:]:
            direct = sum(F(rest[Q].count(q),Q) for Q in shell)
            switched, qj = F(0), q
            while qj<=T:
                switched += sum(F(1,N*qj) for N in rest
                                if T<p*N*qj and N*qj<=T)
                qj *= q
            assert direct == switched

assert set(by_min)==stop
assert all(allp[P][0]==p for P,p in by_min.items())
wide = {P for P in allp if P>T}
S,W = sum(F(1,P) for P in stop),sum(F(1,P) for P in wide)
print(T,len(stop),len(wide),int(1000*S/W))

P,k = 37**3,2
assert P in stop
for h in (6,18):
    n = P*k-h
    assert (X+h)//P < k <= (2*X+h)//P
    witness = next(((a,isqrt(n-a*a)) for a in range(isqrt(n)+1)
                    if isqrt(n-a*a)**2==n-a*a),None)
    print(h,n,witness)

