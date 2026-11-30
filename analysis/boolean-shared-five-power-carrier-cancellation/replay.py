from math import lcm

def order(x,m):
    n,z = 1,x%m
    while z != 1:
        z = z*x % m
        n += 1
    return n

def ram_prime_power(p,a,h):
    return p**a * int(h%p**a==0) - p**(a-1) * int(h%p**(a-1)==0)

for b,a in ((11,2),(11,3),(77,3)):
    q = 5**a*b
    D = order(81,b)
    P = order(81,q)
    assert P == lcm(D,5**(a-1))
    orbit = [27*pow(81,i,q)%q for i in range(P)]
    energy = sum(
        ram_prime_power(5,a,x-y) *
        ram_prime_power(11,1,x-y) *
        (ram_prime_power(7,1,x-y) if b==77 else 1)
        for x in orbit for y in orbit
    )
    # 未除以 P^2 的精确本原 Fourier 能量。
    assert (energy==0) == (D%(5**(a-1))!=0)

    K = 2*P+3
    t = 3**(3+4*K)+5**7
    actual = []
    for i in range(K+2):
        s = 3**(3+4*i)+5**3
        if s<t and s%16==t%16 and i!=K:
            actual.append(i)
    assert actual == list(range(K))
    print(q,D,P,energy,len(actual))
