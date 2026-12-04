from math import gcd, isqrt, lcm, prod

ONE = (1,0)


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def power(j, m=0):
    def mul(a,b):
        x,y=a
        u,v=b
        z,w=x*u+15*y*v,x*v+y*u
        return (z%m,w%m) if m else (z,w)
    a,b=(4,1),ONE
    while j:
        if j&1:
            b=mul(b,a)
        a,j=mul(a,a),j//2
    return b


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def vp(x,p):
    check(x!=0, "finite valuation")
    e=0
    while x%p==0:
        x,e=x//p,e+1
    return e


def native_small(B):
    ps=[p for p in range(2,B+1) if prime(p)]
    components, orders=[],[]
    for p in ps:
        a,Q=0,1
        while Q*p<=B:
            a,Q=a+1,Q*p
        if p==2:
            m,t=2**(a+3),2**(a+1)
        else:
            t0=next(t for t in range(1,2*p+1) if power(t,p)==ONE)
            w=1
            while power(t0,p**(w+1))==ONE:
                w+=1
            extra=a-vp(t0,p)
            m,t=p**(w+extra),t0*p**extra
        check(power(t,m)==ONE and
              all(power(t//d,m)!=ONE for d in ps if t%d==0),
              ("native local order",p))
        components.append(m)
        orders.append(t)
    k=lcm(*orders)
    M=prod(components)
    check(k==2*lcm(*range(1,B+1)) and power(k,M)==ONE,
          "literal native modulus and exact full order")
    return M,k


def R(j,m):
    x,y=power(j,m)
    return (70*(x+3*y)**2+2)%m


def K(q):
    a,b=2,-16
    for _ in range(q):
        a,b=b,-16*b-49*a
    return a-2*7**q*power(q)[0]


def band(B,p,q,a):
    h=q**a
    check(prime(p) and prime(q) and p==2*h+1 and B<h<2*B
          and pow(15,(p-1)//2,p)==1,
          "first-band hypotheses")
    check(power(2*h,p)==ONE and power(2*h//q,p)!=ONE,"exact scalar order")
    return h


B,p,q=60,179,89
h=band(B,p,q,1)
M,k=native_small(B)
D=lcm(k,h)
check(h//gcd(k,h)==q and gcd(p,D)==1,"native local subgroup")
check(vp(K(q),p)==2 and power(2*h,p*p)!=ONE,"safe-prime membership and w=1")
j=k*(32*pow(k,-1,h)%h)
check(power(j,M)==ONE and R(j,p*p)==147*p,"first exact odd depth")
check((j,D)==(852782670500396389680326400,1724946765330347242762478400),
      "real root address and its step")
check(R(j+D,p*p)==101*p,"unit slope 133")
j3=j+D*(46+p*106)
check(power(j3,M)==ONE and R(j3,p**4)==97*p**3,"same full return, depth three")
print("B=60, p=179: same actual M; exact depths 1 and 3; K89 depth 2")

B,p,q=10000,39367,3
h=band(B,p,q,9)
k=2*lcm(*range(1,B+1))
check(h//gcd(k,h)==3 and K(3)==-2**3*3**6*29 and K(3)%p==27707,
      "q=3 cannot hit on the full return")
check(pow(-21%p,(p-1)//2,p)==1,"quadratic gate alone passes")
a,b=3056,16626
check(h//3==6561 and a%6561!=0 and b%6561!=0 and
      power(2*a+1,p)!=power(2*b+1,p),"two unrestricted roots, neither reachable")
check(R(a,p*p)==36815*p and R(b,p*p)==38186*p,"exact depth one off-return")
print("B=10000, p=39367: both unrestricted roots have depth 1, neither returns")
