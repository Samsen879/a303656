from math import gcd, isqrt, lcm


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))


def mul(a, b, modulus):
    x,y = a
    u,v = b
    return (x*u+15*y*v)%modulus, (x*v+y*u)%modulus


def power(a, n, modulus):
    b = (1,0)
    while n:
        if n & 1:
            b = mul(b,a,modulus)
        a = mul(a,a,modulus)
        n >>= 1
    return b


def lam(n, modulus):
    return power((4,1),n,modulus)


def residual(s, j, modulus):
    x,y = lam(j,modulus)
    return (70*(x+3*y)**2+4-s)%modulus


def verify_order(modulus, order, factors):
    check(lam(order,modulus)==(1,0), "full matrix power")
    left = order
    for p in factors:
        check(prime(p) and left%p==0 and lam(order//p,modulus)!=(1,0),
              "minimal order with certified prime divisor")
        while left % p == 0:
            left //= p
    check(left==1,"complete order support")


def crt(congruences):
    x,M = 0,1
    for a,m in congruences:
        g = gcd(M,m)
        check((x-a)%g==0,"CRT compatibility")
        q = m//g
        digit = (a-x)//g * pow(M//g,-1,q) % q if q>1 else 0
        x,M = x+M*digit,M*q
    return x,M


def native():
    p,q = 3767,97669595207
    for z in (p,q):
        check(prime(z) and z%4==3,"inert witness prime")
        check(z%16==7 and pow(15,(z-1)//2,z)==z-1 and pow(10,(z-1)//2,z)==z-1,
              "nonsplit nonsquare and 2-depth three")
    verify_order(p,3768,(2,3,157))
    verify_order(q,97669595208,(2,3,4069566467))
    h6,h10 = 1884,48834797604
    rows = ((6,p,h6,3,3484,13,2753,(3228,959),(3374,3374),1),
            (10,q,h10,6,32,33,64062579415,(27905598630,57641556673),
             (81149392331,16520202876),-1))
    address_sets = []
    for b,z,h,j,unit,disc,r,beta,want,sign in rows:
        real,imag = beta
        factor = 1 if b==6 else 3
        check((factor*factor*r*r+15*disc)%z==0,"distinct signed radical")
        check((7*imag*15-factor*r)%z==0 and (7*real+(18-b)//2)%z==0,
              "correct original target coordinates")
        check(lam(2*j+1,z)==beta,"actual scalar target address")
        n8 = (z+1)//8
        x,B = lam(n8,z),power(beta,n8,z)
        traces = (2*x[0]%z,2*B[0]%z)
        check(traces==want and (traces[1]-sign*traces[0])%z==0,
              "normalized octic sign")
        allowed = {a for a in range(4)
                   if power(x,2*a+1,z) in (B,(B[0],-B[1]%z))}
        check(allowed=={j%4,(-1-j)%4},"all projected addresses")
        address_sets.append(allowed)
        u,v = 1,1
        for _ in range(j):
            u,v = 4*u+3*v,5*u+4*v
        check(70*u*u+4-b==z*unit and unit%z,"literal residual of depth one")
        check(lam(2*z*h,z*z)==(1,0),"holds residual modulo prime square")
    check(address_sets==[{0,3},{1,2}] and not address_sets[0]&address_sets[1],
          "dyadic incompatibility")
    odd = [(3,h6//4),(6,h10//4)]
    check(crt(odd)==(817982859873,1916765805957),"literal odd CRT")
    for exponent in (1,2,3,8,17):
        M,k = 3**exponent,3**max(1,exponent-1)
        verify_order(M,k,(3,))
        jo,_ = crt([(0,k),*odd])
        check(lam(jo,M)==(1,0) and jo%471==3 and jo%12208699401==6,
              "joint odd phase and full return")
        for b,z,h,j,unit,*_ in rows:
            J,_ = crt([(0,k),(j,z*h)])
            check(lam(J,M)==(1,0) and residual(b,J,z*z)==unit*z,
                  "individual depth one on same modulus")
    check(lam(3,9)==(1,0) and lam(3,27)!=(1,0),"exact matrix lift at 3")
    print("3767 / 97669595207: odd CRT passes, octic phase sets {0,3} / {1,2} disjoint")
    print("original depth-one controls and full return orders at five powers of 3: pass")


def positive_and_lift():
    M = 3804710912
    k = 10467840
    J = 19957768089026388943065600
    verify_order(M,k,(2,3,5,29,47))
    verify_order(97843,48921,(3,23,709))
    verify_order(1187,297,(3,11))
    check(J%48921==48645 and J%297==21 and lam(J,M)==(1,0),"same actual phases")
    L = lcm(k,48921,297)
    for b,p,unit in ((6,97843,47538),(10,1187,236)):
        check(residual(b,J,p*p)==unit*p,"exact original common witness")
        modulus = p**3
        y = lam(2*L,modulus)[1]
        check(y%p==0 and y%p**2,"unit local slope")
        base = residual(b,J,modulus)
        for d,depth in ((1,1),(p,2)):
            diff = (residual(b,J+L*d,modulus)-base)%modulus
            check(diff % p**depth==0 and diff % p**(depth+1),
                  "original lifted residual increment")
    print("97843 / 1187: common exact witnesses and local increment depths 1,2 pass")


if __name__ == "__main__":
    native()
    positive_and_lift()
