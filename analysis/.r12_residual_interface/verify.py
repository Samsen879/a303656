from math import isqrt
from replay import decide

def factor(n):
    out = []
    for p in range(2,isqrt(n)+1):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p,e))
    if n > 1:
        out.append((n,1))
    return out

count = dict(CONIC=0, NO=0)
for D in (21,555):
    for H in (1+2*D, 5+2*D, 1+4*D):
        for N in range(1,1000,2):
            from math import gcd
            if N >= H*H or gcd(N,2*D) != 1:
                continue
            fac = factor(N)
            rows = []
            for g in range(1,isqrt(N)+1):
                if N % (g*g):
                    continue
                q = N // (g*g)
                T = []
                for p,_ in fac:
                    q1 = 1
                    while q % p == 0:
                        q //= p
                        q1 *= p
                    if q1 > 1:
                        r = next((r for r in range(q1) if (r*r+D)%q1==0), None)
                        if r is None:
                            break
                        T.append((q1,r))
                else:
                    assert q==1
                    rows.append((g,T))
            out, value = decide(D,H,N,rows,fac)
            possible = False
            for x in range(-isqrt(N),isqrt(N)+1):
                if (H-x)%(2*D):
                    continue
                j2, rem = divmod(N-x*x,4*D)
                if not rem and isqrt(j2)**2==j2:
                    possible = True
                    break
            assert out==("CONIC" if possible else "NO"), (D,H,N,out,value)
            count[out] += 1
assert min(count.values())>0
assert decide(21,43,1)[0]=="UNKNOWN"
assert decide(21,43,1,[(1,[])],[],budget=0)[0]=="UNKNOWN"
print(count)
