from fractions import Fraction as F
from math import gcd, isqrt, prod

def crt(res, mods):
    P = prod(mods)
    return sum(x*(P//m)*pow(P//m,-1,m)
               for x,m in zip(res,mods)) % P

def root(x,k):
    lo,hi = 0,1<<((x.bit_length()+k-1)//k)
    while hi-lo>1:
        z=(lo+hi)//2
        if z**k<=x: lo=z
        else: hi=z
    return lo

def lift(x,r,m):
    return x+(r-x)%m

L,n=864*65,8
for j in (2,25):
    f=5**j
    mc,mt=(64,27,5*f,13),(8,27,5*f,13**3)
    rr=crt((11,0,2,7),mc)
    t5=21 if j==2 else (f-8)*pow(2,-1,5*f)%(5*f)
    for alpha,t2 in ((73,3),(181,1)):
        t=lift(10**60,crt((t2,2,t5,13**2),mt),prod(mt))
        C=lift(t**19//10**8,rr,prod(mc))
        E,rem=divmod(5*C+1,8)
        assert rem==0
        a,b,c,e=8+t*C,5+t*E,4*C,4*E
        q=a*a+b*b
        m=9*q+4*(C*C+E*E)-12
        u=a//f
        assert a==f*u and gcd(u,L)==gcd(a,b)==1
        assert a*e-b*c==4 and n*b-5*a==t
        assert m%216==alpha and m*(m+24)%65==0
        assert t%13**3==13**2 and gcd(t,L)==13

        z=root(25*a*a,3)
        X,H=z**3,z*z
        assert 13**2000<=X<17**2000 and 65**1000<X
        assert (f**1000<=X**7)==(j==2) and X<32*q<=2*X
        S=root(X**9,20)
        assert t<S
        h=L*(3*root(X,5)//4)+864  # original h'
        assert h%4==0 and gcd(h,65)==1
        assert L**5*X<(2*h)**5<(2*L)**5*X

        F0=f*L
        c0=c%F0
        assert (4+b*c0)%f==0
        assert ((4+b*c0)//f*pow(u,-1,L)-e)%L==0
        U,V=F0*13**2,t//13**2
        assert gcd(U,V)==1
        R=(F(4*n*h*pow(V,-1,U)*pow(u,-1,U),U)
           +F(4*n*h*pow(U,-1,V)*pow(u,-1,V),V))
        val=F(h*pow(u,-1,F0)*c0,F0)+R-F(4*n*h,a*L*t)
        assert (F(h*c,a*L)-val).denominator==1

        Qc,rem=divmod(t*c0+32,f)
        assert rem==0 and gcd(Qc,V)==1
        combined=F(h*Qc*pow(u,-1,L*t),L*t)-F(32*h,a*L*t)
        assert (F(h*c,a*L)-combined).denominator==1
        assert (t*(c0+f*L)+32)//f==Qc+t*L
        shifted=u+8*L*13**2
        assert (h*Qc*(pow(shifted,-1,L*13**2)-pow(u,-1,L*13**2)))%(L*13**2)==0
        rows=[]
        for v in range(5):
            cf=(a*v-4)*pow(b,-1,5*f)%(5*f)
            N=36*q+cf*cf+v*v-48
            rows.append((cf,N*(N+96)%5==0))
        assert [test for _,test in rows]==[True,False,True,True,False]
        assert len({x%f for x,_ in rows})==1

        scale=1<<(4*X.bit_length())
        def slope(b,Y):
            Q=a*a+b*b
            D=Y-9*Q+12-F(4,Q)
            assert X<32*Q<=2*X and D>0
            assert 3**20*X**19<(100*D)**20<6**20*X**19
            z=4*D/Q
            k=isqrt(z.numerator*scale**2//z.denominator)
            lo,hi=F(k,scale),F(k+1,scale)
            B=4*a*b*((9-F(4,Q*Q))/Q+D/Q**2)
            gam=F(4,Q)-F(8*b*b,Q*Q)
            return h*(gam-B/lo),h*(gam-B/hi)

        lo,hi=slope(b,m)
        ell=((lo+hi)/2+F(1,2)).__floor__()
        while gcd(a,ell)>1:
            ell+=1
        assert 0<abs(ell)<a and gcd(a,ell)==1
        db=S//1000
        assert all(abs(8*j-5*a)<=S for j in (b-db,b+db))
        margin=L*root(X,6)
        for Z,sign in ((m-H,1),(m,-1)):
            assert X<=3*Z and Z+H<=X
            up,down=int(m==Z+H),int(m==Z)
            atom=F(11,75)*F(up-down,2)
            assert atom==F(11*sign,150)
            symmetric=F(11,75)*(int(Z<m<Z+H)+F(up+down,2))
            assert symmetric+atom==F(11,75)*int(Z<m<=Z+H)
            for Y in (Z,Z+H):
                assert slope(b-db,Y)[0]>ell+margin
                assert slope(b+db,Y)[1]<ell-margin
        print(alpha, f, "shortened shared period, t_shared=169, gcd=1, +11/150 -11/150")

# Small signed cases independent of the large physical constructions.
signed_values=set()
for a in (23,25*19,3**4*13**2*29,2**5*5**3*31):
    u=a
    for p in (2,3,5,13):
        while u%p==0:
            u//=p
    f=a//u
    for b in range(max(1,5*a//8-51),5*a//8+52):
        t=8*b-5*a
        if gcd(a,b)!=1 or t==0:
            continue
        eps=1 if t>0 else -1
        signed_values.add(eps)
        M=abs(t)
        c=(-4*pow(b,-1,a))%a+a*17
        e=(4+b*c)//a
        assert a*e-b*c==4
        cf=c%(f*L)
        Qc, r=divmod(M*cf+32*eps,f)
        assert r==0
        for h in (1,4,864,2015):
            chi=F(h*Qc*pow(u,-1,L*M),L*M)-F(32*eps*h,a*L*M)
            assert (F(h*c,a*L)-chi).denominator==1
assert signed_values=={-1,1}
print("independent signed test: exact t > 0 and t < 0")
