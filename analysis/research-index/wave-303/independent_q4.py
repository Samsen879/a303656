"""Independent exact character and physical endpoint arithmetic."""
from fractions import Fraction as F
from math import gcd, isqrt


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def roots(n):
    P=next(k*n+1 for k in range(1,1000) if prime(k*n+1))
    return P,next(pow(g,(P-1)//n,P) for g in range(2,P)
                  if all(pow(g,(P-1)//q,P)!=1 for q in range(2,n+1)
                         if prime(q) and n%q==0))


def finite_transfer():
    # Shared cofactor B|L, and a distinct good prime p.
    p,B,L=7,5,10
    a=p*B
    q,G=roots(a)
    tab=[pow(G,j,q) for j in range(a)]
    e=lambda n:tab[n%a]
    i=lambda n:pow(n,-1,q)
    b0,c0,mu,h,k=1,-4,0,3,2
    def g(j):
        b=b0+L*j
        return 0 if gcd(b,a)>1 else e(h*(mu-j*c0)*pow(b,-1,a))
    def bar(j):
        y=g(j)
        return i(y) if y else 0
    def A(u,conj=False):
        return sum((bar(j) if conj else g(j))*e((1-2*conj)*u*j)
                   for j in range(a))%q
    F=[(r*r+5*r+1)%q if 4<=r<=19 else 0 for r in range(a)]
    left=sum(F[r]*sum(e(k*j)*g(j)*bar(j+r) for j in range(a)) for r in range(a))
    right=sum(sum(F[r]*e(-l*r) for r in range(a))*i(a)*A(k-l)*A(-l,True)
              for l in range(a))
    assert left%q==right%q
    ep=lambda n:e(B*n)
    eta=pow(B*L,-1,p)
    n=4*eta*h%p
    def K(u,v):
        return sum(ep(u*j+v*pow(j,-1,p)) for j in range(1,p))%q
    base={}
    for l in range(p):
        def prime_A(u,t):
            ans=0
            for j in range(p):
                b=b0+L*j
                if b%p:
                    s=(mu-j*c0)*pow(b,-1,p)%p
                    ans+=ep(t*pow(B,-1,p)*(h*s+u*j))
            return ans%q
        product=K(eta*l,n)*K(eta*(l-k),n)%q
        assert prime_A(k-l,1)*prime_A(-l,-1)%q==ep(-eta*k*b0)*product%q
        base[l]=product
    assert sum(base.values())%q==(-p)%q
    assert K(0,n)==q-1
    assert {l for l in range(p) if (l*(l-k))%p==0}=={0,k}

    # Native-sized shared 5/13 at the comparison modulus. Verify the complete
    # mean and every additive shift through the equivalent paired variables.
    p,B,L=677,65,56160
    assert gcd(B,L)==65 and prime(p)
    P,G=roots(p)
    ep=lambda n:pow(G,n%p,P)
    inv={x:pow(x,-1,p) for x in range(1,p)}
    h,k=9,11
    eta=pow(B*L,-1,p)
    n=4*eta*h%p
    K=[sum(ep(eta*l*x+n*y) for x,y in inv.items())%P for l in range(p)]
    prod=[K[l]*K[(l-k)%p]%P for l in range(p)]
    assert sum(prod)%P==(-p)%P
    for v in range(p):
        y0=pow(eta,-1,p)*v%p
        via=sum(ep(n*(y+inv[(y0-x)%p])-eta*k*(y0-x))
                for x,y in inv.items() if x!=y0)
        assert sum(z*ep(-v*j) for j,z in enumerate(prod))%P==p*via%P
    print("exact signed transfer, shared cofactor, and 677 complete mean plus every additive transform")


def root_floor(n,k):
    low,high=0,2**((n.bit_length()+k-1)//k)
    while high-low>1:
        mid=(high+low)//2
        if mid**k<=n:
            low=mid
        else:
            high=mid
    return low


def earliest(lo,hi,fun):
    while lo<hi:
        mid=(lo+hi)//2
        if fun(mid):
            hi=mid
        else:
            lo=mid+1
    return lo


def physical():
    L=864
    cases=((73,1000004233,600361424,3877445400,2327858788,578706,854381),
           (181,1000009093,600119594,-3585167112,-2151509468,578709,786843))
    for phase,a,b,c,e,lo,hi in cases:
        q=a*a+b*b
        assert a*e-b*c==4 and gcd(a,b)==1
        m=(36*q+c*c+e*e-48)//4
        assert m%216==phase
        X=24*q
        H,D=root_floor(X*X,3),root_floor(X**19,20)
        assert sum(x*x for x in ((6*a-e)//2,(6*b+c)//2))==m
        assert sum(x*x for x in ((6*a+e)//2,(6*b-c)//2))==m+24
        for j,Z in enumerate((m-H,m)):
            def low(i):
                w=b%L+L*i
                Q=a*a+w*w
                M=9*Q-12+F(4,Q)
                return 2*w>a and 32*Q>X and M>=Z-2*D
            def high(i):
                w=b%L+L*i
                Q=a*a+w*w
                M=9*Q-12+F(4,Q)
                return 4*w<3*a and 16*Q<=X and M<=Z-D
            start=earliest(0,a,low)
            stop=earliest(0,a,lambda i:not high(i))-1
            assert (start,stop)==(lo,hi+j)
            for r in (2048,3072):
                assert max(start,start-r)==lo and min(stop,stop-r)==hi+j-r
            # Independent actual progression from the given determinant row.
            # Adjacent t=+-1 in the original L-spaced row straddle the whole window.
            def height(t):
                c1,e1=c+L*a*t,e+L*b*t
                return (36*q+c1*c1+e1*e1-48)//4
            assert height(0)==m
            assert height(-1)>Z+H and height(1)>Z+H
            # Convexity and monotonicity outward from t=0.
            assert height(-2)>height(-1) and height(2)>height(1)
            assert int(Z<m<=Z+H)==1-j

    assert sum(map(F,("3/4","21/200","-1/20","7/80","29/2000")))==F(907,1000)
    assert F(1,40)-F(29,2000)==F(21,2000)
    assert F(6,25)-F(1,2)>-F(1,3)  # lag displacement dominates the endpoint shift
    assert F(1,5)+F(29,2000)+F(1,40)<F(1,2)-F(7,100)
    print("both sharp angular intervals by binary search, physical atoms, and exact exponent margins")


if __name__=="__main__":
    finite_transfer()
    physical()
