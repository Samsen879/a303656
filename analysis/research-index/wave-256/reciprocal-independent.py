from fractions import Fraction as F
from math import floor,gcd,lcm

W,a=695533608,644012603
s,t=3**10+5**8,3**12+5**8
D=t-s
assert D==2**3*3**10 and gcd(a-s,D*W)==gcd(a-t,W)==1
assert (a-t)%4==1 and W%4==0
u,v=23*107,59*67

def fuse(rows):
    x,m=0,1
    for residue,q in rows:
        assert gcd(q,m)==1
        x+=m*((residue-x)*pow(m,-1,q)%q)
        m*=q
    return x,m
r,L=fuse(((a,W),(s,u),(t,v)))
assert (r,L)==(3685384231772939,6766382551315464)
j=(a-s)*pow(u,-1,W)%W
def phase(T):
    return F(T-t,L)+F(D*pow(v,-1,W*u),W*u)-F(j*pow(v,-1,W),W)
offset=phase(r)
assert offset.denominator==1
for T in (r-1,F(r)-F(1,7),r,F(r)+F(1,7),r+L-1,r+L):
    assert floor(phase(T))==floor(F(T-r,L))+offset

# Test the completed numerator on squarefree moduli with common prime support.
def squarefree(x):
    return all(x%(p*p)!=0 for p in range(2,int(x**0.5)+1))
short=[x for x in range(11,170) if gcd(x,W*D)==1 and squarefree(x)]
for u1 in short:
    for u2 in short:
        if u1==u2:
            continue
        h=gcd(u1,u2)
        b1,b2=u1//h,u2//h
        assert gcd(h,b1*b2)==gcd(b1,b2)==1
        for ell in (1,23,107,199,107*199,23**3):
            common=gcd(ell*D*(b2-b1),lcm(u1,u2))
            assert common<=h*gcd(ell,b1)*gcd(ell,b2)
for B in (1,10,40,100):
    for e in (1,120,107*199,23**3):
        # Squaring the integer bound ceil(sqrt(d)) would pay too much;
        # use enclosing rational roots on a fine grid.
        from math import isqrt
        root=lambda x:F(isqrt(x*10**8)+1,10**4)
        b=sum(root(gcd(e,v)) for v in range(B+1,2*B+1))
        c=sum(2*B/F(d)*root(d) for d in range(1,2*B+1) if e%d==0)
        assert b<=c

# Exact clips of the complementary progression at the native point.
rr=(r-t)//v
assert gcd(rr,W*u)==1
res,period=fuse(((a,W),(s,u),(t,rr)))
assert (r-res)%period==0
V=v-5
lo,hi=max(r-17,t+rr*V),min(r+19,t+2*rr*V)
assert (hi-res)//period-(lo-res)//period==1
assert abs(1-F(hi-lo,period))<1

def mu_minus(v):
    out=1
    for p in range(2,v+1):
        if v%p==0:
            v//=p
            if p%4!=3 or v%p==0:
                return 0
            out=-out
        if v==1:
            break
    return out
actual,switched,relaxed,trips=0,0,0,0
for i in range(1,1201):
    N=a+i*W
    for u in range(11,36):
        wu=mu_minus(u)
        if not wu or (N-s)%u:
            continue
        for v in range(21,71):
            if (N-t)%v:
                continue
            rr=(N-t)//v
            assert gcd(rr,W*u)==gcd(v,W*u)==1
            chi=1 if rr%4==1 else -1
            wv=mu_minus(v)
            actual+=wu*wv
            switched+=wu*chi*abs(wv)
            relaxed+=wu*chi
            trips+=1
assert (actual,switched,relaxed,trips)==(5,5,-4,14)
print('Exact native switch: true signed 5, retained support 5, support dropped -4')

a,b=F(371,1000),F(641,1000)
raw=max((3*a+b)/2,a/2+b)+(a+b-1+F(1,16))/4+F(1,32)
assert raw==F(7415,8000)<F(15,16)<F(47,50)
a,b=F(391,1000),F(791,1000)
raw=max((3*a+b)/2,a/2+b)
assert raw==F(1973,2000) and raw+F(9,2000)==F(991,1000)
assert max(1+a-F(790,1000),b)==F(791,1000)<F(4,5)
assert 7*F(5,13)+3*F(10,13)==3*F(5,13)+5*F(10,13)==5
assert 3*F(2,5)+F(4,5)==F(2,5)+2*F(4,5)==2
print('Reciprocal endpoints, completed gcd, interval clip and exact exponents pass')
