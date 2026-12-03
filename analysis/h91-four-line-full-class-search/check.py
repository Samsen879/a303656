from math import gcd, isqrt


def icbrt(n):
    lo, hi = 0, 1 << ((n.bit_length()+2)//3)
    while hi-lo > 1:
        mid = (hi+lo)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return hi if hi**3 == n else lo


def cf(n,d,L):
    r,p,s,q = 0,1,1,0
    while d:
        u,v = divmod(n,d)
        if u*q+s > L:
            break
        r,p,s,q,n,d = p,u*p+r,q,u*q+s,d,v
    return p,q


def full_class(A,J,X0,Y0,a,b):
    K,M = a*a-11*b*b,A*A+44
    assert J>0 and A*K>=33 and gcd(a,K)==1
    rho,U = 11*b*pow(a,-1,K)%K,J*K
    Ymax = isqrt(9*A*A-4)
    first,last = -((Ymax+Y0)//J),(Ymax-Y0)//J
    radius = icbrt(15*A*K//(88*J))
    width,L = 2*radius+1,max(1,radius)
    scale = 32*L*L
    points,blocks,lines = set(),0,0
    for lo in range(first,last+1,width):
        hi = min(last,lo+width-1)
        mid = (lo+hi)//2
        Z = Y0+J*mid
        F = M+11*Z*Z
        w = isqrt(scale*scale*F)
        p,q = cf(11*Z*scale-rho*w,K*w,L)
        k0 = (isqrt(q*q*F)-q*(X0+J*rho*mid))//U-p*mid
        V = J*(q*rho+K*p)
        aa = V*V-11*(q*J)**2
        assert aa
        blocks += 1
        for k in range(k0-1,k0+3):
            lines += 1
            B = q*X0+U*k
            bb = 2*(B*V-11*q*q*J*Y0)
            cc = B*B-q*q*(M+11*Y0*Y0)
            disc = bb*bb-4*aa*cc
            if disc < 0:
                continue
            d = isqrt(disc)
            if d*d != disc:
                continue
            for n in {-bb-d,-bb+d}:
                y,r = divmod(n,2*aa)
                if r==0 and lo<=y<=hi and (p*y+k)%q==0:
                    X,Y = (B+V*y)//q,Y0+J*y
                    if A<X<=10*A:
                        assert X*X-11*Y*Y==M
                        points.add((X,Y))
    return points,width,max(0,last-first+1),blocks,lines


if __name__=='__main__':
    A,J = 8186737661682307209,3610525121720
    X,Y = 14193815121543561700,-3495993995253725755
    a,b = 63496,19137
    for X0,Y0 in ((X,Y),(199*X+660*Y,60*X+199*Y)):
        assert (X0%44,Y0%2)==(20,1) and X0*X0-11*Y0*Y0==A*A+44
        assert all(t%(5*(a*a-11*b*b))==0
                   for t in (a*X0-11*b*Y0,-b*X0+a*Y0))
        assert (10*A-X0)//J-(A-X0)//J==20407181
        vals = full_class(A,J,X0,Y0,a,b)
        assert vals[0]==({(X,Y)} if X0==X else set())
        print((X0,Y0),vals)
        assert vals[-2:]==(630,2520)
