from dataclasses import dataclass
from itertools import combinations, product
from math import gcd, isqrt, lcm


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def prime(p):
    return p > 1 and all(p % d for d in range(2,isqrt(p)+1))


def vp(v,p):
    check(v!=0,"finite valuation")
    depth=0
    while v%p==0:
        v//=p
        depth+=1
    return depth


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


def res(shift,j,m):
    x,y=lam(j,m)
    return (70*(x+3*y)**2+4-shift)%m


def verify_order(m,order,factors,step=1):
    check(lam(step*order,m)==(1,0),"power at certified order")
    rest=order
    for q in factors:
        check(prime(q) and rest%q==0 and lam(step*(order//q),m)!=(1,0),
              "exact order factor")
        rest//=q**vp(rest,q)
    check(rest==1,"complete order factors")


def crt(rows):
    x,M=0,1
    for a,m in rows:
        g=gcd(M,m)
        check((a-x)%g==0,"compatible CRT")
        n=m//g
        t=(a-x)//g*pow(M//g,-1,n)%n if n>1 else 0
        x,M=x+M*t,M*n
    return x,M


@dataclass(frozen=True)
class Option:
    shift: int
    p: int
    h: int
    a: int
    w: int

    def clock(self):
        return 2*self.a+1,2*self.h

    def reflect(self):
        return Option(self.shift,self.p,self.h,-1-self.a,self.w)


def branch(s,p,h,a,factors):
    check(prime(p) and p%4==3 and gcd(p,2*3*5*7*11*13)==1,"good inert prime")
    verify_order(p,h,factors,step=2)
    check(res(s,a,p)==res(s,(-1-a)%h,p)==0 and (2*a+1)%h!=0,
          "two distinct real scalar addresses")
    w=1
    while lam(2*h,p**(w+1))[1]==0:
        w+=1
    return Option(s,p,h,a,w)


def scalar(left,right):
    b,m=left
    c,n=right
    return (b-c)%gcd(m,n)==0


def lift(o,carrier):
    b,m=carrier
    e=vp(m,o.p)
    x,_=crt([o.clock(),(b,o.p**e)])
    R=res(o.shift,(x-1)//2,o.p**(o.w+e))
    return R==0 or vp(R,o.p)%2==1


def compat(o,v):
    return (o.p!=v.p and scalar(o.clock(),v.clock()) and
            lift(o,v.clock()) and lift(v,o.clock()))


def domains(k,panel):
    anchor=(1,2*k)
    return {s:[o for o in options if lift(o,(1,1)) and
               scalar(o.clock(),anchor) and lift(o,anchor)]
            for s,options in panel.items()}


def verify_deletions(active,log):
    active={s:opts.copy() for s,opts in active.items()}
    for v,role in log:
        check(v in active[v.shift] and role!=v.shift,"valid deletion slot")
        check(all(not compat(v,o) for o in active[role]),"verified empty support")
        active[v.shift].remove(v)
    check(any(not opts for opts in active.values()),"no oriented transversal")


def solve_small(active):
    return [group for group in product(*active.values())
            if all(compat(o,v) for o,v in combinations(group,2))]


def native_panel():
    p211=branch(2,211,106,56,(2,53))
    p179=branch(2,179,89,32,(89,))
    p97843=branch(6,97843,48921,48645,(3,23,709))
    p107=branch(10,107,27,1,(3,))
    p1187=branch(10,1187,297,21,(3,11))
    p283=branch(10,283,141,42,(3,47))
    original={2:[p211,p211.reflect(),p179,p179.reflect()],
              6:[p97843,p97843.reflect()],
              10:[p107,p107.reflect(),p1187,p1187.reflect()]}
    repaired={**original,10:[*original[10],p283,p283.reflect()]}
    base=lcm(lam(11)[1],lam(23)[1])
    check(base==49044020354126606921105714113,"literal base modulus")
    verify_order(base,506,(2,11,23))
    check(lam(4,16)==(1,0) and lam(4,32)!=(1,0),"2-primary lift depth")
    check(lam(2,4)!=(1,0),"full order at 4")

    fixes=[(p211,56,0,92),(p179,32,0,37),(p97843,48645,0,47538),
           (p107,1,1,32),(p1187,275,-1,236),(p283,42,0,122)]
    expected=domains(506,repaired)
    for a in (0,1,2,4,8,16,50):
        k=11*23*2**(1 if a<2 else max(2,a-2))
        M=lcm(base,2**a)
        verify_order(M,k,(2,11,23))
        active=domains(k,original)
        check(active[6]==[p97843] and active[10]==[p107,p107.reflect(),p1187.reflect()],
              "anchor filtering for old panel")
        check(domains(k,repaired)==expected,"stable active domains")
        log=[(v,6) for v in active[10]]
        verify_deletions(active,log)
        S=solve_small(domains(k,repaired))
        check((p211,p97843,p283) in S and all(g[-1].p==283 for g in S),
              "actual selectable replacement")
        for o,phase,digit,unit in fixes:
            j,_=crt([(0,k),(phase,o.h),(digit,o.p)])
            check(lam(j,M)==(1,0) and res(o.shift,j,o.p**2)==unit*o.p,
                  "individual actual depth-one return")
            check(lam(2*o.h*o.p,o.p**2)==(1,0),"holds original residual digit")
        selected=(fixes[0],fixes[2],fixes[5])
        rows=[(0,k)] + [(b,o.h) for o,b,d,u in selected] + [(d,o.p) for o,b,d,u in selected]
        j,_=crt(rows)
        check(lam(j,M)==(1,0) and all(res(o.shift,j,o.p**2)==u*o.p for o,b,d,u in selected),
              "repaired actual full return")
        if a==0:
            check(j==8570971289038946172,"literal base common index")
    print("seven actual 2-power moduli: old options deleted, 283 repair depths 1,1,1")


def precision_control():
    o=branch(10,971,97,26,(97,))
    check(lam(26,2)==(1,0) and res(10,26,971**2)==355*971 and lift(o,(1,4)),
          "actual full return without the auxiliary clock")
    imposed=(1937,2*971**2)
    x,_=crt([o.clock(),imposed,(1,4)])
    check(x==2*26400516+1 and res(10,(x-1)//2,971**3)==772*971**2,
          "frozen even depth at imposed address")
    check(not lift(o,imposed),"unused clock must not be charged")
    print("971 precision control: optional original index restriction freezes even depth")


if __name__=="__main__":
    native_panel()
    precision_control()
