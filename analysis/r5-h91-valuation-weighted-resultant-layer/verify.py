from math import gcd

def admissible(r, chi):
    e2 = 1 if r % 8 in (1, 7) else -1
    e5 = 1 if r % 5 in (1, 4) else -1
    return (gcd(r, 440) == 1 and r % 4 == 3
            and r % 11 in (1, 3, 4, 5, 9) and e2*e5 == chi)

assert [sum(admissible(r,c) for r in range(440))
        for c in (-1,1)] == [20,20]

def norm_cheb(a,b,k):
    # Norm of T_k(X)-1 in Z[X]/(X^2+aX+b).
    u,v,x,y = 1,0,0,1
    for _ in range(k):
        u,v,x,y = x,y,-2*b*y-u,2*(x-a*y)-v
    u -= 1
    return u*u-a*u*v+b*v*v

R = norm_cheb(178,12321,394)*norm_cheb(-24642,7041,197)
assert abs(R).bit_length() == 9209
assert all(R % p**2 == 0 and R % p**3 != 0 for p in (3547,13003))

assert pow(197,4,440)==1
counts = [
    sum(admissible(c+k*pow(197,a,440),c)
        for c in (-1,1) for k in range(1,1577))
    for a in range(1,5)
]
assert counts == [145,144,143,144]
assert abs(R) < (197**12-1)**(2*(197-max(counts)))
print("PASS")
