from collections import Counter
from math import gcd, isqrt, sqrt, sin, cos, pi, fsum

X,Z,H = 46656,22321,1296
assert X==36**3 and H==36**2
assert 1 <= X**29 < 2**2000
assert 133**50 <= X*108**50 < 134**50
divs=(1,2,3,4,6,8,12,24)
phases=(73,181)
def row(a,b,g):
    n=24//g
    c0=(-n*pow(b,-1,a))%a
    return n,c0,(n+b*c0)//a
def roots(a,b,g,d,alpha,P):
    q=a*a+b*b
    n,c0,e0=row(a,b,g)
    r=a*c0+b*e0
    result=[]
    for t in range(P):
        c,e=c0+a*t,e0+b*t
        if (c-g*b)%2 or (e-g*a)%2:
            continue
        N=g*g*q+c*c+e*e-48
        assert N%4==0
        m=N//4
        if m%216==alpha and m*(m+24)%d==0:
            result.append((r+q*t)%(P*q))
    return result
def rad(Y,g,q,n):
    return q*(4*Y+48-g*g*q)-n*n
def literal_count(Y,a,b,g,d,alpha):
    q=a*a+b*b
    n,c0,e0=row(a,b,g)
    delta=rad(Y,g,q,n)
    if delta<0:
        return 0
    P=216*d
    L=isqrt(delta)
    return sum((L-R)//(P*q)-(-L-1-R)//(P*q)
               for R in roots(a,b,g,d,alpha,P))

A={a:[] for a in phases}
nr=Counter()
for a in range(2,isqrt(X//16)+1):
    for b in range(1-a,a):
        q=a*a+b*b
        if not X//32<q<=X//16 or gcd(a,b)!=1:
            continue
        for g in divs:
            n=24//g
            if rad(Z+H,g,q,n)<0:
                continue
            sig=[sqrt(max(0,rad(Y,g,q,n)))/q for Y in (Z,Z+H)]
            for ph in phases:
                rr=roots(a,b,g,1,ph,216)
                cc=roots(a,b,g,1,ph,864)
                assert Counter(cc)==Counter(R+216*q*j for R in rr for j in range(4))
                if not rr: continue
                nr[ph]+=1
                A[ph].append((q,rr,cc,sig))
for ph,val in zip(phases,(53.20030632254739,-15.742293837560588)):
    assert (nr[ph],sum(len(row[1]) for row in A[ph]),sum(len(row[2]) for row in A[ph]))==(1218,3956,15824)
    s=fsum(8/(pi*h)*(sin(2*pi*h*sig[1]/216)-sin(2*pi*h*sig[0]/216))
           *cos(2*pi*h*R/(216*q))
           for q,rr,cc,sig in A[ph] for h in range(1,134) for R in rr)
    assert abs(s-val)<1e-8
    print(ph,nr[ph],3956,15824,s)
for a,b,g,m,ph,group_counts in ((31,-28,4,22321,73,(4,16)),(33,-31,1,45541,181,(24,96))):
    q=a*a+b*b
    assert (len(roots(a,b,g,5,ph,1080)),len(roots(a,b,g,5,ph,4320)))==group_counts
    t=[literal_count(Y,a,b,g,1,ph) for Y in (m-H,m,m+H)]
    assert (t[1]-t[0],t[2]-t[1])==(1,0)
    print("endpoint and square-modulus gate",m,group_counts)
from fractions import Fraction
q,n,g=1865,4,6
M=Fraction(g*g*q-48,4)+Fraction(n*n,4*q)
assert M==16773+Fraction(4,1865) and g*g*q*q!=n*n
print("fixed-shift turning control:",M)
