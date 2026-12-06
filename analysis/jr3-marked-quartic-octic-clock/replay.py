from math import gcd, isqrt


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))


def v2(a):
    return (a & -a).bit_length() - 1


def mul(a, b, p):
    x,y = a
    v,w = b
    return (x*v+15*y*w) % p, (x*w+y*v) % p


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


def inverse(a, p):
    return a[0], -a[1]%p


def trace(a, p):
    return 2*a[0]%p


def residual(s, j, modulus):
    x,y = lam(j,modulus)
    return (70*(x+3*y)**2+4-s) % modulus


def radicals(B, p, c, w):
    if B % p == 2:
        return True
    if B % p == p-2:
        return c < w
    for _ in range(c):
        a = (B+2)%p
        root = pow(a,(p+1)//4,p)
        if root*root%p != a:
            return False
        B = root
    return True


def cyclic_test():
    for w in range(1,7):
        N = 2**w
        for u in range(N):
            t = v2(u) if u else w
            for d in range(w+1):
                D = 2**d
                step = 2*D*u
                c = min(w,t+1+d)
                multiples = range(0,N,gcd(step,N))
                for e in range(D):
                    start = (2*e+1)*u
                    coset = {(start+x)%N for x in multiples}
                    tests = {b for b in range(N) if (b-start)%2**c == 0}
                    check(coset==tests,"2-primary coset identity")
    print("cyclic groups through order 64: all 2-primary address tests match")


def actual_octic():
    p = 97669595207
    N = p+1
    check(prime(p) and p%4==3 and v2(N)==3, "octic control prime")
    check(pow(15,(p-1)//2,p)==p-1 and pow(10,(p-1)//2,p)==p-1,
          "nonsplit and nonsquare")
    r = 64062579415
    check((r*r+55)%p==0,"marked place")
    beta = -4*pow(7,-1,p)%p,r*pow(35,-1,p)%p
    check(beta==lam(13,p)==(27905598630,57641556673),"original mark")
    opposite = inverse(beta,p)
    ratios = [mul(b,(4,p-1),p) for b in (beta,opposite)]
    expected = [(True,True,False),(True,False,False)]
    for eta,row in zip(ratios,expected):
        for c,hit in enumerate(row,1):
            check((power(eta,N//2**c,p)==(1,0))==hit,"direct character")
            check(radicals(trace(eta,p),p,c,3)==hit,"nested radicals")
    for a in ((4,1),beta):
        check(all(not radicals(trace(a,p),p,c,3) for c in (1,2,3)),
              "both torus units nonsquare")
    check((trace(lam(N//8,p),p),trace(power(beta,N//8,p),p))
          ==(81149392331,16520202876),"distinct unmarked octic traces")
    check(lam(N//2,p)==(p-1,0) and lam(N,p)==(1,0),"full 2-primary order")
    u,v = 1,1
    for _ in range(6):
        u,v = 4*u+3*v,5*u+4*v
    check(70*u*u-6==32*p==3125427046624,"literal original residual")
    for M,k in ((6,6),(12,12)):
        check(lam(k,M)==(1,0) and all(lam(k//q,M)!=(1,0) for q in (2,3)),
              "exact full matrix order")
    check(lam(6,6)==(1,0) and residual(10,6,p*p)==32*p, "exact depth one")
    check(6%4 and (-7)%4,"no root modulo the 4-clock")
    print("97669595207: native depth one mod 6, one quartic mark, zero octic marks mod 12")


def scope_controls():
    p = 1187
    check(prime(p) and p%4==3 and lam(297,p)==(1,0) and
          lam(99,p)!=(1,0) and lam(27,p)!=(1,0),"old exact scalar order")
    r = 124
    check((r*r+55)%p==0,"old marked place")
    beta = -4*pow(7,-1,p)%p,r*pow(35,-1,p)%p
    check(beta==lam(43,p) and inverse(beta,p)==lam(551,p),"old opposite roots")
    check((297//gcd(42,297),297//gcd(550,297))==(99,27),"both odd marks")
    M = 3804710912
    J = 19957768089026388943065600
    k = 10467840
    check(lam(J,M)==lam(k,M)==(1,0),"same native full return")
    for s,q,unit in ((2,211,92),(6,97843,47538),(10,p,236)):
        check(residual(s,J,q*q)==unit*q,"original depth one")
    ka=31403520
    check(lam(ka,27*M)==(1,0) and
          all(lam(ka//q,27*M)!=(1,0) for q in (2,3,5,29,47)),
          "adjoined actual order")
    check(all(a%gcd(ka,297) for a in (21,275)),"odd obstruction only")

    p = 12774719
    check(prime(p) and p%4==3,"split adverse prime")
    s,t = 5088135,4301754
    check((s*s-15)%p==(t*t+33)%p==0,"split roots")
    a = 4+s
    beta = (-4+t)*pow(7,-1,p)%p
    ratio = beta*pow(a,-1,p)%p
    check(ratio==551808 and ratio!=1 and pow(ratio,17,p)==1,"order 17")
    check(v2(p-1)==1 and pow(ratio,(p-1)//2,p)==1,"passes 2-primary")
    check(pow(a,375727,p)==1 and gcd(375727,17)==1,"fails odd orbit")
    print("1187 and 12774719: odd-mark controls separate phase and odd order")


if __name__ == "__main__":
    cyclic_test()
    actual_octic()
    scope_controls()
