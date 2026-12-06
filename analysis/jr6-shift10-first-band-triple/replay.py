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



def band(B,p,q,a):
    h=q**a
    check(p==2*h+1 and B<h<2*B and
          tuple(primes_to(q))[-1]==q and tuple(primes_to(p))[-1]==p
          and pow(15,(p-1)//2,p)==1, "first-band shape and primes")
    check(power(2*h,p)==ONE and power(2*h//q,p)!=ONE,
          "exact scalar order")
    return h


def append(a,m,b,n):
    check(gcd(m,n)==1,"independent CRT moduli")
    return a+m*((b-a)*pow(m,-1,n)%n),m*n


def K(q,s,m):
    d=s-18
    x,y=2,d
    for _ in range(q):
        x,y=y,(d*y-49*x)%m
    return (x-2*pow(7,q,m)*power(q,m)[0])%m


B=8000
M,k,count=native(B)
t,D=0,1
rows=((2,19079,9539,3711,3425),(6,22739,11369,488,627),
      (10,31139,15569,4770,14099))
for s,p,q,a,d in rows:
    band(B,p,q,1)
    check(power(2*q,p*p)!=ONE and power(2*p*q,p*p)==ONE,
          ("exact first lift",p))
    check(K(q,s,p)==0,"trace product")
    t,D=append(t,D,a*pow(k,-1,q)%q,q)
    t,D=append(t,D,0,p)
j=k*t
check((t,D)==(4262527220391264393418970,22809589271695729709509861)
      and M.bit_length()==22914 and count==1007, "literal common native return")
for s,p,q,a,d in rows:
    check(j%q==a and j%p==0 and residual(j,s,p*p)==p*d,
          ("one point and exact depth",s,p))
print("B=8000; common parameter and step:",t,D)
print("same full native return: depths (1,1,1), digits (3425,627,14099)")

# A higher-power candidate that passes the two shift-10 character conditions.
B,p,q=122,251,5
h=band(B,p,q,3)
k=2*lcm(*range(1,B+1))
check(all(pow(v%p,(p-1)//2,p)==1 for v in (-33,7)),
      "both shift-10 quadratic tests pass")
check(h//gcd(h,k)==5 and K(q,10,p)==171,"no scalar hit on native returns")
for a,d in ((15,129),(109,127)):
    j=p*(a*pow(p,-1,h)%h)
    check(j%25!=0 and residual(j,10,p*p)==d*p,"exact odd depth off-return")
print("B=122; p=251 passes quadratic gates but fails the native scalar gate")

# One prime genuinely available to either of two shifts, never to both at once.
B,p,q=600,2099,1049
band(B,p,q,1)
M,k,count=native(B)
for s,a,d in ((6,473,1834),(10,54,1150)):
    j=k*p*(a*pow(k*p,-1,q)%q)
    check(power(j,M)==ONE and residual(j,s,p*p)==d*p,
          ("individual depth-one on actual native modulus",s))
check(K(3,10,10**7)==10**7-166720 and 166720==2**6*5*521
      and 521 in primes_to(521), "complete shift-10 q=3 support")
print("B=600; p=2099 serves shift 6 and shift 10 on separate native returns")
