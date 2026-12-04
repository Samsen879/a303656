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


def R(j,s,m):
    x,y=power(j,m)
    return (70*(x+3*y)**2+4-s)%m


def K(m,s):
    trace=s-18
    c,d=2,trace
    for _ in range(m):
        c,d=d,trace*d-49*c
    return c-2*7**m*power(m)[0]


def append(a,m,b,n):
    check(gcd(m,n)==1,"coprime CRT")
    return a+m*((b-a)*pow(m,-1,n)%n),m*n


def prime_power(n,q):
    if n<=1:
        return False
    while n%q==0:
        n//=q
    return n==1


def check_factor(s,m,f):
    check(all(prime(p) for p in f) and prod(p**e for p,e in f.items())==-K(m,s),
          ("complete trace factorization",s,m))


F3={2:{2:3,3:6,29:1},6:{2:2,17:1,23:1,107:1},10:{2:6,5:1,521:1}}
F5={2:{2:3,3:2,11:2,79:1,739:1},6:{2:2,17:1,7475701:1},
    10:{2:6,379:1,20959:1}}
F9={2:{2:3,3:8,29:1,11321:1,272141:1},
    6:{2:2,17:1,23:1,107:1,28023077629:1},
    10:{2:6,5:1,521:1,51769:1,543349:1}}
for m,F in ((3,F3),(5,F5),(9,F9)):
    for s,f in F.items():
        check_factor(s,m,f)
        q=5 if m==5 else 3
        hit={p for p in f if p%4==3 and prime_power((p-1)//2,q)}
        check(hit==({11} if (m,s)==(5,2) else set()),"split shape exclusions")
check({(s,p) for s,f in F3.items() for p in f
       if p%4==3 and prime_power((p+1)//4,3)}=={(6,107)},
      "unique nonsplit q=3 case")
print("Exact K3, K5 and K9 supports: PASS")

B=60
M,k=native_small(B)
t,D=0,1
rows=((2,179,89,89,32,37),(10,331,83,166,70,52))
for s,p,q,h,a,d in rows:
    check(prime(p) and prime(q) and B<q<2*B and
          p==(2*q+1 if s==2 else 4*q-1), "two-band shape")
    check(power(2*h,p)==ONE and power(2*h//q,p)!=ONE and
          (s==2 or power(h,p)!=ONE), "exact scalar order")
    if s==10:
        check(pow(15,(p-1)//2,p)==p-1,"real nonsplit")
    check(power(2*h,p*p)!=ONE and power(2*h*p,p*p)==ONE and K(q,s)%p==0,
          "scalar gate and lift")
    t,D=append(t,D,a*pow(k,-1,q)%q,q)
    t,D=append(t,D,0,p)
j=k*t
check(power(j,M)==power(k*D,M)==ONE, "one actual modulus")
for s,p,q,h,a,d in rows:
    check(j%h==a and j%p==0 and R(j,s,p*p)==d*p,"exact joint depth one")
print("B=60, same actual full return; shifts 2 and 10, p=179,331, digits 37,52")
print("return parameter and step:",t,D)

B,p,h,q=20,107,27,3
M,k=native_small(B)
j=k*p*((18//9)*pow(k*p//9,-1,q)%q)
check(power(2*h,p)==ONE and power(2*h//q,p)!=ONE and j%h==18 and
      power(j,M)==ONE and R(j,6,p*p)==16*p, "exceptional q=3 native witness")
print("B=20, p=107: exceptional nonsplit q=3 shift-6 depth one")

p,h,q=499,250,5
check(all(prime(p) for p in (251,499)) and power(250,251)==ONE and
      power(50,251)!=ONE and power(2*h,p)==ONE and power(2*h//q,p)!=ONE,
      "both q=5 shapes have exact q-depth")
check(pow(15,(251-1)//2,251)==1 and pow(15,(p-1)//2,p)==p-1 and
      pow(7,(p-1)//2,p)==p-1, "the next-band shift-2 character gate")
check(tuple(K(5,s)%251 for s in (2,6,10))==(84,122,171)
      and K(5,2)%p==458 and R(p*(180*pow(p,-1,h)%h),2,p*p)==284*p,
      "B=80: shared raw shape, no native shift-2 hit at either prime")
print("B=80, p=251 and 499: shared q=5 shape, but native residue gates fail")

p=8191
check(prime(p) and pow(15,(p-1)//2,p)==p-1 and
      power(4096,p)==ONE and power(2048,p)!=ONE,
      "Mersenne shape, exact scalar order 2048 below the missing factor")
B=1500
check(4*B-1<p<8*B-1 and 2*lcm(*range(1,B+1))%2048==0,
      "actual tower dyadic countercontrol")
print("B=1500, p=8191: nonsplit Mersenne shape but scalar order stays in k")
