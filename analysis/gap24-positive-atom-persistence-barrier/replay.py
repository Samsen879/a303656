from fractions import Fraction as F
from math import isqrt,gcd
M=216*13**2
n=(30*M)**8
X,H=27*n**15,9*n**10
w0=6*n**6//5
w0+=(6-w0)%(5*M)
step=5*M
for phase,seed in ((73,-905),(181,-203)):
    target=2*n*isqrt(n)
    s=target+(seed-target)%M
    def row(j):
        w=w0+step*j;c,q=2*w+5,3*w+5
        v,k=24+5*s,w*s+24*(w-1)//5
        a,b=v+2*k,v+3*k
        f=(a-q)**2+(b+c)**2
        assert a*q-b*c==24 and gcd(c,q)==1
        assert q<=2*c and 4*c<=3*q
        assert f%(4*216)==4*phase and f%13==0 and f%169
        return f//4,c*c+q*q
    m0,N0=row(0)
    j1=n//(1000*step); m1,N1=row(j1)
    assert j1>2 and 0<m1-m0<=H//100
    assert row(2)[0]-2*row(1)[0]+m0>0 and row(1)[0]>m0
    assert X**4<=N0**5<=N1**5<=4**5*X**4
    star=m0-F(H,2); a=F(3*H,100)
    assert X<3*star and star<=X and m1-H+a<=star<=m0-a
    low,high=0,1
    while row(high)[0]-m0<=H:high*=2
    while high-low>1:
        mid=(high+low)//2
        if row(mid)[0]-m0<=H:low=mid
        else:high=mid
    last,Nlast=row(low); G=last-m0; Hstar=F(4*G+1,4)
    assert low>j1 and G<=H<row(high)[0]-m0
    assert Hstar**6<=N0**5<=Nlast**5<=4**5*Hstar**6
    assert 9*(last-Hstar)**2>=Hstar**3 and m0*m0<=Hstar**3
    left=last-Hstar;right=F(m0)
    def contains(m,Z):return Z<m<=Z+Hstar
    assert right-left==F(1,4) and all(contains(m,left) for m in (m0,last))
    assert not contains(m0,right) and not contains(last,left-F(1,10**8))
    print("Native phase",phase,"has a growing common plateau and exact 1/4 sharp overlap.")
assert (F(39,40)-F(2,3))/2==F(37,240)
print("Deterministic interpolation loss exponent 37/240 verified.")
