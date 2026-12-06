from itertools import product
rad=(-3,-11,53,15,-13,10,14)
primes=(-1,2,3,5,7,11,13,53)
def squareclass(r):
    parity=int(r<0); r=abs(r)
    for j,p in enumerate(primes[1:],1):
        while r%p==0:
            parity^=1<<j; r//=p
    assert r==1
    return parity
span=set()
for e in product((0,1),repeat=len(rad)):
    v=0
    for a,r in zip(e,rad):
        if a:v^=squareclass(r)
    span.add(v)
assert 1 not in span
J=20514
assert (J%106,J%297)==(56,21)
assert tuple((2*J+1)%p for p in (27,11,53))==(43%27,10,7)
assert 3 not in (7,-7%53) and (43-1)%9!=0 and (43-1)%3==0
print('All quadratic square classes and the forced 27/11/53 character separation agree.')
