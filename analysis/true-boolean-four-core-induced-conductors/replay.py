from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

X,Z,J,M,Q0,l = 2**120,2**72,432,432*343,131071,11
assert all(Q0%d for d in range(2,isqrt(Q0)+1))

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(A,B,B0,exps,ps,n0,hist):
    c,d,e,f=exps
    s,t=A**c+B**d,A**e+B**f
    K=prod(ps)
    assert Z**5==X**3 and K**15>X**16
    assert K*ps[0]>Z*Z and 0<s<t<X
    h=(t-s)//4
    assert gcd(h,l*K)==1 and gcd(l,M*K)==1
    for p in ps:
        assert p%4==3 and X<p**5 and Q0*Q0>p and (p-1)%Q0==0
        assert pow(2,p-1,p)==1
        assert gcd(pow(2,(p-1)//Q0,p)-1,p)==1

    R=prod(p for p in ps if (n0-s)%p==0)
    p,q=[p for p in ps if (n0-t)%p==0]
    assert R*p*q==K
    n=crt(crt(B0,J,s,R),J*R,t,p*q)
    n+=J*K*((X-n)//(J*K)+1)
    assert n==n0 and X<n<=2*X and local(n-s) and local(n-t)

    def w(n):
        return (F(8,7)-F(hist[n%7],9))**-2
    def xi(n):
        return 1-F(l,2)*((n-s)*(n-t)%l==0)

    D=M//4
    lo,hi=(X-s)//(4*R),(2*X-s)//(4*R)
    def size(a,m):
        return (hi-a)//m-(lo-a)//m
    rp=h*pow(R,-1,p)%p
    rq=h*pow(R,-1,q)%q
    C={(a,b):F(0) for a,b in product(range(3),repeat=2)}
    for b in range(B0,M,J):
        if not (local(b-s) and local(b-t)):
            continue
        assert (b-s)%4==0
        v0=(b-s)//4*pow(R,-1,D)%D
        low=[xi(s+4*R*j) for j in range(l)]
        assert sum(low)==0
        for j,z in enumerate(low):
            a=crt(v0,D,j,l)
            for i,k in C:
                x,m=a,D*l
                if i:
                    x=crt(x,m,0 if i==1 else rp,p)
                    m*=p
                if k:
                    x=crt(x,m,0 if k==1 else rq,q)
                    m*=q
                C[i,k]+=w(b)*z*size(x,m)

    P0=(C[0,0]-C[1,0]-C[0,1]+C[1,1])/((p-1)*(q-1))
    Ip=(C[2,0]-C[2,1])/(q-1)-P0
    Iq=(C[0,2]-C[1,2])/(p-1)-P0
    Pr=C[2,2]-P0-Ip-Iq
    assert C[2,2]==w(n)*xi(n) and Ip and Iq

    yz=[(Z//(ps[0]*v),Z//(K//(ps[0]*v))) for v in ps[1:]]
    cap=max(min(y,z) for y,z in yz)
    tab={1:F(1)}
    for a in range(11,cap+1,4):
        if a!=l and h%a and all(a%d for d in range(3,isqrt(a)+1,2)):
            tab.update({d*a:g*F(2,a-2) for d,g in tab.items() if d*a<=cap})
    def V(y):
        return sum(g for d,g in tab.items() if d<=y)
    C_l=[V(min(y//l,z))+V(min(y,z//l))
         +(F(2,l-2)-1)*V(min(y//l,z//l)) for y,z in yz]
    assert all(c>0 for c in C_l)
    print(A,B,B0,p,q,n%343,C[2,2],str(P0),
          [10**18*v//1 for v in (Ip,Iq,Pr)],
          [10**6*c//1 for c in C_l])

replay(3,5,220,(41,33,33,41),
       (4304109499,4315119463,4322983723,4326129427),
       1428056216230616132961699010649753788,[0,2,2,1,2,1,1])
replay(7,13,4,(5,6,31,26),
       (4304109499,4315119463,4339236527,4375412123),
       2382805018087034177356007914479775828,[0,9,0,0,0,0,0])
