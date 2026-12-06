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


def lucas(p,base,fs):
    n=1
    for q,e in fs:
        check(prime(q) and gcd(pow(base,(p-1)//q,p)-1,p)==1,"Lucas factor witness")
        n*=q**e
    check(n==p-1 and pow(base,p-1,p)==1,"complete Lucas certificate")


def main():
    p=59
    q=82394618287
    r=7807955985265670090369
    lucas(r,3,((2,7),(199,1),(229799,1),(560477,1),(2379953,1)))
    lucas(q,3,((2,1),(3,1),(29,1),(59,1),(263,1),(30517,1)))
    check(all(prime(z) for z in (59,10499,195923593)),"remaining prime factors")
    P=59**2*10499*195923593*q*r
    check(P==4606540547135903708365964603059937363810861957101 and
          C(29)==C(1)*P,"complete primitive order-29 factor")
    inert=(59,10499,q)
    check([z for z in (59,10499,195923593,q,r) if z%4==3]==list(inert),"inert support")
    for z in inert:
        check(pow(15,(z-1)//2,z)==pow(-13,(z-1)//2,z)==1 and
              vp(z-1,29)==1,"ambient 29-conductor obstruction")
    verify_order(10499,181,step=2)
    verify_order(q,41197309143,step=2)
    check(res(6,35514921675,q)==0 and 41197309143//gcd(41197309143,35514921675)==29,
          "second actual mark")
    new=marks(6,p,29,8,(21,30))
    check(all(gcd(29,o.a)==1 for o in new),"both actual marks have exact order 29")
    x,y=lam(58,p*p)
    check((x,y)==(1,2537) and vp(y,p)==1 and vp(P,p)==2,
          "reciprocal terminal depths are 1,1")
    prior_p=2107047203
    N=prior_p+1
    b=152684579
    check(vp(N,23)==2 and lam(2*b*(N//23),prior_p)!=(1,0),
          "mate certifies the previous one-extra-23 conductor")

    s211=marks(2,211,106,56,(92,178))
    s179=marks(2,179,89,32,(37,32))
    s97843=marks(6,97843,48921,48645,(47538,73724))
    s23=marks(6,23,12,4,(6,21))
    s107=marks(6,107,27,18,(16,49))
    s659=marks(6,65967792067,32983896033,13230173604,(78060293,23397565537))
    s932=marks(6,932651,466325,354407,(869625,143212))
    s210=marks(6,prior_p,175587267,22902687,(1897042743,1575027261))
    t107=marks(10,107,27,1,(13,101))
    t1187=marks(10,1187,297,21,(236,597))
    t283=marks(10,283,141,42,(122,117))
    twos=s211+s179
    sixes=s97843+s23+s107+s659+s932+s210
    tens=t107+t1187+t283
    old=[423,1551,4717,50633235,14014154265,184688308370355]
    new_base=[423,1551,4717,1468363815,406410473685,5355960942740295]
    check(basis((twos,sixes,tens))==old,"exact predecessor")
    check(basis((twos,sixes+new,tens))==new_base,"exact minimized basis")

    ns=(3,5,529,47,89,709,698471)
    k=lcm(*(2*n for n in ns))
    check(k==32874518889923190,"literal full order")
    for n in (*ns,29):
        x,y=lam(n)
        check(x*x-15*y*y==1 and 3*y<x-1<4*y and y>1,"full order lemma data")
    group=(s211[0],new[0],t1187[0])
    j,_=crt([(0,k),*((o.a,o.h) for o in group),*((0,o.p) for o in group)])
    check(j==72278574520603742910360000390 and j%k==0,"literal full-return index")
    check(all(res(o.shift,j,o.p**2)==o.unit*o.p for o in group),"exact original depths")
    check([v for v in old if k%v==0]==[184688308370355] and
          all(k%v for v in new_base),"isolated old obstruction is repaired")
    check(lcm(k,58)==29*k and [v for v in new_base if 29*k%v==0]==[5355960942740295],
          "actual new boundary")
    print("59: reciprocal marks 29, terminal depths 1,1 despite rational depth 2")
    print("actual k=32874518889923190: units 92,21,236")
    print("exact basis: 423,1551,4717,1468363815,406410473685,5355960942740295")


if __name__=="__main__":
    main()
