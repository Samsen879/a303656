from dataclasses import dataclass
from itertools import product
from math import gcd, isqrt, lcm


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def vp(n,p):
    e=0
    check(n!=0,"finite valuation")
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


def powring(base,n,m,t,D):
    # Quadratic relation Z^2=t*Z-D.
    def mul(a,b):
        x,y=a
        u,v=b
        c,d=x*u-D*y*v,x*v+y*u+t*y*v
        return (c,d) if m is None else (c%m,d%m)
    result=(1,0)
    while n:
        if n&1:
            result=mul(result,base)
        base=mul(base,base)
        n>>=1
    return result


def lam(n,m=None):
    return powring((4,1),n,m,0,-15)


def res(s,j,m):
    x,y=lam(j,m)
    return (70*(x+3*y)**2+4-s)%m


def trace(t,m,power_modulus):
    x,y=powring((0,1),m,power_modulus,t,49)
    return (2*x+t*y)%power_modulus


def crt(rows):
    j,L=0,1
    for a,h in rows:
        d=gcd(L,h)
        if (a-j)%d:return None
        q=h//d
        u=(a-j)//d*pow(L//d,-1,q)%q if q>1 else 0
        j,L=j+L*u,L*q
    return j,L


def verify_order(modulus,order,step=1):
    check(lam(step*order,modulus)==(1,0),"known return")
    for r in factors(order):
        check(prime(r) and lam(step*(order//r),modulus)!=(1,0),"exact order")


def lift_root(x,c,p):
    check((x*x-c)%p==0,"root modulo p")
    z=x+p*((c-x*x)//p*pow(2*x,-1,p)%p)
    check((z*z-c)%(p*p)==0,"root modulo p^2")
    return z


@dataclass(frozen=True)
class Mark:
    shift: int
    p: int
    h: int
    a: int
    unit: int


def marks(s,p,h,a,units):
    check(prime(p) and p%4==3,"inert prime")
    verify_order(p,h,step=2)
    out=[]
    for j,u in zip((a,(-1-a)%h),units):
        x,_=crt([(j,h),(0,p)])
        check(res(s,x,p*p)==u*p and 0<u<p,"original zero-digit lift")
        out.append(Mark(s,p,h,j,u))
    check(out[0].a!=out[1].a and lam(2*h*p,p*p)==(1,0),"roots and holding step")
    return out


def antichain(numbers):
    keep=[]
    for z in sorted(set(numbers)):
        if all(z%v for v in keep):
            keep.append(z)
    return keep


def basis(menu):
    out=[1]
    for group in product(*menu):
        if len({o.p for o in group})!=len(group):
            check(sum(o.p==107 for o in group)==2,"only collision is 107")
            continue
        r=crt([(o.a,o.h) for o in group])
        if r is None:continue
        check(all(v.h%o.p for o,v in product(group,repeat=2)),"independent lifts")
        j,h=r
        blocked=[q**(vp(j,q)+1) for q in factors(h) if j%q**vp(h,q)]
        out=antichain(lcm(a,b) for a,b in product(out,blocked))
    return out


def main():
    p,q=65967792067,698471
    h,a,m=32983896033,13230173604,10994632011
    new=marks(6,p,h,a,(78060293,23397565537))
    check(prime(q) and h==81*11*53*q and h//gcd(h,a)==m,"genuine exterior order")
    check([a%v for v in (9,27,11,53,q)]==[3,21,10,3,434393],"matching inside digits")
    check(new[1].a%27==5 and new[1].a%q==264077,"reflected phase misses")
    P=p*p
    A=4+lift_root(42014377112,15,p)
    B=(-6+lift_root(27475432874,-13,p))*pow(7,-1,P)%P
    eta=B*pow(A,-1,P)%P
    G=A*A%P
    N=p-1
    n,d=81*11*53,2*q
    check(n*d==N and pow(G,a,p)==eta%p,"true scalar witness")
    check(pow(eta,n,p)==59546265497!=1,"outside obstruction")
    inner=pow(eta*pow(G,-20514,p)%p,d,p)
    check(pow(inner,3,p)==1,"matches inside coset")
    check(pow(G,N,P)==1+p*10440664393 and pow(eta,m,P)==1+p*21332152402,
          "exact w and terminal tau")
    check((trace(56,m,P)-trace(-12,m,P))%P!=0 and
          (trace(56,m,p)-trace(-12,m,p))%p==0,"same terminal valuation in rational trace")

    s211=marks(2,211,106,56,(92,178))
    s179=marks(2,179,89,32,(37,32))
    s97843=marks(6,97843,48921,48645,(47538,73724))
    s23=marks(6,23,12,4,(6,21))
    s107=marks(6,107,27,18,(16,49))
    t107=marks(10,107,27,1,(13,101))
    t1187=marks(10,1187,297,21,(236,597))
    t283=marks(10,283,141,42,(122,117))
    twos,sixes,tens=s211+s179,s97843+s23+s107,t107+t1187+t283
    check(basis((twos,sixes,tens))==[423,1551,4717,19143,99969],"predecessor basis")
    check(basis((twos,sixes+new,tens))==[423,1551,4717,19143,5298357,69825447399],
          "exact replacement basis")
    M=lcm(*(lam(i)[1] for i in (3,47,89,709)))
    k=17794482
    verify_order(M,k)
    group=(s211[0],new[0],t1187[0])
    j,_=crt([(0,k),*((o.a,o.h) for o in group),*((0,o.p) for o in group)])
    check(j==2653350205575810265335659678911410 and lam(j,M)==(1,0),"full native return")
    check(all(res(o.shift,j,o.p**2)==o.unit*o.p for o in group),"original exact depths")
    check(all(crt([(0,q*k),(o.a,o.h)]) is None for o in new),"cofinal exterior obstruction")
    print("65967792067: all inner phases pass; exterior 698471; w=tau=1")
    print("actual order 17794482: original units 92,78060293,236")
    print("exact replacement basis: 423,1551,4717,19143,5298357,69825447399")


if __name__=="__main__":
    main()
