"""Independent exact finite diagnostics for A303656 #3670–#3675."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv


def root(n,k):
    lo,hi=0,1 << ((n.bit_length()+k-1)//k+1)
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**k<=n:
            lo=mid
        else:
            hi=mid
    return lo


# Independent exact reconstruction of the native hard start edges.
M=216*169
t1,t2=[100053*5*M*2**300,134119*5*M*2**300]
rows=[(4*t+1,6*t+1) for t in (t1,t2)]
q,r=[a*a+b*b for a,b in rows]
X0=root((20*t1//3)**5,6)**3
h=M*(1+root(X0**7,30)//(100*M))
cq,cr=q+F(576,q),r+F(576,r)


def cross(n):
    A,B=F(h*h,q),F(n*n,r)
    return ((A*cr-B*cq)/(A-B)-48)/4


for j,n0 in enumerate((51485042793645865494926773012633249508330458722791745,
                       51485042793645865494926773012633249508330458722791769)):
    n=M*n0
    e=cross(n)
    X=(3 if j==0 else 1)*e
    edge="left" if j==0 else "right"
    lo,hi=cross(n-1),cross(n+1)
    assert lo<e<hi
    assert (lo<X/3==e<hi<X) if j==0 else (X/3<lo<e==X<hi)
    W,V=4*e+48-cq,4*e+48-cr
    assert W>V>0 and F(h*h,q)/W==F(n*n,r)/V
    assert F(h*h,q)/W**3<F(n*n,r)/V**3
    assert max(h,n)**4<X
    # Choose different literal top rows at both signs, with exact phase and 13-depth.
    Y=isqrt(X.numerator//X.denominator)
    H=root((X*X).numerator//(X*X).denominator,3)
    for c,bottom in rows:
        for alpha,a0,b0 in ((73,223,199),(181,61,37)):
            bstar=b0+M*((-24*pow(c,-1,bottom)-b0)*pow(M,-1,bottom)%bottom)
            period=M*bottom
            for sign in (-1,1):
                target=sign*(7*Y//6)
                b=bstar+period*((target-bstar+period-1)//period)
                a=(24+b*c)//bottom
                fourm=(a-bottom)**2+(b+c)**2
                assert a*bottom-b*c==24 and (a%M,b%M)==(a0,b0)
                assert fourm%864==4*alpha and fourm%13==0 and fourm%169!=0
                m=F(fourm,4)
                assert X/3<=m-H<m<=X and sign*(a*c+b*bottom)>0
    print(edge,"edge: one integer harmonic either side separates inside/outside; 8 independent physical atoms")

assert F(1,30)*F(1,1000)*F(1,4)==F(1,120000)

# Independent quadratic trace recurrence for the complete mixed label.
def trace(n,s):
    v,w=2,s
    for _ in range(n):
        v,w=w,s*w-49*v
    return v


def C(n):
    return trace(n,56)-trace(n,-12)


marks=(67,24368996952367,50489158364333516389)
num,den=C(33)*C(1),C(3)*C(11)
assert num==den*marks[0]*marks[1]*marks[2]
for p in marks[:2]:
    assert p%4==3 and pow(15,(p-1)//2,p)==1 and (p-1)%9 in (3,6)
assert marks[2]%4==1
print("mixed trace 33: inert factors both have split torus with 3-depth one, not the required 9-clock")

if len(argv)==2:
    pth=Path(argv[1])
    assert sha256(pth.read_bytes()).hexdigest()=="9ca6882ef2f0a26968cdafa3f2e82ce6c9ab8adb34bdb776f650663aaefd1fec"
    with redirect_stdout(StringIO()):
        data=run_path(str(pth))
    a,b,d,t,U=(data[k] for k in ("a","b","d","e","U"))
    B,g=3**92378,3**22610
    D=B*g
    S=(B+g)//2
    K=26*U
    def norms(a,b):
        u,v=gcd(b,t),gcd(a,d)
        return (b//u)**2+(t//u)**2,(a//v)**2+(d//v)**2
    def typed(a,b,K,x,y):
        return (K*b*b+169*D)%x==0,(K*a*a+D)%y==0
    plus,minus=norms(a,b)
    assert plus%13==0 and plus%169 and gcd(plus,minus)==1
    Q=plus//13*minus
    H=(K*S*S*pow(D,-1,Q)+169*D*pow(K,-1,Q))%Q
    assert H==t*t+169*d*d
    assert typed(a,b,K,plus,minus)==(True,True)
    assert minus*(plus//13)==(13*minus)//13*(plus//13)
    assert typed(a,b,K,13*minus,plus//13)==(False,False)
    remove,add=409*61561*49637281,10512289*129349873
    assert a%remove==b%add==0
    aa,bb=a//remove*add,b//add*remove
    E=169*(aa*aa+d*d)+bb*bb+t*t
    assert E%26==0 and (E//26)%2**32==2408154075
    px,mx=norms(aa,bb)
    assert typed(aa,bb,E,px,mx)==(True,True)
    assert mx%97==t%97==0 and gcd(d,mx)==1
    # Change the sign at prime 97 in the address shift relative to the replay.
    dd=next(d-k*(mx//97) for k in range(1,97)
            if gcd(d-k*(mx//97),mx)==1 and ((d-k*(mx//97))**2-d*d)%mx)
    assert (dd*dd*t*t-S*S)%mx==0 and (E*dd*dd-D)%mx!=0
    assert (K*K*S*S-K*D*H+169*D*D)%(px//13*mx)!=0
    print("native decoder: same energy after typed swap; 97-nonunit projected equality passes a false address")
