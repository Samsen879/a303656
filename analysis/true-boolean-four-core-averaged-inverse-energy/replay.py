from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,T,J,M,l = 2**60,2**36,2**64,432,432*343,11
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)
def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(A,B,B0,exps,rs,qs,n0,H):
    c,d,e,f=exps
    s,t=A**c+B**d,A**e+B**f
    x,y=rs
    R,Q,K=x*y,prod(qs),prod((*rs,*qs))
    h=(t-s)//4
    D=M//4
    assert Z**5==X**3 and T**15==X**16
    assert X**508<Q**1000<X**509 and X<Q**2 and Q<R
    assert all(X**2795<p**10000<X**2798 for p in rs)
    assert (Q**5*x**2*y**3)**250<X**999
    assert (Q**4*x**4*y**3)**250<X**999
    ps=sorted((*rs,*qs))
    assert prod(ps[1:])<T<K and K*ps[0]>Z*Z
    assert all(p**5>X and p%4==3 and prime(p) for p in ps)
    assert gcd(h,l*K)==1 and gcd(K,l*M)==1 and 0<s<t<X

    n=crt(crt(B0,J,s,R),J*R,t,Q)
    n+=J*K*((X-n)//(J*K)+1)
    assert n==n0 and X<n<=2*X and local(n-s) and local(n-t)

    def w(a):
        return (F(8,7)-F(H[a%7],9))**-2
    def xi(a):
        return 1-F(l,2)*((a-s)*(a-t)%l==0)

    lo,hi=(X-s)//(4*R),(2*X-s)//(4*R)
    actual=0
    for b in range(B0,M,J):
        if not (local(b-s) and local(b-t)):
            continue
        assert (b-s)%4==0
        v0=(b-s)//4*pow(R,-1,D)%D
        vals=[xi(s+4*R*j) for j in range(l)]
        assert sum(vals)==0
        for j,z in enumerate(vals):
            v=crt(v0,D,j,l)
            dd=D*l
            r=(h*pow(R,-1,Q)-v)*pow(dd,-1,Q)%Q
            vv=v+dd*r
            assert (R*vv-h)%Q==0 and vv%dd==v
            actual+=w(b)*z*((hi-vv)//(dd*Q)-(lo-vv)//(dd*Q))
    assert actual==w(n)*xi(n)

    yz=[(Z//(ps[0]*p),Z//(K//(ps[0]*p))) for p in ps[1:]]
    cap=max(min(a,b) for a,b in yz)
    tab={1:F(1)}
    for p in range(11,cap+1,4):
        if p!=l and h%p and prime(p):
            tab.update({d*p:f*F(2,p-2) for d,f in tab.items() if d*p<=cap})
    def V(u):
        return sum(f for d,f in tab.items() if d<=u)
    C=[V(min(a//l,b))+V(min(a,b//l))
       +(F(2,l-2)-1)*V(min(a//l,b//l)) for a,b in yz]
    assert min(C)<max(C)
    print(A,B,B0,Q,n%343,actual,yz,[str(z) for z in C])

replay(3,5,220,(3,3,7,3),(111767,112199),(38903,39019),
       1610177221378757020,[0,2,2,1,2,1,1])
replay(7,13,4,(1,2,5,2),(111791,112643),(38891,39019),
       1769090274435571780,[0,9,0,0,0,0,0])
