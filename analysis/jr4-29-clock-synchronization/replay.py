from math import gcd, isqrt, lcm, prod

ONE = (1, 0)
BASE = (4, 1)


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def power(j, m=0):
    def mul(a, b):
        x, y = a
        u, v = b
        pair = (x*u+15*y*v, x*v+y*u)
        return tuple(z % m for z in pair) if m else pair
    a, b = BASE, ONE
    while j:
        if j & 1:
            b = mul(b, a)
        a, j = mul(a, a), j//2
    return b


def f(j, s, m):
    x, y = power(j, m)
    return (70*(x+3*y)**2+4-s) % m


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def factors(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def exact_order(modulus, candidate):
    check(power(candidate, modulus) == ONE and
          all(power(candidate//d, modulus) != ONE for d in factors(candidate)),
          ("order", modulus, candidate))


def order(p):
    t = p-1 if pow(15,(p-1)//2,p) == 1 else p+1
    check(power(t,p) == ONE, ("initial torus bound", p))
    for d in list(factors(t)):
        while t % d == 0 and power(t//d,p) == ONE:
            t //= d
    exact_order(p,t)
    return t


def crt(address, n, b, m):
    g = gcd(n,m)
    check((b-address) % g == 0, ("CRT", address, n, b, m))
    q = m//g
    t = 0 if q == 1 else ((b-address)//g)*pow(n//g,-1,q) % q
    return address+n*t,lcm(n,m)


def K(m):
    c, d = 2, -8
    for _ in range(m):
        c,d = d,-8*d-49*c
    return c-2*7**m*power(m)[0]


def roots(s,p,h,a,b):
    check(0 <= a < h and 0 <= b < h and a != b, ("root indices", p))
    check(f(a,s,p) == f(b,s,p) == 0 and power(2*a+1,p) != power(2*b+1,p),
          ("root evaluations", p))


def zero_digit(s,p,h,a):
    j,D = crt(a,h,0,p)
    check(0 <= j < D and (j % h,j % p) == (a,0), ("address", p))
    v=f(j,s,p*p)
    check(v % p == 0, ("mod p lift", p))
    return v//p


for n in (2,4,6,8,12,58,100,256):
    exact_order(2 if n==2 else power(n//2)[1],n)
M=power(29)[1]
j,D=0,58
for a,h in ((56,106),(10,239),(0,211),(0,479)):
    j,D=crt(j,D,a,h)
check((j,D)==(64962706164,74253979334) and power(j,M)==power(D,M)==ONE,
      "actual even-order joint control")
check(f(j,2,211**2)==92*211 and f(j,6,479**2)==221*479,
      "both old primes on one return")
print("exact real order 58; nonvacuous old pair:", M,j,D)

check(prime(211) and prime(479), "old primes")
for s,p,h,a,b,units in ((2,211,106,49,56,(178,92)),(6,479,239,10,228,(221,7))):
    t=order(p)
    check(h==t//gcd(t,2), ("old scalar period",p))
    roots(s,p,h,a,b)
    check(tuple(zero_digit(s,p,h,j) for j in (a,b))==units, ("old units",p))
    check(power(2*p*h,p*p)==ONE, ("old full lift period",p))

large=703716433777391
fs=(2,5,11,47,83,239,6861691)
check(prod(fs)==large-1 and all(prime(p) for p in fs), "Lucas factorization")
check(pow(11,large-1,large)==1 and
      all(gcd(pow(11,(large-1)//p,large)-1,large)==1 for p in fs),
      "Lucas primality")
rows=(
    (2543,2544,816,455,106, (74,31), 1277),
    (72503,72504,8892,27359,106, (94,11), 34899),
    (large,31987110626245,21949314404620,10037796221624,239,(44,194),565652571437399),
)
for p,t,a,b,c,expected,d in rows:
    check(p%4==3 and (p==large or prime(p)), ("inert prime",p))
    exact_order(p,t)
    h=t//gcd(t,2)
    roots(10,p,h,a,b)
    check((a%c,b%c)==expected, ("projected roots",p))
    q=53 if c==106 else 239
    check(h%q==0 and gcd(h//q,q)==1 and a%(h//q)==0 and a%q and b%q,
          ("exact solo zero-return criterion",p))
    check(set(expected).isdisjoint({49,56} if c==106 else {10,228}),
          ("global conflict",p))
    check(zero_digit(10,p,h,a)==d!=0,("exact solo depth one",p))
    check(power(2*p*h,p*p)==ONE, ("full lift period",p))
print("three exact solo tools; all-index 211 or 479 conflicts: PASS")

small29=(233,523,7481,18269,15228307,140881361,147305443,267143011)
check(all(prime(p) for p in (59,)+small29) and
      -K(29)==2**6*59**2*prod(small29), "complete K29 factorization")
k29_h=[]
for p in (59,)+small29:
    if p%4==3:
        t=order(p)
        h=t//gcd(t,2)
        check(h%29==0 and h%29**2!=0 and h%53 and h%239,
              ("actual quotient for K29 prime",p))
        k29_h.append(h)
x=91529793312084451703427484077448360019
y=177673564617887335802561900173453174956
check(gcd(x,y)==1 and prime(409477) and 409477%4==1 and
      -K(53)==64*2543*72503*409477*(x*x+y*y), "primitive K53 cofactor")
check(K(239)%large==0 and pow(105,119,239)==238 and K(1)==-64,
      "one K239 divisor; exceptional 239 itself cannot hit")
print("complete m=29 exclusion and complete locked m=53 exclusion:",k29_h)

p=971
h=97
roots(10,p,h,26,70)
j,D=crt(968,p*p,26,h)
j1,D1=crt(968,p*p,70,h)
check((j,j1)==(26400516,67885520) and D==D1, "971 literal indices")
check(f(j,10,p**3)==772*p*p and f(j1,10,p*p)==463*p and
      power(2*D,p**3)==ONE, "971 frozen even depth and other odd root")
j3=88375562
check(j3%p==968 and j3%h==26 and f(j3,10,p**4)==632*p**3,
      "971 depth three when only one p is locked")
print("971 frozen depth two and exact depth three at lower lock: PASS")
