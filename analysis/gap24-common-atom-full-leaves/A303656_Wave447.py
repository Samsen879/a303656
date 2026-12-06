#!/usr/bin/env python3
"""Independent #3207 native and signed-endpoint checks."""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod
from itertools import product

v = 337
X,H,K,D = (v**i for i in (96,64,32,84))
E = 1080
g,b = 2162161,2160
ng = g*g+b*b
q,qp = 29,41
lam = F(1,v**6)
assert v**6 < q**11 < qp**11 < 2**11*v**6


def orig(Q,j):
    u=Q-3
    z,w=2+j*Q,2+j*u
    return (Q-w,u+z),(Q+w,u-z)


def divide(a,h):
    n=g*a+b*h
    k=g*h-b*a
    assert n%ng==k%ng==0
    return n//ng,k//ng


def twisted(a,h):
    u,w=divide(a,h)
    return g*u+b*w,-b*u+g*w


def crt(classes):
    M=prod(m for r,m in classes)
    return sum(r*(M//m)*pow(M//m,-1,m) for r,m in classes)%M,M


def norm(z):
    return sum(a*a for a in z)


def locate(j):
    def div_im(Q):
        a,h=orig(Q,j)[0]
        return (g*h-b*a)%ng
    slope=(div_im(1)-div_im(0))%ng
    q_gauss=(-div_im(0)*pow(slope,-1,ng))%ng
    def bad(p,Q):
        a,h=orig(Q,j)[0]
        c,_=orig(Q,j)[1]
        num=(g*g-b*b)*a+2*g*b*h
        return (num+ng*c)%(p)
    def mark(p):
        return max(Q for Q in range(1,p) if norm(orig(Q,j)[0])%p==0 and bad(p,Q))
    rem,step=crt(((659,E),(q_gauss,ng),(mark(q),q),(mark(qp),qp)))
    def f(i):
        return norm(orig(i,j)[0])
    cc=f(0)
    bb=(f(1)-f(-1))//2
    aa=f(1)-cc-bb
    target=X//2
    root=(-bb+isqrt(bb*bb+4*aa*(target-cc)))//(2*aa)
    Q=rem+step*((root-rem)//step)
    assert f(Q)<=target<f(Q+step)
    (a,h),(c,d)=orig(Q,j)
    ap,hp=twisted(a,h)
    assert norm((ap,hp))==norm((a,h))
    assert (ap-a)%(2*E)==(hp-h)%(2*E)==0
    up=(hp+d)//2
    wp=(c-ap)//2
    row1=(Q,Q-3,2+j*Q,2+j*(Q-3))
    row2=((ap+c)//2,up,(hp-d)//2,wp)
    return row1,row2,f(Q)


def physical(row,s=0):
    Q,u,z,w=row
    return (Q-w-s*u)**2+(u+z+s*Q)**2


def later(row,s=0):
    Q,u,z,w=row
    return (Q+w+s*u)**2+(u-z-s*Q)**2


def base(row,phase):
    return [s for s in range(E) if physical(row,s)%216==phase and physical(row,s)%5==3]


def mark_weight(row,p0):
    primes=[p for p in range(5,v+1,4) if all(p%d for d in range(2,isqrt(p)+1))]
    groups=defaultdict(list)
    r={}
    for p in primes:
        j=0
        while p**(2**(j+1))<=v:
            j+=1
        groups[j].append(p)
        r[p]=sum(physical(row,s)*later(row,s)%p==0 for s in range(p))
    def y(p):
        return F(p+1,2*p-1)
    factors,tail={},{}
    for j,pp in groups.items():
        eps=int(p0 in pp)
        cap=13+2*j-eps
        poly=[F(1)]
        for p in pp:
            if p==p0:
                continue
            a=-y(p)*F(r[p],p)
            poly=[1]+[co+(a*pre) for pre,co in zip(poly,poly[1:]+[F(0)])]
        poly += [F(0)]*max(0,cap+1-len(poly))
        factors[j]=(-1)**eps*sum(poly[:cap])
        tail[j]=(-1)**cap*poly[cap]
    c=prod(factors.values())-sum(tail[j]*prod(factors[i] for i in factors if i!=j) for j in factors)
    return -y(p0)*c*(1-F(r[p0],p0))


def shape(row):
    Q,u,z,w=row
    A=Q*Q+u*u
    return A,F(A)+F(36,A)-12


def freq(row,p,m):
    A,a0=shape(row)
    h2=4*E*E*p*p*F(9,20)**2*A*(m-a0)/H**2
    h0=isqrt(floor(h2/E**2))
    for k in range(h0,h0+5):
        if k%p:
            return E*k
    raise AssertionError("private mark should survive")


def sgn(a,b,r2):
    # sign of a-b*sqrt(r2), where b is nonnegative
    if a<0:
        return -1
    x=a*a-b*b*r2
    return (x>0)-(x<0)


def leaf(x,y,r2,margin):
    a=c=F(0)
    side=F(16)
    while True:
        assert sgn(a-margin*side,c+side,r2)<0
        assert sgn(a+side+margin*side,c,r2)>0
        if lam<=side<2*lam:
            return a,c,side
        side/=2
        a+=side*(x>=a+side)
        c+=side*(y>=c+side)


def sum_mark_nonzero(row,p):
    roots=[s for s in range(p) if physical(row,s)*later(row,s)%p==0]
    assert 0 in roots and 0<len(roots)<=4
    # An indicator of a proper nonempty set cannot have zero Fourier
    # value at a nonzero frequency modulo this prime: Phi_p is minimal.
    return roots


def cut_count(row,p,phase,lo,hi):
    # Adjacent positive shift values straddle the entire tested window.
    return sum(lo < physical(row,s) <= hi and
               physical(row,s)%216==phase and physical(row,s)%5==3 and
               physical(row,s)*later(row,s)%p==0 for s in range(-1,2))


def packet(phase,j):
    left,right,m=locate(j)
    d=gcd(left[0],right[0])
    assert d and b*(b*(3*j-2)+g)%d==0
    assert right[0]-left[0]>v**46
    lo,hi=F(m)-F(D,2),F(m)+F(D,2)
    assert X//3<lo<m-H<m<hi<X
    a,ap=shape(left),shape(right)
    assert F(X,10**8)<ap[1]-a[1]<F(X,1000)
    assert gcd(left[0]*right[0],q*qp)==1
    for row,p in zip((left,right),(q,qp),strict=True):
        Q,u,z,w=row
        assert (Q%E,u%E)==(659,656)
        assert 0<u<Q and Q*w-u*z==6 and gcd(Q,u)==1 and Q*z+u*w>0
        A,a0=shape(row)
        assert F(X,10**6)<A<F(X,1000)
        assert physical(row)==m and later(row)==m+24
        assert physical(row,-1)<lo<hi+H<physical(row,1)
        assert m%216==phase and m%5==3 and m%p==0
        assert len(base(row,phase))==4 and 0 in base(row,phase)
        assert mark_weight(row,p)>0 and sum_mark_nonzero(row,p)
        starts=(F(m-H)-F(1,3),m-H,F(m)-F(1,3),m)
        assert [cut_count(row,p,phase,Z,Z+H) for Z in starts]==[0,1,1,0]
        for mu,bound,side in ((F(2,5),700,1),(F(1,2),1100,-1)):
            qscale=(2*E*v**16*mu)**2*A*(m-a0)/(H*H*Q*Q)
            assert side*(qscale-bound**2)>0
        assert Q//d>F(1100*p*Q,v**16)

        # For the common lift, q*theta crosses its exact singular point.
        z0=z%E
        lift=(z-z0)//E
        # Exact projected integer prefix at each real endpoint.
        def threshold(Y):
            r2=F(Q*Q)*(A*(Y+12-A)-36)
            return ((isqrt(floor(r2))-6*u)//A-z0)//E
        assert threshold(m)==lift and threshold(F(m)-F(1,3))==lift-1
        assert (lift-threshold(m))%Q==0
        assert (lift-threshold(F(m)-F(1,3)))%Q==1

    h,hp=freq(left,q,m),freq(right,qp,m)
    x,y=F(h,q*K),F(hp,qp*K)
    leaves=set()
    for i,ip in product((0,1),repeat=2):
        def ratio(Z):
            return F(a[0]*(Z+i*H-a[1]),ap[0]*(Z+ip*H-ap[1]))
        r2=ratio(m)
        assert min(ratio(lo),ratio(hi),r2)>F(1,16)
        assert max(2*abs(ratio(lo)-r2),2*abs(ratio(hi)-r2))<lam
        # Check both the antecedent acceptance margin and the larger one
        # used in the #3207 author fixture.
        for margin in (8,32):
            leaves.add(leaf(x,y,r2,margin))
    assert len(leaves)==1
    ca,cb,width=next(iter(leaves))
    for n,p,t,start,row in ((left[0]//d,q,h,ca,left),(right[0]//d,qp,hp,cb,right)):
        first,last=ceil(start*p*K),ceil((start+width)*p*K)-1
        assert n>last and first<=t<=last and t%p
        Q=row[0]
        assert F(700,v**16)<F(first,p*Q)<F(last,p*Q)<F(1100,v**16)
        def multiples(l,r,m):
            return r//m-(l-1)//m
        count=last-first+1-multiples(first,last,p)
        if p==q:
            cut=first+v**3
            cut_end=cut+v**3-1
            assert cut_end<last and not cut<=t<=cut_end
            # Its normalized width is within a #3155 single-bin width.
            assert (cut_end-cut+1)*v**48 <= v**6*Q
            count -= v**3-multiples(cut,cut_end,p)
        assert count>p*K*width/3

    s,t=m-H,m
    def J(a,b):
        return (min(a,b)-lo)*(hi-max(a,b))/D**2
    signed=J(s,s)-J(s,t)-J(t,s)+J(t,t)
    assert signed==F(H,D)*(1-F(H,D))>0
    assert J(s,s)+J(s,t)+J(t,s)+J(t,t)!=signed
    print("phase, anchors, gcd, positive overlap, endpoint counts:",phase,(q,qp),d,
          "[2/5,1/2]",[0,1,1,0])


def nohit(phase):
    Q0,step=crt(((659,E),(1,q),(1,qp)))
    Q=Q0+step*((v**48//100-Q0)//step)
    Qp=2*Q-659
    center=F(X,2)
    for pivot,j in ((Q,50),(Qp,25)):
        row=(pivot,pivot-3,2,2)
        assert physical(row,j-F(1,4))<center-F(D,2)
        assert physical(row,j+F(1,4))>center+F(D,2)+H
        assert j not in base(row,phase)
    # All four choices remain strictly separated from base-phase shifts.
    print("phase, no-hit midpoint shift controls:",phase,(50,25))


# Exact exponent checks for the leaf errors, no-hit quotient projection,
# and the strongest old-band component count.
assert F(2,3)-F(7,8)==-F(5,24)
assert F(7,8)-F(2,3)+F(1,16)==F(13,48)
assert F(2,3)+F(2,200)-1+F(2,16)+F(1,400)<0
assert (F(7,8)-F(2,3)+F(1,16))/2-F(1,4)<0
assert F(7,8)-F(1,3)+F(1,16)-F(5,6)==-F(11,48)
assert F(2,12)-F(11,48)==-F(1,16)
for phase,j in ((73,370),(181,100)):
    packet(phase,j)
    nohit(phase)
print("PASS: native independent controls and signed complete-leaf accounting")
