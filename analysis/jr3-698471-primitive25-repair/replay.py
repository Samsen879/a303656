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
    p,q=932651,698471
    parts=(149,335051,p,30399287249,47194755001)
    check(prime(7475701) and 7475701%4==1 and C(5)==7475701*C(1),
          "first cyclotomic factor")
    P=1
    for z in parts:
        check(prime(z),"exact primitive factor primality")
        P*=z
    check(P==66799541896615925729652219775725301 and C(25)==C(5)*P,
          "complete order-25 factor")
    check([z for z in parts if z%4==3]==[335051,p],"complete inert support")
    check(pow(15,(335051-1)//2,335051)==1,"other factor split")
    verify_order(335051,33505,step=2)
    check(33505%25!=0,"other candidate misses scalar order")

    h,a=466325,354407
    new=marks(6,p,h,a,(869625,143212))
    check(h==25*23*811 and h//gcd(h,a)==25 and gcd(h,a+1)==1,
          "selected and opposite primitive orders")
    check(gcd(h,31482)==1 and a%(23*811)==0 and a%5 and new[1].a%5,
          "old locks paid, 5 obstruction")
    s,t=827483,463637
    check((s*s-15)%p==(t*t+13)%p==0 and pow(4+s,2*a+1,p)==66233
          and (-6+t)*pow(7,-1,p)%p==66233,"actual chosen root")
    p2=p*p
    A=4+lift_root(s,15,p)
    E=(-6+lift_root(t,-13,p))*pow(7,-1,p2)*pow(A,-1,p2)%p2
    check(vp(P,p)==1 and pow(A,2*(p-1),p2)==1+915094*p and
          pow(E,25,p2)==1+611125*p,"selected exact terminal valuation")

    s211=marks(2,211,106,56,(92,178))
    s179=marks(2,179,89,32,(37,32))
    s97843=marks(6,97843,48921,48645,(47538,73724))
    s23=marks(6,23,12,4,(6,21))
    s107=marks(6,107,27,18,(16,49))
    s659=marks(6,65967792067,32983896033,13230173604,(78060293,23397565537))
    t107=marks(10,107,27,1,(13,101))
    t1187=marks(10,1187,297,21,(236,597))
    t283=marks(10,283,141,42,(122,117))
    twos=s211+s179
    sixes=s97843+s23+s107+s659
    tens=t107+t1187+t283
    old=[423,1551,4717,19143,5298357,69825447399]
    new_basis=[423,1551,4717,95715,26491785,349127236995]
    check(basis((twos,sixes,tens))==old,"predecessor")
    check(basis((twos,sixes+new,tens))==new_basis,"exact minimized basis")

    ns=(3,47,89,709,q)
    k=lcm(*(2*n for n in ns))
    check(k==12428929637022 and prime(q),"literal full order")
    for n in ns:
        x,y=lam(n)
        check(x*x-15*y*y==1 and 3*y<x-1<4*y and y>1,"exact y_n order lemma")
    group=(s211[0],new[0],t1187[0])
    j,_=crt([(0,k),*((o.a,o.h) for o in group),*((0,o.p) for o in group)])
    check(j==1909542720021106310386733199164682 and j%k==0,
          "literal joint full-return index")
    check(all(res(o.shift,j,o.p**2)==o.unit*o.p for o in group),"exact depth one")
    check([v for v in old if k%v==0]==[69825447399] and
          all(k%v for v in new_basis),"isolated original obstruction is repaired")
    check([v for v in new_basis if 5*k%v==0]==[349127236995],
          "actual boundary after adjoining order 10")
    print("932651: primitive mark 25, exact original depth one, terminal parity odd")
    print("actual k=12428929637022: common units 92,869625,236")
    print("exact replacement basis: 423,1551,4717,95715,26491785,349127236995")


if __name__=="__main__":
    main()
