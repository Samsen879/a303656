from dataclasses import dataclass
from itertools import product
from math import gcd, isqrt, lcm


def check(condition, text):
    if not condition:
        raise ArithmeticError(text)


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def vp(n,p):
    check(n!=0,"finite valuation")
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def factors(n):
    q=2
    while q*q<=n:
        if n%q==0:
            yield q
            n//=q**vp(n,q)
        q+=1
    if n>1:
        yield n


def mul(a,b,m):
    x,y=a
    u,v=b
    c,d=x*u+15*y*v,x*v+y*u
    return (c,d) if m is None else (c%m,d%m)


def lam(n,m=None):
    a,b=(4,1),(1,0)
    while n:
        if n&1:
            b=mul(b,a,m)
        a=mul(a,a,m)
        n>>=1
    return b


def residual(s,j,m):
    x,y=lam(j,m)
    return (70*(x+3*y)**2+4-s)%m


def order(m,n,step=1,known=None):
    check(lam(step*n,m)==(1,0),"order exponent")
    for q in factors(n) if known is None else known:
        check(lam(step*(n//q),m)!=(1,0),"exact order")


def crt(rows):
    j,L=0,1
    for a,h in rows:
        g=gcd(L,h)
        if (a-j)%g:
            return None
        m=h//g
        t=(a-j)//g*pow(L//g,-1,m)%m if m>1 else 0
        j,L=j+L*t,L*m
    return j,L


@dataclass(frozen=True)
class Mark:
    b: int
    p: int
    h: int
    a: int
    unit: int


def marks(b,p,h,a,units):
    check(prime(p) and p%4==3,"inert prime")
    order(p,h,step=2)
    out=[]
    for j,u in zip((a,(-1-a)%h),units):
        check(residual(b,j,p)==0,"actual original phase")
        J,_=crt(((j,h),(0,p)))
        check(0<u<p and residual(b,J,p*p)==u*p,"zero-digit depth one")
        out.append(Mark(b,p,h,j,u))
    check(out[0].a!=out[1].a and lam(2*h*p,p*p)==(1,0),"complete roots and hold")
    return out


def antichain(seq):
    kept=[]
    for a in sorted(set(seq)):
        if all(a%b for b in kept):
            kept.append(a)
    return kept


def basis(menu):
    D=[1]
    for group in product(*menu):
        if len({o.p for o in group})!=len(group):
            check({o.p for o in group if o.p==107}=={107},"only repeated prime")
            continue
        r=crt([(o.a,o.h) for o in group])
        if r is None:
            continue
        check(all(v.h%o.p for o in group for v in group),
              "independent zero digits for original lifts")
        e,H=r
        blocked=[q**(vp(e,q)+1) for q in factors(H) if e%q**vp(H,q)]
        D=antichain(lcm(d,b) for d,b in product(D,blocked))
    return D


def original_controls():
    p211=marks(2,211,106,56,(92,178))
    p179=marks(2,179,89,32,(37,32))
    p97843=marks(6,97843,48921,48645,(47538,73724))
    p23=marks(6,23,12,4,(6,21))
    p107_6=marks(6,107,27,18,(16,49))
    p107_10=marks(10,107,27,1,(13,101))
    p1187=marks(10,1187,297,21,(236,597))
    p283=marks(10,283,141,42,(122,117))
    twos,tens=p211+p179,p107_10+p1187+p283
    check(basis((twos,p97843,tens))==[423,709,1551,4717,11891],"old basis")
    check(basis((twos,p97843+p23,tens))==[423,1551,2127,4717],"single admission")
    check(basis((twos,p97843+p23+p107_6,tens))==[423,1551,4717,19143,99969],
          "both admissions")
    print("exact basis after 23: 423,1551,2127,4717")
    print("exact basis after 23 and shift-6 107: 423,1551,4717,19143,99969")
    for k,six,ten,J in ((23782,p23[0],p107_10[0],529409247004),
                        (4254,p107_6[0],p283[0],51533363260944),
                        (12762,p107_6[0],p283[0],51533363260944)):
        M=lam(k//2)[1]
        order(M,k)
        group=(p211[0],six,ten)
        j,_=crt([(0,k),*((o.a,o.h) for o in group),*((0,o.p) for o in group)])
        check(j==J and lam(j,M)==(1,0),"literal full return")
        check(all(residual(o.b,j,o.p**2)==o.p*o.unit for o in group),
              "three exact odd depths")
        print(f"actual k={k}, j={j}, units {[o.unit for o in group]}")


def tr(t,n):
    a,b=2,t
    for _ in range(n):
        a,b=b,t*b-49*a
    return a


def lucas(p,base,factorization):
    n=1
    for q,e in factorization:
        check(prime(q),"prime factor of p-1")
        n*=q**e
        check(gcd(pow(base,(p-1)//q,p)-1,p)==1,"Lucas primitive order")
    check(n==p-1 and pow(base,n,p)==1,"complete Lucas certificate")


def exclusions():
    P,Q=28023077629,3126276495189607
    lucas(P,2,((2,2),(3,3),(7,1),(13,1),(2851351,1)))
    lucas(Q,3,((2,1),(3,1),(11,1),(19,2),(137,1),(957757763,1)))
    check(all(prime(p) for p in (2,17,23,67,107)),"small prime factors")
    check(tr(56,9)-tr(-12,9)==4*17*23*107*P and P%4==1,"complete label 9 support")
    check(tr(56,11)-tr(-12,11)==4*17*67*Q and Q%4==3,"complete label 11 support")
    check(21%3 not in (4%3,7%3) and 21%27 not in (8,18),"locked phase versus labels 3,9")
    order(67,33,step=2)
    check(residual(6,3,67)==0,"native 67 mark")
    h,a=521046082531601,331574779792837
    check(h==11*19**2*137*957757763,"large actual scalar factorization")
    order(Q,h,step=2,known=(11,19,137,957757763))
    check(residual(6,a,Q)==0 and h//gcd(a,h)==11,"native primitive label 11")
    check({3%11,(-4)%11}=={3,7} and {a%11,(-1-a)%11}=={9,1},"original address pairs")
    check(not {10,0}&{3,7,9,1},"full conflict with both 1187 roots")
    print("complete label 3, 9 and 11 exclusions with the forced 1187 phase")


if __name__=="__main__":
    original_controls()
    exclusions()
