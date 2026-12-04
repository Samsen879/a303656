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


def T(t,n):
    a,b=2,t
    for _ in range(n):
        a,b=b,t*b-49*a
    return a


def C(n):
    return T(56,n)-T(-12,n)


def main():
    p=2107047203
    qs=(35603,p,28530112409,76822125580649)
    Q=1
    for q in qs:
        check(prime(q),"exact primitive factor primality")
        Q*=q
    check(Q==164418492305825106593232790996511425369 and C(23)==C(1)*Q,
          "complete primitive 23 factor")
    check([q for q in qs if q%4==3]==[35603,p],"complete inert support")
    order=2967
    verify_order(35603,order,step=2)
    check(res(6,516,35603)==0 and order//gcd(order,516)==23 and vp(order,23)==1,
          "first candidate lacks higher conductor")

    h,a=175587267,22902687
    new=marks(6,p,h,a,(1897042743,1575027261))
    check(h==3*529*110641 and h//gcd(h,a)==23 and gcd(h,a+1)==1,
          "new mark and reciprocal order")
    check(vp(a,23)==1 and a%(3*110641)==0 and h%11 and h%53,
          "higher 23-conductor and retained phase")
    r=217587021
    check((r*r+195)%p==0 and lam(2*a+1,p)==(903020229,62273606) and
          (903020229*7+6)%p==0 and (105*62273606-r)%p==0,"marked root")
    P=p*p
    H=lift_root(r,-195,p)
    D=(-6*pow(7,-1,P)%P,H*pow(105,-1,P)%P)
    eta=((4*D[0]-15*D[1])%P,(4*D[1]-D[0])%P)
    check(vp(Q,p)==1 and lam(2*(p+1),P)==(1,1919519106437938725)
          and powring(eta,23,P,0,-15)==(1,1226887701139960269),
          "primitive factor and exact marked terminal depth")

    s211=marks(2,211,106,56,(92,178))
    s179=marks(2,179,89,32,(37,32))
    s97843=marks(6,97843,48921,48645,(47538,73724))
    s23=marks(6,23,12,4,(6,21))
    s107=marks(6,107,27,18,(16,49))
    s659=marks(6,65967792067,32983896033,13230173604,(78060293,23397565537))
    s932=marks(6,932651,466325,354407,(869625,143212))
    t107=marks(10,107,27,1,(13,101))
    t1187=marks(10,1187,297,21,(236,597))
    t283=marks(10,283,141,42,(122,117))
    twos=s211+s179
    sixes=s97843+s23+s107+s659+s932
    tens=t107+t1187+t283
    old=[423,1551,4717,95715,26491785,349127236995]
    new_base=[423,1551,4717,50633235,14014154265,184688308370355]
    check(basis((twos,sixes,tens))==old,"exact predecessor")
    check(basis((twos,sixes+new,tens))==new_base,"minimized basis")

    ns=(3,5,23,47,89,709,698471)
    k=lcm(*(2*n for n in ns))
    check(k==1429326908257530,"literal full order")
    for n in (*ns,529):
        x,y=lam(n)
        check(x*x-15*y*y==1 and 3*y<x-1<4*y and y>1,"full order lemma data")
    group=(s211[0],new[0],t1187[0])
    j,_=crt([(0,k),*((o.a,o.h) for o in group),*((0,o.p) for o in group)])
    check(j==207637349933719443449612143817570609040 and j%k==0,
          "original common full return")
    check(all(res(o.shift,j,o.p**2)==o.unit*o.p for o in group),"literal depth ones")
    check([v for v in old if k%v==0]==[349127236995] and all(k%v for v in new_base),
          "isolated old obstruction repaired")
    check(lcm(k,2*529)==23*k and [v for v in new_base if 23*k%v==0]==[184688308370355],
          "actual next 23-boundary")
    print("2107047203: primitive mark 23, scalar 23^2, exact terminal depth one")
    print("actual k=1429326908257530: units 92,1897042743,236")
    print("exact basis: 423,1551,4717,50633235,14014154265,184688308370355")


if __name__=="__main__":
    main()
