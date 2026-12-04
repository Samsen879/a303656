from math import gcd, isqrt, lcm


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))


def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def mul(a,b,p):
    x,y=a
    u,v=b
    c,d=x*u+15*y*v,x*v+y*u
    return (c,d) if p is None else (c%p,d%p)


def lam(n,p=None):
    a,b=(4,1),(1,0)
    while n:
        if n&1:
            b=mul(b,a,p)
        a=mul(a,a,p)
        n>>=1
    return b


def res(b,j,m):
    x,y=lam(j,m)
    return (70*(x+3*y)**2+4-b)%m


def crt(rows):
    j,L=0,1
    for a,h in rows:
        d=gcd(L,h)
        check((a-j)%d==0,"compatible native CRT")
        q=h//d
        t=(a-j)//d*pow(L//d,-1,q)%q if q>1 else 0
        j,L=j+L*t,L*q
    return j,L


def native():
    p=4446926947
    check(prime(p) and p%4==3,"actual inert prime")
    s,t=1424420903,1262967110
    check((s*s-15)%p==(t*t+13)%p==0,"actual common split place")
    A,B=(4+s)%p,(-6+t)*pow(7,-1,p)%p
    check((A,B)==(1424420907,180423872),"original target at place")
    h=(p-1)//2
    fs=(3,7,11,17,53,1187)
    check(h==2223463473==3**3*7*11*17*53*1187 and all(prime(q) for q in fs),
          "complete scalar order factors")
    check(lam(2*h,p)==(1,0) and all(lam(2*(h//q),p)!=(1,0) for q in fs),
          "literal scalar order")
    a=1982023284
    check(pow(A,2*a+1,p)==B and res(6,a,p)==0 and res(6,(-1-a)%h,p)==0,
          "two genuine native phases")
    check((h//gcd(h,a),h//gcd(h,a+1))==(741154491,11890179),"marked orders")
    for d,e in ((27,43),(11,-1),(53,26)):
        x,y=pow(A,(p-1)//d,p),pow(B,(p-1)//d,p)
        check(pow(x,d//(3 if d==27 else d),p)!=1 and pow(x,e,p)==y,
              "exact relative power character")
    check((a%27,a%11,a%53,(-1-a)%53)==(21,10,39,13),"native addresses")
    check(20514%106==56 and 20514%297==21 and 20514%53==3,"requested locks")
    M=lcm(*(lam(d)[1] for d in (3,47,89,709)))
    k=17794482
    check(k==2*3*47*89*709 and lam(k,M)==(1,0) and
          all(lam(k//q,M)!=(1,0) for q in (2,3,47,89,709)),"actual full order")
    j,L=crt(((0,k),(a,h),(21,297),(0,p)))
    check((j,L)==(21303273738657963871406136,58648119272133496437784914)
          and lam(j,M)==(1,0),"literal common full return")
    check(res(6,j,p*p)==1194898582*p and res(10,j,1187**2)==20*1187,
          "original exact depth one including carried digit")
    print("4446926947: actual shift-6/10 full return, units 1194898582 and 20")
    print("native phases modulo 53: 39 and 13; forced 211 phase: 3")


def characters():
    for d,q,rho,wanted in ((27,3,43,43),(11,11,-1,-1),(53,53,3,7)):
        allowed={sign for sign in (-1,1) if (sign*rho-wanted)%d==0}
        check(allowed==({1} if d!=53 else set()),"relative orientation")
    for r,s,t in ((3,1,1),(7,4,12),(20,15,18)):
        # A primitive multiplier makes the next cyclotomic digit nonzero.
        for q,e,d in ((3,r,3),(11,s,1),(53,t,1)):
            action=(1+q**e)%q**(e+d)
            check(action%q**e==1 and action%q**(e+1)!=1,
                  "first moved cyclotomic layer")
        selected=(r-vp(42,3),s-vp(-2,11),t-vp(2,53))
        other=(r-vp(-44,3),s-1,t-vp(-4,53))
        check(selected==(r-1,s,t) and other==(r,s-1,t),"exact character arithmetic")
    print("27/11 phase signs and independent 53 rejection: verified character arithmetic")


if __name__=="__main__":
    native()
    characters()
