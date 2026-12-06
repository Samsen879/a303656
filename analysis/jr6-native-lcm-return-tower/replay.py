from math import gcd, isqrt, lcm, prod

ONE = (1, 0)


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def power(j, m):
    def mul(a, b):
        x, y = a
        u, v = b
        return ((x*u + 15*y*v) % m, (x*v + y*u) % m)
    a, b = (4,1), ONE
    while j:
        if j & 1:
            b = mul(b,a)
        a, j = mul(a,a), j//2
    return b


def factor_support(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def exact(j, m):
    check(power(j,m) == ONE and
          all(power(j//p,m) != ONE for p in factor_support(j)),
          ("full matrix order", m, j))


def primes_to(B):
    marks = bytearray(b"\1")*(B+1)
    marks[:2] = b"\0\0"
    for p in range(2,isqrt(B)+1):
        if marks[p]:
            marks[p*p::p] = bytes((B-p*p)//p+1)
    return [p for p in range(2,B+1) if marks[p]]


def base_order(p):
    if p==3:
        return 3
    if p==5:
        return 10
    t = p-1 if pow(15,(p-1)//2,p) == 1 else p+1
    for q in list(factor_support(t)):
        while t % q == 0 and power(t//q,p) == ONE:
            t //= q
    return t


def native(B):
    check(B>=8 and B%2==0, "even B at least 8")
    local_moduli, local_orders, lcm_factors = [], [], []
    for p in primes_to(B):
        a, Q = 0, 1
        while Q*p <= B:
            a, Q = a+1, Q*p
        lcm_factors.append(Q)
        if p == 2:
            modulus, t = 2**(a+3), 2**(a+1)
        else:
            t0 = base_order(p)
            wp, stop = 1, p*p
            while power(t0,stop) == ONE:
                wp, stop = wp+1, stop*p
            t1 = t0
            b = 0
            while t1%p == 0:
                b, t1 = b+1, t1//p
            check(a>=b, ("allowed exponent",p))
            modulus, t = p**(wp+a-b), t0*p**(a-b)
        exact(t,modulus)
        local_moduli.append(modulus)
        local_orders.append(t)
    k = lcm(*local_orders)
    check(k == 2*prod(lcm_factors), "exact native lcm")
    return prod(local_moduli),k,len(local_orders)


def residual(j,s,m):
    x,y = power(j,m)
    return (70*(x+3*y)**2+4-s)%m


M,k,count = native(122)
check(power(k,M)==ONE, "literal small native modulus")
p=479
d=lcm(k,p)
j=d*(10*pow(d,-1,239)%239)
check(power(j,M)==ONE and j % p == 0 and residual(j,6,p*p)==221*p,
      "actual full return, depth one above 2B-1")
check(243<p<487 and p==2*239+1 and pow(15,(p-1)//2,p)==1,
      "first-range shape")
check(power(k,211)==ONE and residual(j,2,211)==72,
      "211 blocked without being a prime factor of M")
check(gcd(M,211)==1 and residual(j,2,27)==18, "3-depth two")
print("B=122: native modulus bits, full order bits:",M.bit_length(),k.bit_length())
print("one return: v_479(n-6)=1 and v_3(n-2)=2; 211 is absent")

M,k,count=native(100000)
check(count==9592 and M%(11**2)==0 and M%27==0, "large native fixture")
print("B=100000: native modulus bits, full order bits, prime bases:",
      M.bit_length(),k.bit_length(),count)
print("all local full orders verified; all Hall clocks lie below B")
