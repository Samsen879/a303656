from dataclasses import dataclass
from itertools import product
from math import gcd, isqrt, lcm


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))


def vp(n,p):
    check(n!=0,"finite valuation")
    t=0
    while n%p==0:
        t+=1
        n//=p
    return t


def factor_support(n):
    q=2
    while q*q<=n:
        if n%q==0:
            yield q
            n//=q**vp(n,q)
        q+=1
    if n>1:
        yield n


def power(base,n,m,a,d):
    # Quadratic ring with z*z=a*z-d.
    def mul(v,w):
        x,y=v
        u,t=w
        A,B=x*u-d*y*t,x*t+y*u+a*y*t
        return (A,B) if m is None else (A%m,B%m)
    result=(1,0)
    while n:
        if n&1:
            result=mul(result,base)
        base=mul(base,base)
        n>>=1
    return result


def lam(n,m=None):
    return power((4,1),n,m,0,-15)


def trace(t,n,m):
    x,y=power((0,1),n,m,t,49)
    return (2*x+t*y)%m


def residual(s,j,m):
    x,y=lam(j,m)
    return (70*(x+3*y)**2+4-s)%m


def verify_order(m,n,step=1):
    check(lam(step*n,m)==(1,0),"certified order upper bound")
    for q in factor_support(n):
        check(lam(step*(n//q),m)!=(1,0),"exact order")


def crt(rows):
    e,H=0,1
    for a,h in rows:
        g=gcd(H,h)
        if (a-e)%g:
            return None
        q=h//g
        t=(a-e)//g*pow(H//g,-1,q)%q if q>1 else 0
        e,H=e+H*t,H*q
    return e,H


@dataclass(frozen=True)
class Option:
    s: int
    p: int
    h: int
    a: int
    w: int
    B: int


def options(s,p,h,a,units):
    check(prime(p) and p%4==3 and gcd(p,2*3*5*7*11*13)==1,"inert good prime")
    verify_order(p,h,step=2)
    w,B=0,0
    while lam(2*h,p**(w+1))[1]==0:
        w+=1
    while trace(56,h,p**(B+1))==trace(s-18,h,p**(B+1)):
        B+=1
    check(w>=1 and B>=1,"root and trace bound")
    out=[]
    for b,unit in zip((a,(-1-a)%h),units):
        check(residual(s,b,p)==0,"real scalar orbit")
        J,_=crt(((b,h),(0,p)))
        check(residual(s,J,p*p)==p*unit and 0<unit<p,"unit at zero digit")
        out.append(Option(s,p,h,b,w,B))
    check(out[0].a!=out[1].a,"exactly two reciprocal addresses")
    return out


def terminal(o,c):
    s0=max(c,0,o.B+1-o.w)
    J,_=crt(((o.a,o.h),(0,o.p**s0)))
    R=residual(o.s,J,o.p**(o.w+s0))
    check(R!=0 and vp(R,o.p)<=o.B,"finite terminal bound")
    return vp(R,o.p)


def restrictions(group,e,H):
    caps={q:vp(e,q) for q in factor_support(H) if e%q**vp(H,q)}
    for o in group:
        c=vp(H,o.p)
        if e%o.p**c:
            R=residual(o.s,e,o.p**(o.w+c))
            if R and vp(R,o.p)%2==0:
                return None
        else:
            t=terminal(o,c)
            if t%2==0:
                if t<o.w+c:
                    return None
                caps[o.p]=min(caps.get(o.p,t-o.w),t-o.w)
    return {q**(c+1) for q,c in caps.items()}


def antichain(numbers):
    kept=[]
    for n in sorted(set(numbers)):
        if all(n%d for d in kept):
            kept.append(n)
    return kept


def compile_panel(menu):
    basis=[1]
    retained=0
    for group in product(*menu):
        branch=crt([(o.a,o.h) for o in group])
        if branch is None:
            continue
        F=restrictions(group,*branch)
        if F is None:
            continue
        retained+=1
        basis=antichain(lcm(a,b) for a,b in product(basis,F))
    return basis,retained


def main():
    p211=options(2,211,106,56,(92,178))
    p179=options(2,179,89,32,(37,32))
    p97843=options(6,97843,48921,48645,(47538,73724))
    p107=options(10,107,27,1,(13,101))
    p1187=options(10,1187,297,21,(236,597))
    p283=options(10,283,141,42,(122,117))
    menu=(p211+p179,p97843,p107+p1187+p283)
    for row in menu:
        for o in row:
            check(terminal(o,0)==1,"terminal arithmetic across all orientations")
    basis,retained=compile_panel(menu)
    check(basis==[423,709,1551,4717,11891] and retained==16,"compiled minimal basis")
    print("compiled from 16 scalar choices: 423, 709, 1551, 4717, 11891")
    for d in basis:
        k=2*d
        M=lam(d)[1]
        verify_order(M,k)
        check([b for b in basis if k%b==0]==[d],"actual isolated minimal obstruction")
        for group in product(*menu):
            check(crt([(0,k),*((o.a,o.h) for o in group)]) is None,
                  "independent full scalar check at actual order")
    print("all five minimal obstructions isolated on actual full-return moduli")
    for k,six,ten in ((282,p97843[0],p1187[0]),(1034,p97843[1],p1187[1]),
                      (506,p97843[0],p283[0])):
        M=lam(k//2)[1]
        verify_order(M,k)
        group=(p211[0],six,ten)
        rows=[(0,k),*((o.a,o.h) for o in group),*((0,o.p) for o in group)]
        j,_=crt(rows)
        check(lam(j,M)==(1,0),"literal common full return")
        units=[]
        for o in group:
            R=residual(o.s,j,o.p**2)
            check(R%o.p==0 and R!=0,"exact original depth one")
            units.append(R//o.p)
        print(f"actual k={k}: j={j}, shift-10 address {ten.a}, units {units}")


if __name__=="__main__":
    main()
