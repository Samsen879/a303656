"""Independent packing and local coefficient controls."""
from ast import Assign, Call, literal_eval, parse
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path

# Exact signed relation summation, including the two axes, using
# rational upper bounds for the logarithms.
a,b=F(11,10),F(163,100)
for H in (1,3,13,100,121):
    axes=sum((a+b)*j for j in range(1,H+1))
    joint=sum(i*a+j*b + i*a+j*b-a*min(i,j)
              for i in range(1,H+1) for j in range(1,H+1))
    assert axes+joint==(b+2*a/3)*(2*H+1)*H*(H+1)/2
assert F(61,200)*b+F(5,16*40000)<F(1,2)
assert (b+2*a/3)*F(201,200)*F(101,100)<F(12,5)
assert F(1024,1023)**3<F(101,100)**2
mass=F(17,20)*F(7,5)**2+F(12,5)*F(101,100)*F(5,7)**3
assert mass<F(64,25)
# Positive atanh series lower bound for log 3 and upper bound for
# log 2, to check the cutoff logarithms without floats.
def log_interval(n,k):
    q=F(n-1,n+1)
    lo=2*sum(q**(2*j+1)/F(2*j+1) for j in range(k))
    hi=lo+2*q**(2*k+1)/((2*k+1)*(1-q*q))
    return lo,hi
l3,_=log_interval(3,12)
_,u2=log_interval(2,12)
assert 76*l3>82 and 3*u2<F(21,10)
assert 8**2*7**5>16**5
low_a=F(6,5)
low_b=F(2,5)
L=82
I1=F(7,20)*8*(low_a*F(3,7)+(low_a*F(21,10)+low_b-low_a)/L)
I2=F(32,5)*F(5,2)*F(7,16)*(low_a*F(3,7)+(low_a*F(21,10)+low_b+3)/L)
assert F(1000001,1000000)*(I1+I2)+F(1,100)<F(113,20)
# The large-t inherited term is <1/100*Z^(-4/7) since the
# inequality at log Z=70 holds and the exponential ratio increases.
assert 2560*75*100<2**30 and F(3,7)>F(1,75)
print("packed mark budget",mass,"normalized split plus high tail",
      F(1000001,1000000)*(I1+I2)+F(1,100))

def nth_root(n,k):
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y

anchor=-(-155939673538953189365634//695533608)
for s,head,paid,cap in ((123,anchor,874074121,224202367352581),
                        (125,224201827084073,395839964,224202222924039)):
    Xbit=2**s
    Z=21*2**(s-6)
    W=nth_root(Z**3,4)
    n=isqrt(Z)
    assert n<=W<=Z and Z>=3**76
    # Upper bounds for each of the three deep-power ranges.
    low=F(5*n*(n+1),8*Z*W)
    middle=F(5,8*n*n)
    high=F(1,W)
    assert low+middle+high<F(5,W)
    assert F(104,69)*(Z+W)+230<F(Xbit,2)
    assert F(Xbit,32)>320+10*2**33
    assert F(104,69)*(Z+W)+70<Xbit
    C=F(2*Xbit,3)
    Lhi=max(128,F(25*(s-1),36))
    phi=F(135,8)*Lhi/C
    tail=F(1243,200*nth_root(Z**4,7))+F(5,W)
    R=(24*tail+F(3936,25*Z))/F(157,50)**2
    R+=(2300*(1+F(25*s,18))+512)/C
    t=F(5,2**20)
    beta=F(271012667259755671613,10**24-291803558458345998)
    assert F(225,8)*t*F(23,2)<F(23,4)*beta
    eps=F(1,2**220)
    factor=1+F(1,10**18)
    lin=factor*((R+phi+3*eps)/t**2+6*eps/t)
    square=(2*factor/t)**2*F(225,10**6)*phi
    def passes(k):
        u=F(k,10**18)-lin
        return u>0 and u*u>square
    assert not passes(paid-1) and passes(paid) and head+paid+2==cap
    print("gate",s,paid,cap,224202369437801-cap)

def read_literals(name,keys):
    result={}
    for s in parse(Path(name).read_text()).body:
        if isinstance(s,Assign) and len(s.targets)==1:
            key=getattr(s.targets[0],"id",None)
            if key in keys:
                result[key]=literal_eval(s.value.args[0] if isinstance(s.value,Call) else s.value)
    return result


vs=read_literals("sources/2086/verify.py",("cs","P","Q","D"))
j=vs["cs"]
t=5**10
g=[(comb(27,k)*t**(27-k) if k<=27 else 0)
   -(comb(20,k)*t**(20-k) if k<=20 else 0) for k in range(28)]
g[0]+=3**540-3**113+7986363

def val(n,p):
    v=0
    if not n:
        return 10000,0
    while n%p==0:
        n//=p
        v+=1
    return v,n%p

def leading(poly,p,depth,scale):
    bits=[val(c,p) for c in poly]
    w=[scale*v+depth*i for i,(v,c) in enumerate(bits)]
    return min(w),tuple((i,c) for i,(_,c) in enumerate(bits) if w[i]==min(w))

assert [leading(g,7,6,3),leading(j,7,8,3),leading(j,7,24,3)]==[
    (6,((0,2),(1,5))),(32,((1,2),(4,5))),(48,((0,4),(1,2)))]
for d,gi,ji in ((F(-1), (27,), (6,)), (F(1),(1,),(4,)),
                 (F(7,3),(0,),(4,)),(F(3),(0,),(1,)),(F(9),(0,),(0,)),
                 (F(2),(0,1),(4,)),(F(8,3),(0,),(1,4)),(F(8),(0,),(0,1))):
    for poly,expected in ((g,gi),(j,ji)):
        _,vals=leading(poly,3,d.numerator,d.denominator)
        assert tuple(i for i,_ in vals)==expected
print("independent p7 initial forms and p3 breakpoints passed")

# Extract dyadic Jacobian columns, then use DVR Smith elimination
# modulo 4096 instead of computing a rational inverse.
def coef(poly,i):
    return poly[i] if 0<=i<len(poly) else 0
P,Q,D=[vs[k] for k in ("P","Q","D")]
mod=2**12
mat=[[(2*coef(P,i-k))%mod for k in range(16)]+
     [(2*coef(Q,i-k))%mod for k in range(17)]+
     [(2*(coef(D,i-17)-t*coef(D,i-16)))%mod] for i in range(34)]
smith=[]
for k in range(34):
    v,i,j=min((val(mat[i][j],2)[0],i,j) for i in range(k,34) for j in range(k,34))
    assert v<12
    smith.append(v)
    mat[k],mat[i]=mat[i],mat[k]
    for row in mat:
        row[k],row[j]=row[j],row[k]
    scale=2**v
    inv=pow(mat[k][k]//scale,-1,mod//scale)
    for i in range(k+1,34):
        q=mat[i][k]//scale*inv%(mod//scale)
        mat[i]=[(x-q*y)%mod for x,y in zip(mat[i],mat[k])]
        assert mat[i][k]==0
assert max(smith)==4
print("independent dyadic Smith exponents",smith)
