"""Small-cap odd-modulus capacity check for the literature memo."""
from math import prod
from collections import Counter

CAP=10**6
least=[0]*(CAP+1)
for p in range(3,1001,2):
    if not least[p]:
        for n in range(p*p,CAP+1,2*p):
            if not least[n]:
                least[n]=p
counts=Counter()
for n in range(1,CAP+1,2):
    rem=n
    sigmas=[]
    prime_powers=[]
    while rem>1:
        p=least[rem] or rem
        q=1
        while rem%p==0:
            rem//=p
            q*=p
        prime_powers.append((p,q))
        sigmas.append((q*p-1)//(p-1))
    divisor_sum=prod(sigmas)
    if divisor_sum<2*n:
        counts["union"]+=1
        continue
    phi=prod(q-q//p for p,q in prime_powers)
    if divisor_sum-n-sum(n//p for p,_ in prime_powers)<phi:
        counts["units"]+=1
        continue
    sizes=[((q-1)//(p-1),q-(q-1)//(p-1)) for p,q in prime_powers]
    kept=prod(r for _,r in sizes)
    assert n-kept-sum(s*(kept//r) for s,r in sizes)<kept
    counts["powers"]+=1
assert counts=={"union":498004,"units":1698,"powers":298}
print(dict(counts))
