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
F9={2:{2:3,3:8,29:1,11321:1,272141:1},
    6:{2:2,17:1,23:1,107:1,28023077629:1},
    10:{2:6,5:1,521:1,51769:1,543349:1}}
for m,F in ((3,F3),(9,F9)):
    for s,f in F.items():
        check_factor(s,m,f)
        check(not any(p%4==3 and prime_power((p-1)//2,3) for p in f),
              "all split q=3 shapes excluded")
print("Exact split K3 and K9 supports: PASS")

def shape(B,p,q,factor,h):
    check(prime(p) and prime(q) and p==2*factor*q+1 and
          4*B-1<p<8*B-1 and pow(15,(p-1)//2,p)==1,"split second band")
    check(power(2*h,p)==ONE and
          all(power(2*h//d,p)!=ONE for d in (3,q) if h%d==0),
          "exact scalar order")


# The cofactor-3 branch with a genuine cubic gate.
B,p,q=14,103,17
shape(B,p,q,3,q)
r=pow(15,(p+1)//4,p)
l=(4+r)%p
beta=(-8+r)*pow(7,-1,p)%p
check(r*r%p==15 and pow(beta*pow(l,-1,p)%p,(p-1)//2,p)==1,
      "quadratic character passes")
check((pow(l,q,p),pow(beta,q,p),K(q,2)%p)==(102,47,35),
      "cubic gate rejects")
B,p,q=40,283,47
shape(B,p,q,3,3*q)
M,k=native_small(B)
j=k*p*(42*pow(k*p,-1,q)%q)
check(power(j,M)==ONE and j%141==42 and R(j,10,p*p)==122*p
      and K(q,10)%p==0,"cofactor-3 positive actual return")
print("p=103 fails cubic test; B=40, p=283, scalar order 141, shift 10 depth 1")

# A first-band witness prime is the second-band order prime.
B=122
M,k=native_small(B)
p,q,P=359,179,719
shape(B,P,p,1,p)
check(prime(p) and prime(q) and p==2*q+1 and B<q<2*B
      and pow(15,(p-1)//2,p)==1 and power(2*q,p)==ONE and power(2,p)!=ONE,
      "first-band candidate")
check(power(2*q,p*p)!=ONE and power(2*p,P*P)!=ONE, "both w=1")
bad=[]
for a in (8,170):
    v=R(a,2,p*p)//p
    check(R(a,2,p)==0, "first root")
    slope=(R(a+q,2,p*p)//p-v)%p
    bad.append((a-q*v*pow(slope,-1,p))%p)
for a in (9,349):
    check(R(a,10,P)==0,"second root")
check(power(17,p)!=power(341,p) and power(19,P)!=power(699,P),
      "two distinct trace roots on each orbit")
check(bad==[303,55] and set(bad).isdisjoint({9,349}),"cross-band conflict")

def append_coprime(a,m,b,n):
    check(gcd(m,n)==1,"coprime parameter locks")
    return a+m*((b-a)*pow(m,-1,n)%n),m*n


t,D=0,1
for a,m in ((8,q),(9,p),(0,P)):
    t,D=append_coprime(t,D,a*pow(k,-1,m)%m,m)
j=k*t
check((t,D)==(40924042,46203659) and power(j,M)==power(k*D,M)==ONE,
      "literal common full return")
check(R(j,2,p*p)==293*p and R(j,10,P*P)==301*P, "joint depth (1,1)")
j=k*9885800
check(j%q==8 and j%p==303 and power(j,M)==ONE and R(j,2,p**4)==11*p**3,
      "first depth three individually on the same native modulus")
print("B=122, p=359 and 719: joint (1,1); exact (3,1) impossible for this pair")
