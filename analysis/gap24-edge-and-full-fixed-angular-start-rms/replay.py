from fractions import Fraction as F
from math import gcd,isqrt
def iroot(n,k):
    if k<=0:raise ValueError(k)
    low,high=0,1
    while high**k<=n:high*=2
    while high-low>1:
        m=(high+low)//2
        if m**k<=n:low=m
        else:high=m
    return low
M=216*169; T=5*M*2**300
ts=(100053*T,134119*T); rows=[(4*t+1,6*t+1) for t in ts]
Q,R=[c*c+q*q for c,q in rows]; X0=iroot((20*ts[0]//3)**5,6)**3
j=1+iroot(X0**7,30)//(100*M);h=M*j
ns=(51485042793645865494926773012633249508330458722791745,51485042793645865494926773012633249508330458722791769)
def clear_one(lo,hi):
    return all(hi<k+q-F(1,100) or lo>k+q+F(1,100)
               for k in range(lo//1-1,hi//1+2) for q in (F(1,4),F(3,4)))
for index,z in enumerate(ns):
    n=M*z; A=h*h*R-n*n*Q
    assert A>0
    m=F(h*h*(R*R+576)-n*n*(Q*Q+576)-48*A,4*A)
    X=3*m if index==0 else m
    cQ=Q+F(576,Q); cR=R+F(576,R)
    W=4*m+48-cQ; Wr=4*m+48-cR
    assert W>Wr>0 and F(h*h,Q)/W==F(n*n,R)/Wr
    assert F(h*h,Q)/W**3 < F(n*n,R)/Wr**3
    assert X**4<=Q**5<=R**5<=4**5*X**4 and max(h,n)**4<X
    Dots=[(-24*q*pow(c,-1,c*c+q*q))%(c*c+q*q) for c,q in rows]
    for phase in (F(j*Dots[0],Q),F(z*Dots[1],R)): assert clear_one(phase,phase)
    sq=F(A,Q*R)*(cR-cQ)/M**2; denom=10**10
    root0=isqrt((sq*denom**2).numerator//(sq*denom**2).denominator)
    assert clear_one(F(root0,denom)+F(1,8),F(root0+1,denom)+F(1,8))
    Y=isqrt(X.numerator//X.denominator); H=F(iroot((X*X).numerator//(X*X).denominator,3))
    for c,q in rows:
        assert gcd(c,q)==1 and gcd(q,M)==1 and q<=2*c and 4*c<=3*q
        for a0,b0,phase in ((223,199,73),(61,37,181)):
            b=b0+M*(((-24*pow(c,-1,q)-b0)*pow(M,-1,q))%q)
            for sign in (-1,1):
                goal=sign*(6*Y//5)
                bb=b+(goal-b+M*q-1)//(M*q)*(M*q); aa=(24+bb*c)//q
                f=(aa-q)**2+(bb+c)**2
                assert aa*q-bb*c==24 and aa%M==a0 and bb%M==b0
                assert f%(4*216)==4*phase and f%13==0 and f%169
                assert 3*(f//4-H-1)>=X and f//4<=X and sign*(aa*c+bb*q)>0
    print("Certified one-sided crossing at",("X/3","X")[index],": exact curvature and nonzero stationary/arithmetic cosine addresses")
assert F(1,30)*F(1,1000)*F(1,4)==F(1,120000)
assert F(1,80)-F(6,1000)-F(1,2000)>F(1,200)
print("All 16 literal phase/branch atoms and critical-band exponent margin verified.")
