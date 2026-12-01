from fractions import Fraction as F
from math import ceil, gcd, isqrt, lcm, prod

Z, R = 19*2**61, 2**90
lo = sum(F(1,j*2**j) for j in range(1,81))
hi = lo + F(1,81*2**80)
scale = 148619*10**18
beta = F(5,4)-F(502294012804831,768000000000000)
far = ceil(scale*(F(12,isqrt(isqrt(R**3)))+(3+37/(90*lo))/R))
p_term = ceil(scale*F(3,Z))
assert (far,p_term)==(8546,10177)

def cap(h):
    n = 89//h
    eta = (F(n,2)+F(n+1,2)*(1+160*hi))/2**h
    return ceil(beta*(eta*529544394+18+p_term+far))

assert [cap(h) for h in (13,14,15,16)] == [
    15215370,7613270,3268525,1639847]
assert 18383810-cap(14)==10770540

ks = [7,11,13,17,19,23,29,31,37,41,43,47,53]
K = prod(ks)
p,r = 98*K+1,336*K+1
assert (p,r)==(106457917692154146119,364998574944528500977)
for P,w,fs in ((p,7,ks+[2,7,7]),(r,5,ks+[2,2,2,2,3,7])):
    assert all(i>=2 and all(i%d for d in range(2,isqrt(i)+1)) for i in fs)
    assert prod(fs)==P-1 and Z<P<R and gcd(P,2*3*5*17)==1
    assert pow(w,P-1,P)==1
    assert all(gcd(pow(w,(P-1)//i,P)-1,P)==1 for i in fs)
    orders = (49*K,49*K) if P==p else (21*K,336*K)
    for b,k in zip((3,5),orders):
        assert pow(b,k,P)==1 and k>10**14
        assert all(pow(b,k//i,P)!=1 for i in set(fs) if k%i==0)
assert gcd(lcm(49*K,49*K),lcm(21*K,336*K))==7*K
assert 7*7*lcm(7,7)==343 and 3*48*lcm(3,48)==6912
