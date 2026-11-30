from fractions import Fraction as F

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
b = nu//10+1
aq,aa = nu//5,13*nu//50
M = 1024*27*P*13
assert M==93002850929664 and M<5**20
assert b<aq<aa and 3*aa+1<nu-6
assert 8*(3*aq+20)<5*nu and 8*(2*aa+b+20)<5*nu
assert 100*(aa+21)<36*nu and 25000<5**30
assert 1000*(K+U)>999*C and 3**999>2*5**680
assert C//1000>300 and 2**300>2*G*5**30
assert 10*3**16<9*5**11 and C>10000
assert 2**16*5**352*9**10000<10**10000
assert 998*5**32>4800*1000*G
assert 1001*5**32<4900*1000*G
assert 2*3**30*1000<5**30 and 2*U<C and K+U<C
assert K+U-2*(U+W)>2 and U>=2
assert F(1,141)-F(1,142)>F(1,25000)
assert F(1,168)-F(1,170)>F(1,25000)

for lo,hi,vlo,vhi in (
    (F(7049,100),F(7101,100),0,20),
    (F(8399,100),F(8501,100),40,60),
):
    assert lo*lo>4900+vlo*vlo and hi*hi+1<4800+vhi*vhi
assert (104+20-F(7049,100))*142<8000
assert (104+40-F(8501,100))*168>9500
assert (104-F(7101,100))*141>4000
assert 9500-8000>2*625

def dif(m):
    Q = G*m
    h = [(pow(3,a,Q)+pow(5,d,Q))%Q
         for a,d in ((C,C),(K+U,U),(K,U+W))]
    d,t = (h[0]-h[1])%Q,(h[1]-h[2])%Q
    assert d%G==t%G==0
    return d//G,t//G

cell = ((64,2,16,4,6),(27,3,2,0,6),(103,103,0,2,89),
        (127,127,73,3,23),(131,131,0,9,96),(151,151,0,17,58))
for m,l,mark,s,k in cell:
    e = 8 if l==2 else 1
    R = 2*m if l==2 else m
    j = e*R
    d,t = dif(j)
    p,A = 104*pow(5,nu,j)%j,1+s*s
    f = (d+t*k+A*k*(k-1))%j
    assert f%e==0
    q = f//e*pow(p//e,-1,R)%R
    if l==2:
        assert q%2==(t-A)%2==0
        v,c = (q-p)//2,(t-A)//2
    else:
        half = pow(2,-1,m)
        v,c = (q-p)*half,(t-A)*half
    assert ((c-s*(p+v)+A*k)**2+v*v)%m==mark
assert dif(13)[0]==0  # Extra physical cell s=k=0.

def root(s,n):
    Q = 5**n
    d,t = dif(625*Q)
    assert d%625==0
    A,z,j = 1+s*s,0,1
    while j<Q:
        j = 5 if j==1 else min(j*j,Q)
        z = (z-(d//625+(t-A)*z+625*A*z*z)
             *pow(t-A+1250*A*z,-1,j))%j
    return z

# Critical residue 82 mod 125, with a noncentral prefix at level 4.
z = [root(82+125+i*5**4,13) for i in range(4)]
q = z[2]-2*z[1]+z[0]
c = z[3]-3*z[2]+3*z[1]-z[0]
assert q%5**11==0 and q%5**12
assert c%5**12==0 and c%5**13

H,h1,h2 = 3**12+5**16,3**12+5**4,3**9+25
d,T = (H-h1)//2,(h1-h2)//2
p,s,k = 12*5**8,-32,-142500
A,c = 1+s*s,(T-1-s*s)//2
E,rem = divmod(d+T*k+A*k*(k-1),24*5**6)
assert rem==0 and E%5 and (A//25*E-2*c*s)%25==0
V = F(E,25)-p//2
Y = p+V-k*s
X = c-s*Y
N = (X+k)**2+V*V
assert N.denominator==1
assert tuple(int(N)%m for m in (64,27,103,127,131,151))==(
    9,5,36,105,1,46)
n = H+2*N
assert n==302288487620 and H<n<=2*H
for h,(x,y) in zip((H,h1,h2),((X+k,V),(X,Y),(X+1,Y+s))):
    u,v = (-7*x+24*y)/25,(-24*x-7*y)/25
    assert u.denominator==v.denominator==1
    assert 2*(u*u+v*v)==n-h
print("PASS: native hull barrier, jet limits, exact smaller witness")


# Both critical branches have a unit cubic coefficient, by the
# rational function for the root of the reduced implicit equation mod 5.
dd,tt=dif(3125)
assert dd%625==0 and dd//625%5
for s in (82,43):
    v=(tt-1-s*s)%5
    assert v and (-dd//625)*4*s*(v+2*s*s)%5
