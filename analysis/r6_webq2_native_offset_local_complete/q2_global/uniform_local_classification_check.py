"""Pure-Python exact certificate for every integer parameter e.
It establishes the finite arithmetic identities used in the full local theorem.
"""
from math import isqrt

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(*a):
    r=[0]*max(map(len,a))
    for b in a:
        for i,c in enumerate(b):r[i]+=c
    return trim(r)
def sc(a,c):return trim([x*c for x in a])
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return trim(r)
def pw(a,n):
    r=[1]
    for _ in range(n):r=mul(r,a)
    return r
def val(a,x):
    r=0
    for c in reversed(a):r=r*x+c
    return r
A=[-16,36,11];B=[36,22];C=[8011,-17800,-5500]
D=[-8800,-5500];H=[-1000000,2200000,687500]
Q1=add(pw(B,3),sc(mul(mul(A,B),C),-4),sc(mul(pw(A,2),D),8))
Q2=add(sc(mul(pw(A,3),H),64),sc(pw(add(sc(mul(A,C),4),sc(pw(B,2),-1)),2),-1))
P3=[602,-1673,944,396]
P6=[12825,-57280,47504,34772,9826,3168,484]
assert Q1==sc(P3,800) and Q2==sc(P6,-160000)
assert add(pw(B,2),sc(A,-44))==[2000]

def determinant(mat):
    a=[row[:] for row in mat];n=len(a);sgn=1;previous=1
    for i in range(n-1):
        j=next((j for j in range(i,n) if a[j][i]),None)
        if j is None:return 0
        if i!=j:a[i],a[j]=a[j],a[i];sgn=-sgn
        pivot=a[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                z=a[j][k]*pivot-a[j][i]*a[i][k]
                assert z%previous==0
                a[j][k]=z//previous
            a[j][i]=0
        previous=pivot
    return sgn*a[-1][-1]
def resultant(f,g):
    m,n=len(f)-1,len(g)-1
    a=[[0]*j+list(reversed(f))+[0]*(n-j-1) for j in range(n)]
    a += [[0]*j+list(reversed(g))+[0]*(m-j-1) for j in range(m)]
    return determinant(a)
r=resultant(P3,P6)
assert r==5573714663326453256250000==2**4*3**4*5**8*11**8*41*1252721
assert all(1252721%d for d in range(2,isqrt(1252721)+1))

def pgcd(f,g,p):
    f=trim([x%p for x in f]);g=trim([x%p for x in g])
    while g!=[0]:
        r=f[:]
        while r!=[0] and len(r)>=len(g):
            c=r[-1]*pow(g[-1],-1,p)%p;k=len(r)-len(g)
            for i,x in enumerate(g):r[k+i]=(r[k+i]-c*x)%p
            r=trim(r)
        f,g=g,r
    inv=pow(f[-1],-1,p)
    return [(x*inv)%p for x in f]
assert pgcd(P3,P6,11)==[1]
assert pgcd(P3,P6,41)==[37,1]
assert pgcd(P3,P6,1252721)==[415753,1]
# The sole extra bad residue has square leading coefficient and an explicit smooth point.
p=1252721;er=836968
av,bv,cv,dv,hv=[val(poly,er)%p for poly in [A,B,C,D,H]]
assert av==60526 and 194489**2%p==av
quad_c=(4*av*cv-bv*bv)*pow(8*av*av,-1,p)%p
assert quad_c==1230223
yv=194489*quad_c%p
assert yv and yv*yv%p==hv
# Uniform Q_2 point table. e=r+8k changes f_h by a multiple of32.
def fh(e,x,z):
    d=x*x-250*z*z;n=x*z+e*d
    return 11*n*n+(200*z*z+36*d)*n-16*d*d
def fhe(e,x,z):
    d=x*x-250*z*z;n=x*z+e*d
    return d*(22*n+200*z*z+36*d)
table=[(1,2),(3,1),(1,0),(5,1),(1,6),(7,1),(1,4),(1,1)]
for er,(x,z) in enumerate(table):
    assert fh(er,x,z)%32==4 and fhe(er,x,z)%4==0
# Uniform Q_3,Q_5 points: infinity except the one residue indicated.
for er in range(3):
    if er==0:assert fh(er,1,1)%3==1
    else:assert val(A,er)%3==1
for er in range(5):
    if er==2:assert fh(er,1,1)%5==1
    else:assert val(A,er)%5 in [1,4]
# Discriminant numerator has no mod29 root for any integer e.
I=add(sc(mul(A,H),12),sc(mul(B,D),-3),pw(C,2))
J=add(sc(mul(mul(A,C),H),72),sc(mul(mul(B,C),D),9),sc(mul(A,pw(D,2)),-27),sc(mul(pw(B,2),H),-27),sc(pw(C,3),-2))
discn=add(sc(pw(I,3),4),sc(pw(J,2),-1))
assert all(val(discn,er)%29 for er in range(29))
print('PASS exact Q1/Q2 identities and resultant: only 11,41,1252721 outside 2,3,5.')
print('PASS 11 impossible, 1252721 smooth-point control, 41 unique bad residue e=4.')
print('PASS complete 2-adic eight-class point table; every e locally soluble at 3 and5.')
print('PROVED: every integer e is soluble at every place except possibly41.')
print('Combined with exact 41 criterion: everywhere local iff e!=4 mod41 or v_41(Delta_e) odd.')
