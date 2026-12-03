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
              if (lambda m: m*(m+24)%q==0)(first_norm(native_row(k,j))))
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

def shared_gate(phase,q,shared):
    k0=(V**300//100-11)//216
    residue=crt(3,5,-11*pow(216,-1,q)%q,q)
    k=k0+(residue-k0)%(5*q)+(0 if shared else 5)
    Q,u,_,_=native_row(k,0)
    A=Q*Q+u*u
    assert bool(Q%q==0)==shared and X//10**6<A<X//1000
    P=1080*q
    a,b=Q%P,u%P
    def mmod(j):
        return ((a-2-j*b)**2+(b+2+j*a)**2)%P
    C=sum(mmod(j)%216==phase for j in range(216))
    anchor=sum(mmod(j)*(mmod(j)+24)%q==0 for j in range(q))
    formula=4-2*(A%q==0)-((A-6)%q==0)-((A+6)%q==0)
    assert C>0 and anchor==formula
    hist={0:0,1:0,3:0}
    example=None
    for j in range(P):
        m=mmod(j)
        if m%216==phase and m*(m+24)%q==0:
            hist[m%5]+=1
            example=j
    assert hist=={r:C*anchor*n for r,n in ((0,2),(1,2),(3,1))}
    assert example is not None
    if shared:
        _,_,z,w=native_row(k,example)
        z0,w0=z%1080,w%q
        assert set((2+j*Q)%q for j in range(q))=={2}
        assert len({(2+j*u)%q for j in range(q)})==q
        M=q*Q
        zprime=(z-z0)//1080
        rhs=pow(1080,-1,M)*((Q*w0-6)*pow(u,-1,M)-z0)%M
        assert zprime%M==rhs and gcd(Q*w0-6,M)==gcd(6,M)

def real_atom_and_fubini(phase):
    data=[]
    for r in (0,1,3):
        data += [choose(phase,r,41,LO+H//2),
                 choose(phase,r,73,X//2),
                 choose(phase,r,41,HI+H//2)]
    # The actual interval is shorter than the previous power threshold.
    assert HI-LO==V**507 and (HI-LO)**20<X**17
    clipped=[max(F(0),min(HI,m)-max(LO,m-H)) for _,m,_ in data]
    assert sum(0<t<H for t in clipped)==6 and sum(t==H for t in clipped)==3
    cuts=sorted({F(0),F(H),*(a for _,m,_ in data
                             for a in (m-LO,m-HI) if 0<a<H)})
    for power in (1,2):
        direct=sum(length*wt**power for (_,_,wt),length in zip(data,clipped))
        shifted=F(0)
        for lo,hi in zip(cuts,cuts[1:]):
            s=(lo+hi)/2
            shifted+=(hi-lo)*sum(wt**power for _,m,wt in data if LO+s<m<=HI+s)
        assert direct==shifted and direct>0
    for row,m,_ in data[1::3]:
        Q,u,_,_=row
        A=Q*Q+u*u
        def active(Z):
            return (LO<=Z<=HI and A+F(36,A)-12+H<=Z
                    and disk_count(row,0,Z+H)-disk_count(row,0,Z)==1)
        assert [active(z) for z in (m-H-F(1,7),m-H,m-F(1,7),m)]==[
            False,True,True,False]

def divisor_budget():
    N=4096
    T=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d):
            T[n]+=1
    d4=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d):
            d4[n]+=T[d]*T[n//d]
    assert all(T[n]**2<=d4[n] for n in range(1,N+1))
    for q in (41,73):
        assert sum(T[Q]**2 for Q in range(q,N+1,q))<=4*sum(T[n]**2 for n in range(1,N//q+1))
        K=isqrt((V**100)//q)+1
        assert q*(K-1)**2<V**100<=q*K*K and q*K*K<4*V**100
    assert F(169,200)-F(5,6)-F(1,87)==F(1,5800)
    assert F(17,20)-F(169,200)==F(1,200)

def main():
    divisor_budget()
    for phase in (73,181):
        for q in (41,73):
            shared_gate(phase,q,False)
            shared_gate(phase,q,True)
        real_atom_and_fubini(phase)
        print(f"phase {phase}: all three residues, shared companion digits, "
              "first and square weights across the shorter real start interval")
    print("PASS: divisor budget, exact Fubini, and both original time atoms")

if __name__=="__main__":
    main()
