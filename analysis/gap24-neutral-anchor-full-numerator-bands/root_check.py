"""Independent exact neutral lift projection, inclusion-exclusion and powers."""
from fractions import Fraction as F
from math import gcd
for Q,d in ((169,13),(220,20),(249,3)):
    n=Q//d
    for q in (29,37,41):
        if gcd(q,Q)!=1:
            continue
        for t in (-93,0,78):
            for z0 in (0,1,17,Q-1):
                for k in (-59,-7,1,8,73):
                    phases={F(k*(z0+j*Q-t),Q)%1 for j in range(q)}
                    assert phases=={F(k*(z0-t),Q)%1}
        for a,b in ((1,112),(29,200),(55,55),(1,914)):
            num=lambda f: b//f-(a-1)//f
            neutral=[h for h in range(a,b+1) if h%q==0 and h%n!=0]
            other=[h for h in range(a,b+1) if h%q!=0 and h%n!=0]
            assert len(neutral)==num(q)-num(q*n)
            assert len(other)==num(1)-num(q)-num(n)+num(q*n)
            assert neutral==[q*k for k in range(-(-a//q),b//q+1) if k%n]
assert (F(7,30)+F(1,6))*F(2,3)-F(1,6)==F(1,10)
assert F(1,2)+F(1,10)==F(3,5)
assert F(2,3)+F(3,5)==F(19,15)
assert F(19,15)+F(1,15)==F(4,3)
assert F(7,6)+F(1,87)<F(19,15)
print('PASS: exact private-lift collapse, reduced neutral gcd mask, and row/packet exponents')
