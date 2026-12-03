from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**600, V**400
Q1, Q2 = 41, 73
# beta = 1/(96*SCALE) and b = 5/(768*SCALE).
assert Q2**8 < 2**8*V**5 < (2*Q1)**8
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2,isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def crt(base, step, value, modulus):
    return base+step*((value-base)*pow(step,-1,modulus) % modulus)


def optional_weight(s, t, q):
    a = s*s+t*t
    roots = {p: 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
             for p in PRIMES}
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += variables[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k,u in upper.items() if k != i)
        for i,value in correction.items()
    )
    assert brun < 0
    return -y[q]*brun*(1-F(roots[q],q))

def disk_count(row, j, y):
    Q, u, z0, w0 = row
    z, w = z0+j*Q, w0+j*u
    a = Q*Q+u*u
    a0 = a+F(36,a)-12
    return int(F((Q*z+u*w)**2,a) <= y-a0)



LO,HI=F(X-V**507,2),F(X+V**507,2)


def sq(v):
    return sum(x*x for x in v)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def legs(row):
    Q,u,z,w=row
    return (Q-w,u+z),(Q+w,u-z)


def row_at(c,d,t,u):
    Q=c*u+d
    z,rz=divmod(t*Q+6*c,d)
    w,rw=divmod(t*u+6,d)
    assert (rz,rw)==(0,0)
    return Q,u,z,w





def native_row(k,j):
    Q,u=11+216*k,8+216*k
    return Q,u,2+j*Q,2+j*u

def first_norm(row):
    Q,u,z,w=row
    return (Q-w)**2+(u+z)**2

def previous_index(f,end):
    lo,hi=0,1
    assert f(0)<end
    while f(hi)<=end:
        hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)<=end:
            lo=m
        else:
            hi=m
    return lo

def choose(phase,r,q,target):
    j={(73,0):154,(73,1):162,(73,3):270,
       (181,0):216,(181,1):108,(181,3):100}[phase,r]
    root=next(k for k in range(q)
              if (11+216*k)%q and (lambda m: m*(m+24)%q==0)(first_norm(native_row(k,j))))
    u0=crt(3,5,root,q)
    n=previous_index(lambda ix:first_norm(native_row(u0+5*q*ix,j)),target)
    row=native_row(u0+5*q*n,j)
    Q,u,z,w=row
    A=Q*Q+u*u
    m=first_norm(row)
    assert gcd(Q,u)==1 and Q*w-u*z==6
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,r)
    assert X//10**6<A<X//1000 and (Q+w)**2+(u-z)**2==m+24
    assert m*(m+24)%q==0 and 0<=target-m<H//100
    assert A+F(36,A)-12+H<LO
    return row,m,optional_weight(Q,u,q)

def linear_tent(t):
    return max(F(0),1-abs(t))

def exact_average(Z,m,a0):
    return max(F(0),min(Z+H,m)-max(Z,m-H,a0+H))/H

def one_native(phase,r,q):
    row,m,wt=choose(phase,r,q,X//2)
    Q,u,z,w=row
    assert Q%q and wt>0
    E=1080
    P=q*Q
    A=Q*Q+u*u
    a0=A+F(36,A)-12
    zc=-F(6*u,A)
    Z=m-H
    assert X//3<Z<Z+H<X and Z>a0+H
    assert [disk_count(row,0,t+H)-disk_count(row,0,t) for t in
            (m-H-F(1,7),m-H,m-F(1,7),m)]==[0,1,1,0]
    assert exact_average(Z,m,a0)==1
    assert exact_average(Z,m-H,a0)==exact_average(Z,m+H,a0)==0
    assert Q*w-u*z==6 and Q%1080==659 and u%1080==656
    zE=z%E
    nu=((z-zE)//E)%P
    assert nu%Q==(pow(E,-1,Q)*(-6*pow(u,-1,Q)-zE))%Q
    for n in (-2,0,3):
        zz=zE+E*(nu+P*n)
        ww,rem=divmod(6+u*zz,Q)
        assert not rem and Q*ww-u*zz==6
        m2=first_norm((Q,u,zz,ww))
        assert (m2%216,m2%5)==(phase,r) and m2*(m2+24)%q==0
    other=2*zc-z
    def norm(zz):
        return a0+F(A,Q*Q)*(zz-zc)**2
    assert norm(z)==norm(other)==m
    derivative=abs(F(2*A,Q*Q)*(z-zc))
    ell=F(H,derivative)
    d=ell/(E*P)
    assert d>0 and d<F(1,100)
    assert (other-z)**2>100*ell**2
    for center,other_center in ((F(z),other),(other,F(z))):
        for s in map(F,("-2","-1","-3/4","-1/2","0","1/2","3/4","1","2")):
            zz=center+s*ell
            mm=norm(zz)
            assert a0+F(A,Q*Q)*(zz-zc)**2==A+zz**2+((6+u*zz)/Q)**2-12
            tent=linear_tent((zz-center)/ell)+linear_tent((zz-other_center)/ell)
            assert tent==linear_tent(s)
            error=abs(exact_average(Z,mm,a0)-tent)
            if abs(s)<=1:
                assert error<=F(6*H,X)
            else:
                assert error==0
            assert error*wt<=F(6*H,X)*wt
    # At this finite native row the critical band is below the CRT cutoff.
    delta=F(H,q*X)
    assert 100/delta<P
    assert F(1,10000)*delta<d<100*delta

def arithmetic_scales():
    assert F(3,4)-F(2,3)==F(1,12)
    assert F(5,6)-F(2,3)==F(1,6)
    assert F(1,12)+F(1,87)/2 < F(1,6)
    # The phase-origin shift changes neither determinant norms nor
    # the primitive coordinates of genuine original representations.
    assert H**3==X**2

def main():
    arithmetic_scales()
    for phase in (73,181):
        for r in (0,1,3):
            one_native(phase,r,41)
        print(f"phase {phase}: three true residues, exact atoms, "
              "two signed tent branches, and the native CRT scale")
    print("PASS: critical H-average kernel and exact native weights")

if __name__=="__main__":
    main()
