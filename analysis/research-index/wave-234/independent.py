"""Independent rational gate, quadratic moment and one-axis menu checks."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod


# Use the cyclotomic product, a multiple of the required LCM.
phi = {}
P = 1
gaps = []
for h in range(1,100):
    den = prod(phi[d] for d in range(1,h) if h%d==0)
    phi[h], rem = divmod(3**h-1,den)
    assert rem==0
    P *= phi[h]
    if h>=81:
        gap = F(343*h*h,1000)-F(347,500)*P.bit_length()
        assert gap>0
        gaps.append((gap,h))
print("packing product outward slack and h",min(gaps))


def taylor(lo,n):
    return sum(lo**j/factorial(j) for j in range(n+1))


assert taylor(F(347,500),6)>2
assert taylor(F(53,50),7)>F(980,343)
scale = F(1000001,1000000)*F(51,50)
sqrt_d = F(74,125)
A = F(343,980)
assert sqrt_d**2>A
pi = F(22,7)
up = (scale*pi*sqrt_d*F(3,5),
      scale*pi*sqrt_d*(F(3,5)*F(53,50)+F(8,5))+F(99,80),
      scale*F(6,5)*A)
assert all(x<y for x,y in zip(up,(F(23,20),6,1)))
print("three outward packed-tail coefficients",up)

# Quadratic identity and its two-point extremizer, with rational inputs.
for s,V in ((F(1,3),F(0)),(F(1,3),F(7,50)),(F(3,2),F(1,4))):
    b = s+V/s
    p = V/(s*s+V)
    for z in (b,b/9):
        for w in (0,z/3,z,3*b/2):
            assert max(0,1-w/z)**2 <= (1-w/b)**2
        assert p+(1-p)*max(0,1-b/z)**2==p
        assert (1-p)*b==s and (1-p)*b*b-s*s==V

beta = F(271772074279126736580-759407019371064967,10**24-291803558458345998)
T = F(7,2**23)
sp = F(23,2)
slack = beta-F(225,8)*T*sp
assert slack>0
print("conditional beta threshold exact slack",slack)
grid = 10**18
G = 1+F(1,grid)
eps = F(1,2**220)
assert 1000*(1+F(1,2**230))<1024
old = 224201827084073
joint_n = 155939673538953189365634
joint = -(-joint_n//695533608)
for j,coef,prefix,head,charge,cap in (
    (145,16,205,joint,740028303,224202233306763),
    (148,24,139,old,391225895,224202218309970)
):
    exponent = 2**j
    Z = 21*2**(j-6)
    assert Z>3**80
    L = F(69*(j-2),100)
    U = max(F(128),F(25*(j-1),36))
    assert F(51,50)*U<=sp**2
    C = F(2*exponent,3)
    phi = F(135,8)*U/C
    # Bisection with squaring certifies floor sqrt(Z) independently.
    lo,hi=0,1<<((Z.bit_length()+1)//2+1)
    while hi-lo>1:
        md=(lo+hi)//2
        if md*md<=Z:
            lo=md
        else:
            hi=md
    B=(F(23,20)+6/L)/lo+(1/L+F(5*3**40,4))/Z
    R=(coef*B+F(3936,25*Z))/F(157,50)**2
    R+=(prefix*(1+F(25*j,18))+512)/C
    rational=G*((R+phi+3*eps)/T**2+6*eps/T)
    square=(2*G/T)**2*F(225,10**6)*phi
    def passed(ticks):
        room=F(ticks,grid)-rational
        return room>0 and room**2>square
    assert passed(charge) and not passed(charge-1)
    assert cap==head+charge+2 and cap<224202369437801
    assert F(104,69)*Z+230<F(exponent,2)
    assert F(exponent,32)>320+10*2**33
    assert F(104,69)*Z+70<exponent
    assert phi<F(1,16)
    print("window gate",j,charge,cap,224202369437801-cap)

# Finite menu checked against complete adversarial target vectors, rather
# than deleting coarse buckets first. Clear masks indicate survivors.
orders=(3,3,9,9)
survivors=set()
for target in product(*(range(o) for o in orders)):
    survivors.add(sum(1<<k for k in range(9) if all(
        k%o!=a for o,a in zip(orders,target))))
winning=[mask for mask in range(512) if all(mask&v for v in survivors)]
assert winning==[511]
M,a=695533608,644012603
n=574688283790938890325728363
L,D=28131911385903468990,23017018406648292810
assert n%M==a
for p,o in zip((379,1567,1783,163,811),(3,3,3,9,9)):
    q=p*p
    assert pow(5,D,q)==1
    assert len({pow(3,j*L,q) for j in range(o)})==o
    assert pow(3,o*L,q)==1 and pow(3,o*L,p)==1
    assert len({pow(3,j*L,p) for j in range(o)})==o
for k in range(9):
    p=(379,1567,1783)[k%3]
    assert (n-pow(3,10+L*k,p*p)-pow(5,8,p*p))%(p*p)==p
print("full adversary menu replay",len(survivors),winning)

# Independently derive the unique common-root valuation without a
# characteristic-zero resultant determinant or the sealed verifier.
from ast import Assign, literal_eval, parse
from pathlib import Path

p=2447
cs, = [literal_eval(st.value) for st in
       parse(Path("sources/trace2447/verify.py").read_text()).body
       if isinstance(st,Assign) and getattr(st.targets[0],"id",None)=="cs"]
t=5**10
def ev(x,m):
    return sum(a*pow(x,j,m) for j,a in enumerate(cs))%m
def g(x,m):
    return (pow(x+t,27,m)-pow(x+t,20,m)+pow(3,540,m)-pow(3,113,m)+7986363)%m
assert p%4==3 and all(p%d for d in range(2,50))
assert cs[0]%p==573
common=[x for x in range(p) if ev(x,p)==g(x,p)==0]
assert common==[1075]
b=common[0]
slope=sum(j*a*pow(b,j-1,p) for j,a in enumerate(cs) if j)%p
assert slope==1054
lift=b+p*(-(ev(b,p*p)//p)*pow(slope,-1,p)%p)
assert lift==4674845 and ev(lift,p*p)==0 and g(lift,p*p)==974*p
print("2447 independent simple lift and valuation-one factor",lift,974)
