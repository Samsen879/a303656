from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B, c = 2**92, 432, 220, 7
F, D, s = J*c, J*c//4, 3**3+5**3
assert c**32 <= X and 30 < 32

def trial(n):
    return n > 1 and (n == 2 or
           (n % 2 and all(n%d for d in range(3,isqrt(n)+1,2))))

def lucas(p, fs):
    assert prod(fs) == p-1 and all(trial(q) for q in fs)
    a = 3
    assert pow(a,p-1,p) == 1
    assert all(gcd(pow(a,(p-1)//q,p)-1,p) == 1 for q in fs)

def crt(a,d,b,e):
    return a+d*((b-a)*pow(d,-1,e)%e)

def route(M,Q,s0,t0,Bc,l,r,exact=True):
    v0 = ((Bc-s0)//4)*pow(M,-1,D)%D
    k = (((t0-s0)//4)*pow(M,-1,Q)-v0)*pow(D,-1,Q)%Q
    root = s0+4*M*(D*k+v0*exact)
    period = F*M*Q
    f = lambda e: (e-root)//period
    return f(r)-f(l), root+period*(f(l)+1), v0, k

cases = [
    ("long",1048627,1058671,637205489641183,
     (2,3,7,11,17,61,6661,199673),(23,7),8835066013479056816645145964),
    ("near",4194319,4204363,40114362784543,
     (2,3,19,351880375303),(35,7),8703490872489034272153363292),
]
for branch,q,r,p,fs,(u,v),n in cases:
    t = 3**u+5**v
    A, h = q*r, (t-s)//4
    m = c*A*p
    assert t<X and (B-s)%16==(B-t)%16==4 and B%216==4
    assert len({c,q,r,p})==4 and trial(q) and trial(r)
    assert all(z%12==7 and z**5>=X and gcd(z,F*h)==1 for z in (q,r,p))
    assert gcd(c,J*h)==1 and X//2<m<=2*X
    assert p>A and (p**15>A**15*X)==(branch=="long")
    lucas(p,fs)
    Bc, swap = crt(B,J,s,c), crt(B,J,t,c)
    direct = crt(crt(Bc,F,s,A),F*A,t,p)
    assert X<n<=2*X and (n-direct)%(J*m)==0
    for M,Q,s0,t0 in ((A,p,s,t),(p,A,t,s)):
        cnt, first, v0, k = route(M,Q,s0,t0,Bc,X,2*X)
        assert (cnt,first)==(1,n)
        assert route(M,Q,s0,t0,swap,X,2*X)[0]==0
        assert route(M,Q,s0,t0,Bc,n-1,n)[0]==1
        assert route(M,Q,s0,t0,Bc,n,2*X)[0]==0
        assert route(M,Q,s0,t0,Bc,n-1,n,False)[0]==0
        for d in ((p,) if Q==p else (q,r,A)):
            j=Q//d
            a=(((t0-s0)//4)*pow(M,-1,d)-v0)*pow(D,-1,d)%d
            assert j*k%Q==j*a

    ds=[prod(z for z,b in zip((c,q,r,p),bits) if b)
        for bits in product((0,1),repeat=4)]
    Z=min(max(d,m//d) for d in ds)
    support=[(d,e) for d in ds for e in ds if max(d,e)<=Z and lcm(d,e)==m]
    assert Z-1>isqrt(X) and len(support)==2
    assert all(d*e==m for d,e in support)
    assert not any(max(d,e)<Z and lcm(d,e)==m for d in ds for e in ds)
    print(branch,A,p,m,n,Z,len(support))

    if branch=="long":
        base=16777237
        zs=[base+12*q,base+12*r]
        w=37980367
        assert gcd(w,D*A)==1 and w%12==7
        assert all(gcd(z,D*A)==1 and z%12==1 and p<w*z<=2*p
                   for z in [base]+zs)
        dd=[gcd(pow(w*base,-1,A)-pow(w*z,-1,A),A) for z in zs]
        assert dd==[q,r]
        chi=lambda n: 0 if gcd(n,D)>1 else (1 if n%7 in (1,2,4) else -1)
        assert all(chi(w*base)*chi(w*z)==chi(base)*chi(z) for z in zs)
        print("partial",w,base,zs,dd)

