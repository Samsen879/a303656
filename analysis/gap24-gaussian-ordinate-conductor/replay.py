from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 29, 41
# beta = 1/(96*SCALE) and b = 1/(176*SCALE) put both anchors in [X^b, 2 X^b).
assert Q2**11 < 2**11*V**6 < (2*Q1)**11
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



C0,C1=(1080,541),(2160,541)
N0,N1=1459081,4958281
K=221495040
R=961
while (R*1081)**20<=X**7:
    R*=1081
LO,HI=F(X-V**(84*SCALE),2),F(X+V**(84*SCALE),2)


def sq(v):
    x,y=v
    return x*x+y*y


def dot(v,w):
    return v[0]*w[0]+v[1]*w[1]


def cross(v,w):
    return v[0]*w[1]-v[1]*w[0]


def form(C,s,n):
    N=sq(C)
    return N*(n*n+R*R)+(s*s+F(-6-s*n,R)**2)/N-12


def field_gate(C,s,n,q,offset):
    invR=pow(R,-1,q)
    invN=pow(sq(C),-1,q)
    return (sq(C)*(n*n+R*R)+(s*s+((-6-s*n)*invR)**2)*invN-12+offset)%q==0


def private_roots(s,q,branch,first):
    ss=s-R*K
    hits0={n for n in range(q) if field_gate(C0,s,n,q,branch)}
    hits1={n for n in range(q) if field_gate(C1,ss,n,q,24-branch)}
    all0={n for n in range(q) if any(field_gate(C0,s,n,q,d) for d in (0,24))}
    all1={n for n in range(q) if any(field_gate(C1,ss,n,q,d) for d in (0,24))}
    return hits0-all1 if first else hits1-all0


def last_true(lo,hi,test):
    assert test(lo) and not test(hi) and lo<hi
    while hi-lo>1:
        mid=(lo+hi)//2
        if test(mid):
            lo=mid
        else:
            hi=mid
    return lo


def make_row(C,s,n):
    x,y=C
    Vv,rem=divmod(-6-s*n,R)
    assert rem==0
    bx,rx=divmod(x*s-y*Vv,sq(C))
    by,ry=divmod(y*s+x*Vv,sq(C))
    assert rx==ry==0
    return x*n-y*R,x*R+y*n,by,-bx


def check(row,phase,q,branch):
    Q,u,z,w=row
    a,B=(Q,u),(-w,z)
    m=sq(a)+sq(B)-12
    assert Q*w-u*z==6 and gcd(Q,u)==1 and 0<u<Q
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,3)
    assert F(X,10**6)<sq(a)<F(X,1000) and LO<m-H<m<HI
    assert (m+branch)%q==0 and (m+(24-branch))%q!=0
    def shifted(j):
        return (Q-w-j*u)**2+(u+z+j*Q)**2
    assert 0<F(cross(a,B),sq(a))<220
    assert shifted(-500)>HI+H and shifted(500)>HI+H
    assert [j for j in range(-499,500) if LO<=shifted(j)<=HI+H]==[0]
    def activity(Y):
        return disk_count(row,0,Y+H)-disk_count(row,0,Y)
    assert [activity(t) for t in (m-H-F(1,2),m-H,m-F(1,2),m)]==[0,1,1,0]
    assert sq(a)+F(36,sq(a))-12+H<LO
    return a,B,m,optional_weight(Q,u,q)


def gaussian_gcd(a,b):
    while b!=(0,0):
        n=sq(b)
        x,y=round(F(dot(a,b),n)),round(F(cross(b,a),n))
        a,b=b,(a[0]-x*b[0]+y*b[1],a[1]-x*b[1]-y*b[0])
    return a


