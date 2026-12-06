from collections import Counter
from math import gcd, isqrt


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def is_prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def legendre(a, p):
    v = pow(a % p, (p-1)//2, p)
    return -1 if v == p-1 else v


def mul(a, b, p):
    x,y = a
    u,v = b
    return (x*u+15*y*v) % p, (x*v+y*u) % p


def power(a, n, p):
    b = (1,0)
    while n:
        if n & 1:
            b = mul(b,a,p)
        a = mul(a,a,p)
        n >>= 1
    return b


def lam(n, p):
    return power((4,1),n,p)


def residual(shift, j, modulus):
    x,y = lam(j,modulus)
    return (70*(x+3*y)**2+4-shift) % modulus


def exact_order(M, k, primes):
    check(lam(k,M) == (1,0), "matrix return")
    rem = k
    for q in primes:
        check(is_prime(q) and rem % q == 0, "order factor")
        check(lam(k//q,M) != (1,0), "order minimality")
        while rem % q == 0:
            rem //= q
    check(rem == 1, "all order factors supplied")


def crt(rows):
    a,d = 0,1
    for e,h in rows:
        g = gcd(d,h)
        check((e-a) % g == 0, "compatible CRT")
        q = h//g
        digit = ((e-a)//g * pow(d//g,-1,q)) % q if q != 1 else 0
        a,d = a+d*digit,d*q
    return a,d


def frobenius_table():
    # Exhaust residue classes under reciprocity, without a prime scan.
    classes = Counter()
    for a in range(4620):
        if a % 4 != 3 or gcd(a,4620) != 1:
            continue
        x3,x5,x7,x11 = (-legendre(a,3),legendre(a,5),
                         -legendre(a,7),-legendre(a,11))
        eps = x3*x5
        if eps != -x3*x11 or eps != x7:
            continue
        N = a-eps
        check(N % 7 and N % 15, "forbidden torsion")
        if N % 33 == 0:
            check(eps == x5 == -1, "33 is nonsplit")
        classes[eps,N%3==0,N%5==0,N%11==0] += 1
    check(sum(classes.values()) == 120 and classes[-1,True,False,True] == 6,
          "complete surviving character table")
    print("4620 residue table: 120 passing classes, 6 with 33|N, all nonsplit")


def native_controls():
    p = 1187
    check(is_prime(p) and p%4 == 3, "1187 inert")
    check([legendre(x,p) for x in (15,-33,7,5)] == [-1]*4,
          "actual nonsplit Frobenius")
    r = 124
    check((r*r+55) % p == 0, "chosen split ideal")
    beta = -4*pow(7,-1,p)%p, r*pow(35,-1,p)%p
    beta_inverse = beta[0], -beta[1]%p
    check(lam(43,p) == beta and lam(551,p) == beta_inverse, "marked addresses")
    exact_order(p,297,(3,11))
    check((297//gcd(42,297),297//gcd(550,297)) == (99,27),
          "primitive marked orders")
    check(p+1 == 4*3*99, "attained minimum")
    check(4*9*99-1 == 7*509 and 2*4*9*99-1 == 7127, "adjoined lower bound")

    for q,e,h,factors in ((29,2,870,(2,3,5,29)),(47,2,2256,(2,3,47)),
                          (2,4,4,(2,)),(3,2,3,(3,))):
        exact_order(q**e,h,factors)
        check(lam(h,q**(e+1)) != (1,0), "nontrivial next lift")

    check(residual(10,327612,p*p) == 236*p and lam(297*p,p*p) == (1,0),
          "actual 1187 depth-one lift")
    locks = [(56,106),(0,211),(48645,48921),(0,97843)]
    check(48921 == 3*23*709 and 48645 == 3*23*705, "clock factorization")
    for q,e in ((53,56),(709,48645)):
        check(e%q and (e+1)%q, "both addresses units at phase clock")

    for a,b,c,d in ((11,2,2,0),(11,2,2,1),(20,4,3,3)):
        M = 2**a*29**b*47**c*27**d
        k = 2**max(4,a-2)*3**max(1,3*d-1)*5*29**(b-1)*47**(c-1)
        exact_order(M,k,(2,3,5,29,47))
        rows = [(0,k),*locks]
        if d == 0:
            rows.extend(((21,297),(0,p)))
        j,_ = crt(rows)
        check(lam(j,M) == (1,0), "common full matrix return")
        for shift,prime,unit in ((2,211,92),(6,97843,47538)):
            check(is_prime(prime) and prime%4 == 3, "old inert witness")
            check(residual(shift,j,prime**2) == unit*prime, "old depth-one lock")
        if d == 0:
            check(j == 19957768089026388943065600 and
                  residual(10,j,p*p) == 236*p, "actual common 1187 witness")
        else:
            check(all(x % gcd(k,297) for x in (21,275)), "both 1187 roots lost")
    print("99 bound attained at p=1187, with all three actual depths one")
    print("adjoined 27: label-99 lower bound 7127 and both 1187 phases excluded")


def nontransfer():
    p = 12774719
    check(is_prime(p) and p%4==3, "old adverse inert prime")
    s,t = 5088135,4301754
    check((s*s-15)%p == (t*t+33)%p == 0, "split field fixture")
    x = 4+s
    be = (-4+t)*pow(7,-1,p)%p
    eta = be*pow(x,-1,p)%p
    check(eta==551808 and pow(eta,17,p)==1, "primitive mark order 17")
    check([legendre(z,p) for z in (15,-33,7,105)] == [1]*4 and
          (p-1)%7 and (p-1)%15, "Frobenius filters pass")
    check(pow(x,375727,p)==1 and 375727%17, "order 17 absent from orbit")
    print("12774719: primitive order 17 passes characters but misses the orbit")


if __name__ == "__main__":
    frobenius_table()
    native_controls()
    nontransfer()
