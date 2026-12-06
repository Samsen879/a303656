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


def K(q,s):
    d=s-18
    a,b=2,d
    for _ in range(q):
        a,b=b,d*b-49*a
    return a-2*7**q*power(q)[0]


def band(B,p,q,a):
    h=q**a
    check(prime(p) and prime(q) and p==2*h+1 and B<h<2*B
          and pow(15,(p-1)//2,p)==1,
          "first-band hypotheses")
    check(power(2*h,p)==ONE and power(2*h//q,p)!=ONE,"exact scalar order")
    return h


def append_coprime(a,m,b,n):
    check(gcd(m,n)==1,"CRT independence")
    return a+m*((b-a)*pow(m,-1,n)%n), m*n


B=122
M,k=native_small(B)
p2,p6=359,479
q2,q6=179,239
check(band(B,p2,q2,1)==q2 and band(B,p6,q6,1)==q6,"shared first band")
check(all(power(2*q,p*p)!=ONE for p,q in ((p2,q2),(p6,q6))), "unit lifts")
check(vp(K(q2,2),p2)>=2 and vp(K(q6,6),p6)>=2,"both trace gates")

j,D=0,k
for a,h in ((8,q2),(10,q6),(0,p2)):
    j,D=append_coprime(j,D,a,h)
j,lock=append_coprime(j,D,0,p6)
check(power(j,M)==power(lock,M)==ONE,"same literal full-return progression")
check(R(j,2,p2**2)==269*p2 and R(j,6,p6**2)==221*p6,"same two depth-one residuals")

# Preserve the first depth and the second scalar phase while changing the second depth.
u=(R(j+D,6,p6**2)//p6-R(j,6,p6**2)//p6)%p6
inv=pow(u,-1,p6)
j2=j+D*(-221*inv%p6)
r2=R(j2,6,p6**3)
check(r2%p6**2==0,"second-digit cancellation")
j3=j2+D*p6*(-(r2//p6**2)*inv%p6)
if R(j3,6,p6**4)==0:
    j3+=D*p6**2
check(power(j3,M)==ONE and R(j3,2,p2**2)==269*p2
      and vp(R(j3,6,p6**4),p6)==3,"exact depths one and three")
print("B=122: literal same M, exact (shift 2, shift 6) depths (1,1) and (1,3)")

B,p,q,a=12000000,41022299,29,5
h=band(B,p,q,a)
check(q**(a-1)<=B<q**a and pow(-13%p,(p-1)//2,p)==1
      and pow(21,(p-1)//2,p)==1,"quadratic conditions pass")
x,y=8355459,12155689
check(x+y+1==h and power(2*x+1,p)!=power(2*y+1,p),"distinct reciprocal branches")
check(R(x,6,p*p)==12953710*p and R(y,6,p*p)==21165681*p,
      "two actual off-return depth-one roots")
check(x%(h//q)!=0 and y%(h//q)!=0 and K(q,6)%p==2712734,
      "neither root reaches the native return")
check(-K(3,6)==4*17*23*107 and all(prime(p) for p in (17,23,107)),
      "complete q=3 support")
print("B=12000000: split first-band p=41022299 has two off-return depth-one roots")
print("Both quadratic conditions pass, but the native K29 residue is 2712734")
