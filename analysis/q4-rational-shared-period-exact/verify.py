from fractions import Fraction as F
from math import gcd, isqrt, prod

def crt(xs, ms):
    P = prod(ms)
    return sum(x*(P//p)*pow(P//p,-1,p) for x,p in zip(xs,ms))%P

def root(x,k):
    lo,hi = 0,1<<((x.bit_length()+k-1)//k)
    while hi-lo>1:
        z = (lo+hi)//2
        if z**k<=x:
            lo=z
        else:
            hi=z
    return lo

def lift(x,x0,p):
    return x+(x0-x)%p

n,m0,L,f = 35,22,864*65,25*49
CM,TM = (8,27,125,343,13),(8,27,125,343,13**3)
for alpha,t2 in ((73,2),(181,4)):
    tc = crt((t2,1,120,14*pow(6,-1,343)%343,169),TM)
    t = lift(10**60,tc,prod(TM))
    C = lift(t**19//10**8,crt((0,0,2,6,0),CM),prod(CM))
    E,r = divmod(m0*C+1,n)
    assert r==0
    a,b,c,e = n+t*C,m0+t*E,4*C,4*E
    q = a*a+b*b
    m = 9*q+4*(C*C+E*E)-12
    u = a//f
    assert a==f*u and gcd(u,n*L)==1
    assert a*e-b*c==4 and gcd(a,b)==1 and n*b-m0*a==t
    assert m%216==alpha and m*(m+24)%65==0
    g = gcd(n,a)
    assert g==gcd(n,t)==35
    assert gcd(a,L)==5 and a%125==25 and a%343==49

    z = root(25*a*a,3)
    X,H = z**3,z*z
    assert 13**2000<=X<17**2000 and 65**1000<X
    S = root(X**9,20)
    assert t<S and X<32*q<=2*X
    h = L*(3*root(X,5)//4)+864  # original h'
    if h%7==0:
        h+=L
    assert h%4==0 and gcd(h,5*7*13)==1
    assert L**5*X<(2*h)**5<(2*L)**5*X

    c0 = c%(f*L)
    Q,rem = divmod(t*c0+4*n,f)
    assert rem==0 and (4+b*c0)%f==0
    assert ((4+b*c0)//f*pow(u,-1,L)-e)%L==0
    value = F(h*Q*pow(u,-1,L*t),L*t)-F(4*n*h,a*L*t)
    assert (F(h*c,a*L)-value).denominator==1

    Mo=t
    while gcd(Mo,n*L)>1:
        Mo//=gcd(Mo,n*L)
    Ms=t//Mo
    P=Ms//g
    U=L*Ms
    assert gcd(Mo,Q)==1 and Ms%g==0
    assert pow(u+n*L*P,-1,U)==pow(u,-1,U)
    short=pow(u+n*L*(P//13),-1,U)-pow(u,-1,U)
    assert h*Q*pow(Mo,-1,U)*short%U != 0

    scale=1<<(4*X.bit_length())
    def slope(b,Y):
        q=a*a+b*b
        d=Y-9*q+12-F(4,q)
        assert X<32*q<=2*X and 3**20*X**19<(100*d)**20<6**20*X**19
        v=4*d/q
        j=isqrt(v.numerator*scale**2//v.denominator)
        lo,hi=F(j,scale),F(j+1,scale)
        B=4*a*b*((9-F(4,q*q))/q+d/q**2)
        gam=F(4,q)-F(8*b*b,q*q)
        return h*(gam-B/lo),h*(gam-B/hi)

    lo,hi=slope(b,m)
    ell=((lo+hi)/2+F(1,2))//1
    while gcd(a,ell)>1:
        ell+=1
    assert 0<abs(ell)<a and gcd(a,ell)==1
    db=S//1000
    assert all(abs(n*y-m0*a)<=S for y in (b-db,b+db))
    guard=L*root(X,6)
    for Z,sign in ((m-H,1),(m,-1)):
        assert X<=3*Z and Z+H<=X
        assert int(m==Z+H)-int(m==Z)==sign
        for Y in (Z,Z+H):
            assert slope(b-db,Y)[0]>ell+guard
            assert slope(b+db,Y)[1]<ell-guard
    print(alpha, "f", f, "g", g, "Ms/g", P, "gcd", gcd(a,ell))

# Independent sweep over signed t and repeated denominator factors.
signs=set()
for n,m0 in ((2,1),(7,3),(8,5),(12,5),(35,22),(49,29),(175,108)):
  for a in (11,18,35,25*7*11,49*5*11,3**3*13**2*29):
    u=a
    while gcd(u,n*L)>1:
      u//=gcd(u,n*L)
    f=a//u
    for b in range(max(1,m0*a//n-19),m0*a//n+20):
      t=n*b-m0*a
      if gcd(a,b)!=1 or t==0:
        continue
      M,sgn=abs(t),1 if t>0 else -1
      signs.add(sgn)
      g=gcd(a,n)
      assert gcd(n,M)==g and gcd(u,L*M*n)==1
      c=(-4*pow(b,-1,a))%a+a*17
      e=(4+b*c)//a
      cf=c%(f*L)
      Q,r=divmod(M*cf+4*n*sgn,f)
      assert r==0 and ((4+b*cf)//f*pow(u,-1,L)-e)%L==0
      d=M
      while gcd(d,n*L)>1:
        d//=gcd(d,n*L)
      U=L*(M//d)
      assert gcd(d,Q)==1 and (M//d)%g==0
      assert (n*L*((M//d)//g))%U==0
      for h in (1,4,864,2015):
        s=F(h*Q*pow(u,-1,L*M),L*M)-F(4*n*sgn*h,a*L*M)
        assert (F(h*c,a*L)-s).denominator==1
assert signs=={-1,1}
print("independent signed reduced-angle identity and period stress tests pass")
