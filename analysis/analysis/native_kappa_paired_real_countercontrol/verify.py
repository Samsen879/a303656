from math import gcd, lcm

def kappa(n):
    assert n > 0
    p = 2
    while p*p <= n:
        if n % p == 0 and p % 4 == 3:
            return False
        while n % p == 0:
            n //= p
        p += 1
    return n % 4 != 3

for r, expected in [
    (71, (390706, 391354, 44520479, 48902255)),
    (179, (82, 6562, 85080144491, 85233056075)),
]:
    H, M = 3**2, lcm(216,7)
    if r == 71:
        A,B,j,dc,d = 2*H,2*H,1,2,8
    else:
        A,B,j,dc,d = 4*H,8*H,2,4,0

    C,D = H-j,H+j
    s,t = H**2+5**d,H**2*3**dc+5**d
    period = lcm(54,C*D)
    k = next(k for k in range(1,period+1)
             if k%27 == 0 and k%2 == (r==71) and k%(C*D) == 1)
    ap = k*k+H*H+j*j
    am = ap+(-2*ap)%M
    np,nm = s+ap*ap+B*B,s+am*am+B*B
    assert (s,t,np,nm) == expected
    assert t-s == A*A+B*B and np%M == nm%M and np%216 == r
    assert (np-t,nm-t) == ((ap-A)*(ap+A),(am-A)*(am+A))
    assert kappa(np-s) and kappa(np-t) and kappa(nm-s)
    assert not kappa(nm-t)
    assert gcd(am-A,am+A) == 1 and (am-A)%4 == (am+A)%4 == 3

print('exact controls passed')