def fixture(phase,j,branch):
    assert sq(C0)==N0 and sq(C1)==N1 and K%1080==0
    sbase,sstep=541*(2+659*j)%1080,1080
    for mod,root in ((N0,1),(N1,1+R*K),(31*1081,1)):
        sbase=crt(sbase,sstep,root,mod)
        sstep*=mod
    for q,first in ((Q1,True),(Q2,False)):
        chosen=next(s for s in range(q) if private_roots(s,q,branch,first))
        sbase=crt(sbase,sstep,chosen,q)
        sstep*=q
    def leading(N,t):
        return N+F(t*t,R*R*N)
    def test(t):
        l0,l1=leading(N0,t),leading(N1,t+R*K)
        return F(l1-l0,l0)>=F(2*H,3*X)
    T=last_true(R*N0*175,R*N0*185,test)
    s=sbase+sstep*((-T-sbase)//sstep)
    ss=s-R*K
    nbase,nstep=656,1080
    for p,residue in ((R,-6*pow(s,-1,R)),):
        nbase=crt(nbase,nstep,residue,p)
        nstep*=p
    for C,sx in ((C0,s),(C1,ss)):
        x,y=C
        N=sq(C)
        vv=-sx*y*pow(x,-1,N)%N
        target=(-6-R*vv)*pow(sx,-1,N)%N
        nbase=crt(nbase,nstep,target,N)
        nstep*=N
    for q,first in ((Q1,True),(Q2,False)):
        target=min(private_roots(s,q,branch,first))
        nbase=crt(nbase,nstep,target,q)
        nstep*=q
    n0=last_true(0,isqrt(X),lambda n: form(C0,s,n)<=X//2)
    n=nbase+nstep*((n0-nbase)//nstep)
    row0,row1=make_row(C0,s,n),make_row(C1,ss,n)
    a,B,m,W=check(row0,phase,Q1,branch)
    aa,BB,mm,WW=check(row1,phase,Q2,24-branch)
    assert (mm*(mm+24))%Q1!=0 and (m*(m+24))%Q2!=0
    assert H//4<mm-m<H//2 and sq(aa)-sq(a)>X//10**6
    assert gcd(n,R)==1
    assert tuple(y-x for x,y in zip(a,aa))==(1080*n,1080*R)
    assert sq((n,R))**8>X
    db=tuple(y-x for x,y in zip(B,BB))
    content=gcd(*db)
    assert (sq(db)//(content*content))**8>X
    assert gcd(a[0],aa[0])<=541 and (aa[0]-a[0])**2>X//10**6
    def legs(a,B):
        return [tuple(x+y for x,y in zip(a,B)),tuple(x-y for x,y in zip(a,B))]
    for i,jj in [(a,aa)]+[(i,jj) for i in legs(a,B) for jj in legs(aa,BB)]:
        assert 10*abs(cross(i,jj))>abs(dot(i,jj))
    ell,ellp=cross(a,B),cross(aa,BB)
    delta=ellp-ell
    assert delta==K*sq((n,R))
    D=sq((-6,ell))
    G=gcd(D,delta)
    assert G%sq((n,R))==0 and G**2>X and abs(delta)//G<=K
    gg=sq(gaussian_gcd((-6,ell),(-6,ellp)))
    common=gcd(6,ell)
    assert gg==gcd(delta,common)*gcd(delta,D//common) and G<=gg<=6*G
    assert W*WW*F(H-(mm-m),HI-LO)>0
    assert min(m-F(1,2),HI)-max(mm-H+F(1,2),LO)==H-(mm-m)-1


for phase,j in ((73,270),(181,100)):
    for branch in (0,24):
        fixture(phase,j,branch)
    print(f"phase {phase}: private anchors, two large primitive displacements, "
          "common conductor and middle sharp overlap passed")

# A fixed-content test shows Gaussian norm and rational conductor can differ.
test=gaussian_gcd((-6,6),(-6,9))
assert sq(test)==9 and gcd(36+6**2,9-6)==3
assert F(1,3)<F(7,20) and F(7,20)+F(2,87)<F(3,8)
discriminant=N0*N1*(K*K+(N1-N0)**2)
assert discriminant%31==12 and 12 not in {a*a%31 for a in range(31)}
print("PASS: exact Gaussian conductor, Smith factors and both physical atoms")
