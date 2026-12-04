from fractions import Fraction as F
from math import gcd,isqrt
M=216*13**2
z=30*M
n=z**8
X,H=27*n**15,9*n**10
w0=6*n**6//5
w=w0+(6-w0)%(5*M)
Q=(2*w+5)**2+(3*w+5)**2
def squared(t,w):return (2*w+t)**2+(3*w+t)**2
def first_above(y):
    hi=1
    while squared(7,8+hi*7*M)<y: hi*=2
    lo=0
    while lo<hi:
        mid=(lo+hi)//2
        if squared(7,8+mid*7*M)<y:lo=mid+1
        else:hi=mid
    return 8+lo*7*M
control=[]
for a,b,resonant in ((3*z+2,4*z+3,False),(105*z+5,140*z+7,True)):
    assert gcd(a,b)==1 and F(4,3)<=F(b,a)<=F(3,2)
    nu=F(b*b,a*a)
    mid=nu*Q+F(2,5)*nu*(nu-1)*F(Q*Q,X)
    wp=first_above(mid)
    R=squared(7,wp)
    assert F(4,11)*nu*(nu-1)*Q*Q <= X*(R-nu*Q) <= F(4,9)*nu*(nu-1)*Q*Q
    A=b*b*Q-a*a*R
    U=F(b*b*(Q*Q+576)-a*a*(R*R+576),A)
    m=(U-48)/4
    assert X<2*m and 4*m<3*X
    assert F(a*a,Q)/(U-Q-F(576,Q))==F(b*b,R)/(U-R-F(576,R))
    res=[(168*sig*a+120*tau*b)%35 for sig in (-1,1) for tau in (-1,1)]
    assert (res==[0]*4 if resonant else all(res))
    for t,wv,seeds,amp in [(5,w,[(73,-905),(181,-203)],2*n*isqrt(n)),
                         (7,wp,[(73,-1031),(181,-595)],3*n*isqrt(n)//2)]:
        c,q=2*wv+t,3*wv+t
        norm=c*c+q*q
        assert gcd(c,q)==1 and q<=2*c and 4*c<=3*q
        assert X**4<=norm**5<=4**5*X**4
        for phase,seed in seeds:
            for sign in (-1,1):
                s=sign*amp+(seed-sign*amp)%M
                l,k=24+t*s,wv*s+24*(wv-1)//t
                top1,top2=l+2*k,l+3*k
                f=(top1-q)**2+(top2+c)**2
                m=f//4; D=top1*c+top2*q
                assert top1*q-top2*c==24 and f%(4*216)==4*phase
                assert f%13==0 and f%169 and 3*(m-H)>=X and m<=X and sign*D>0
                assert t*D==l*norm-24*(2*c+3*q)
                assert D*D==norm*(4*m+48-norm)-576
    control.append(res)
P=F(1,20); B=F(2,5); F0=B-F(1,6); L=F0-P; lam=F0+B-F(1,2)
assert L-lam/2==F(7,60)
assert L-lam/2-(F(1,2)-P-B)==F(1,15)
assert 2*P+2*B-1<0 and F0<F(1,4)
print("16 original phase/branch atoms; exact crossing selectors and primitive-chart controls.")
print("Four inverse-dot residues:",control)
print("Disjointness margin and exact signed-vs-absolute power savings verified.")
