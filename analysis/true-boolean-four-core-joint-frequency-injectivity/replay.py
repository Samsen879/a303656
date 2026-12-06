from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,T,J,M,P0,l = 2**120,2**72,2**128,432,432*343,131071,11
assert all(P0%d for d in range(2,isqrt(P0)+1))

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(A,B,b,exps,ps,n0,H7):
    c,d,e,f=exps
    s,t=A**c+B**d,A**e+B**f
    K=prod(ps)
    assert Z**5==X**3 and T**15==X**16 and prod(ps[1:])<=T<K
    assert K*ps[0]>Z*Z and gcd(t-s,K*l)==1 and 0<s<t<X
    assert all(p%4==3 and p**5>X for p in ps)
    for p in ps:
        assert (p-1)%P0==0 and P0*P0>p
        assert pow(2,p-1,p)==1
        assert gcd(pow(2,(p-1)//P0,p)-1,p)==1

    rs=tuple(p for p in ps if (n0-s)%p==0)
    qs=tuple(p for p in ps if (n0-t)%p==0)
    assert len(rs)==len(qs)==2 and prod((*rs,*qs))==K
    s0,t0=s,t
    if prod(rs)<prod(qs):
        rs,qs=qs,rs
        s0,t0=t,s
    x,y=rs
    R,Q=x*y,prod(qs)
    h=(t0-s0)//4
    assert Q<R and Q*Q>X and X**53<Q**100 and Q**50<X**27
    assert all(X**53<p**200 and p**100<X**27 for p in rs)
    assert (X*Q**4*x*y*y)**50<X**199
    assert (X*Q**3*x**3*y*y)**50<X**199

    D=M*l//4
    J0=(12*D*K+X-1)//X
    assert J0<min(x,y,*qs) and 2*J0*y<Q
    assert len({j*pow(p,-1,Q)%Q for p in rs
                for j in (-J0,-1,1,J0)})==8

    n=crt(crt(b,J,s0,R),J*R,t0,Q)
    n+=J*K*((X-n)//(J*K)+1)
    assert n==n0 and X<n<=2*X and local(n-s) and local(n-t)
    a=n%(M*l)
    v0=(a-s0)//4*pow(R,-1,D)%D
    r=(h*pow(R,-1,Q)-v0)*pow(D,-1,Q)%Q
    v=(n-s0)//(4*R)
    assert (v-v0-D*r)%(D*Q)==0
    assert (X-s0)//(4*R)<v<=(2*X-s0)//(4*R)
    xi=1-F(l,2)*((n-s)*(n-t)%l==0)
    w=(F(8,7)-F(H7[n%7],9))**-2

    yz=[(Z//(ps[0]*p),Z//(K//(ps[0]*p))) for p in ps[1:]]
    cap=max(min(a,b) for a,b in yz)
    tab={1:F(1)}
    for p in range(11,cap+1,4):
        if p!=l and h%p and all(p%d for d in range(3,isqrt(p)+1,2)):
            tab.update({d*p:g*F(2,p-2) for d,g in tab.items()
                        if d*p<=cap})
    def V(z):
        return sum(g for d,g in tab.items() if d<=z)
    C=[V(min(a//l,b))+V(min(a,b//l))
       +(F(2,l-2)-1)*V(min(a//l,b//l)) for a,b in yz]
    print(A,B,b,Q,J0,n%343,w*xi,yz,[c*10**6//1 for c in C])

replay(3,5,220,(41,33,33,41),
       (4304109499,4315119463,4322983723,4326129427),
       1428056216230616132961699010649753788,[0,2,2,1,2,1,1])
replay(7,13,4,(5,6,31,26),
       (4304109499,4315119463,4339236527,4375412123),
       2382805018087034177356007914479775828,[0,9,0,0,0,0,0])
