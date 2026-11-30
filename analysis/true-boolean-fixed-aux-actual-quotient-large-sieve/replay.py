from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,T,J,M,Q0,l = 2**180,2**108,2**192,432,432*343,2147483647,11
assert all(Q0%d for d in range(2,isqrt(Q0)+1))

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(A,B,B0,exps,ps,iq,n0,hist):
    c,d,e,f=exps
    s,t=A**c+B**d,A**e+B**f
    q=ps[iq]
    K=prod(ps)
    R=K//q
    s0,t0=(t,s) if (n0-s)%q==0 else (s,t)
    h=(t0-s0)//4
    assert Z**5==X**3 and T**15==X**16 and 0<s<t<X
    assert prod(ps[1:])<=T<K and K*ps[0]>Z*Z
    assert 8*q**3<=K and q**20<=X**7
    assert gcd(h,l*K)==1 and gcd(l,M*K)==1
    for p in ps:
        assert p%4==3 and p**5>X and Q0*Q0>p and (p-1)%Q0==0
        assert pow(2,p-1,p)==1
        assert gcd(pow(2,(p-1)//Q0,p)-1,p)==1

    n=crt(crt(B0,J,s0,R),J*R,t0,q)
    n+=J*K*((X-n)//(J*K)+1)
    assert n==n0 and X<n<=2*X and local(n-s) and local(n-t)

    def w(n):
        return (F(8,7)-F(hist[n%7],9))**-2
    def xi(n):
        return 1-F(l,2)*((n-s)*(n-t)%l==0)

    D=M//4
    lo,hi=(X-s0)//(4*R),(2*X-s0)//(4*R)
    def size(r,m):
        return (hi-r)//m-(lo-r)//m
    rq=h*pow(R,-1,q)%q
    actual=principal=0
    for b in range(B0,M,J):
        if not (local(b-s) and local(b-t)):
            continue
        assert (b-s0)%4==0
        v0=(b-s0)//4*pow(R,-1,D)%D
        vals=[xi(s0+4*R*j) for j in range(l)]
        assert sum(vals)==0
        for j,x in enumerate(vals):
            u=crt(v0,D,j,l)
            c0=size(u,D*l)
            cu=size(crt(u,D*l,0,q),D*l*q)
            ch=size(crt(u,D*l,rq,q),D*l*q)
            actual+=w(b)*x*ch
            principal+=w(b)*x*F(c0-cu,q-1)
    assert actual==w(n)*xi(n)

    yz=[(Z//(ps[0]*p),Z//(K//(ps[0]*p))) for p in ps[1:]]
    cap=max(min(y,z) for y,z in yz)
    tab={1:F(1)}
    for p in range(11,cap+1,4):
        if p!=l and h%p and all(p%d for d in range(3,isqrt(p)+1,2)):
            tab.update({d*p:g*F(2,p-2) for d,g in tab.items() if d*p<=cap})
    def V(y):
        return sum(g for d,g in tab.items() if d<=y)
    C=[V(min(y//l,z))+V(min(y,z//l))
       +(F(2,l-2)-1)*V(min(y//l,z//l)) for y,z in yz]
    print(A,B,B0,q,n%343,xi(n),actual,(principal*10**18)//1,
          [(a*10**6)//1 for a in C])

replay(3,5,220,(23,35,43,59),
       (152467043969707,152552943315587,152784871549463,2660573324843123),3,
       2013900617953293462930832198443121392528344656648924252,
       [0,2,2,1,2,1,1])
replay(7,13,4,(17,26,45,18),
       (152467043969707,152656022530643,153575145531559,2660573324843123),0,
       2092928415132525034061068547310169177398849556308085396,
       [0,9,0,0,0,0,0])
