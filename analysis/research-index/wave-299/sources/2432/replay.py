from math import isqrt

K = 22610
B, C = 3**92378, 3**K
A, S = (B-C)//2, (B+C)//2
V = isqrt(2*B*B+25)
Q = 169*A*S
rm = isqrt(169*(V*V-B*B))
lo = 5*rm//8+1
hi = lo+32*3**(K+1)-1
assert hi < rm
p, q = [isqrt(r*r+4*Q) for r in (lo,hi)]

def scan(s,t,a,b,m):
    l,h = (s+a)//2,(t+b)//2
    l += int(l*(l-s)<Q)
    assert (l-1)*(l-1-s)<Q<=l*(l-s)
    assert h*(h-t)<=Q<(h+1)*(h+1-t)
    trials = [m*j for j in range(-(-l//m),h//m+1)
              if j%3**(K-1) and j%13]
    assert all(Q%z for z in trials)
    return len(trials)

wide = lo,hi,p,q
neg = -hi,-lo,q,p
stride = 2*3**(K+1)
ranks = [scan(*wide,stride), scan(*neg,2197*stride),
         scan(*neg,stride), scan(*wide,2197*stride)]
assert ranks == [11,0,4,0]
print(ranks)

assert (B-C)%26==0 and (B-C)%338!=0 and S%13
# 26U = 169(a^2+d^2)+b^2+t^2 mod 3.
# Test each allocation of the two fixed K-valuations.
for i in range(K+1):
    for j in (0,1,K-1,K):
        n=(i==0)+(j==0)+(i==K)+(j==K)
        if n%3==1:
            assert 1<=i+j<=2*K-1 and i+j!=K
