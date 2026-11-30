from math import gcd, isqrt, lcm

D,d = 2396217167350200,2662463519278
b,v = 6406803,2026009
assert b*b-10*v*v == -1 and D == 100*v*(9*v-b) == 900*d
K,H = 23598564032,80834627480
J,L = 1135980824,1339*1522139
assert (J%1339,J%1522139)==(4,465130)
assert gcd(1339,1522139)==gcd(H,L)==1
n,T = K+H*J,H*L
N = 30*lcm(84,4259**2,163**2,103**2,2467**2,1459)

def mul(x,y,d,q):
    a,b=x; c,e=y
    return (a*c+d*b*e)%q,(a*e+b*c)%q

def pw(g,k,d,q):
    r=(1,0)
    while k:
        if k&1:r=mul(r,g,d,q)
        g=mul(g,g,d,q); k//=2
    return r

# Even exact period certifies norm +1; keep coordinates only mod N.
a0=isqrt(d); m,q,a=0,1,a0
x0,x,y0,y=0,1,1,0
for j in range(150878):
    x0,x,y0,y=x,(a*x+x0)%N,y,(a*y+y0)%N
    m=q*a-m
    q,r=divmod(d-m*m,q)
    assert not r and q>0
    a=(a0+m)//q
    assert ((m,q)==(a0,1))==(j==150877)
x,y=pw((x,y),3,d,N)
assert y%30==0
g=x,y//30

def tmod(n,q):
    y,w=pw(g,n,D,q)
    Z=2*y*w%q
    return (500*Z**4+180*Z*Z)%q

assert pw(g,n,D,84)[1]==0 and pw(g,T,D,84)==(1,0)
assert (tmod(K,103)+34)%103==51
y,w=pw(g,K+4*H,D,103)
assert (2*y*w)**2%103==25
for p,h,u in ((103,13,47),(2467,617,647)):
    assert pw(g,4*H,D,p)!=(1,0)
    assert pw(g,4*H*h,D,p*p)==(1,p*u)

for p,c,e,r in ((103,1,34,63),(2467,1,32,978),
                (4259,2,73,4017),(163,2,9,133)):
    assert gcd(4*D,p)==1 and p%4==3
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert pw(g,4*T,D,p*p)==(1,0)
    for step in range(4):
        assert (c*tmod(n+step*T,p*p)+e)%(p*p)==p*r

p=1459
assert pw(g,4*H*73,D,p)==(1,0)
assert 2*pw(g,4*K*73,D,p)[0]%p==1292
def tau(S,j,p):
    a,b=2,S
    for _ in range(j):a,b=b,(S*b-a)%p
    return a
assert all((500*Q*Q+180*Q+34)%p==0 for Q in (4,54))
assert [tau((2+4*D*Q)%p,73,p) for Q in (4,54)]==[1293,167]

# Square coordinates for t+2, in ascending powers of U=w^2.
out=[0]*5
for f in ((1,748022920,151550056689912000),
          (1,-748022560,151550103999024000)):
    for i,x in enumerate(f):
        for j,y in enumerate(f):out[i+j]+=x*y
assert out==[2,720,8000+720*D,16000*D,8000*D*D]
print(n,T,[6489,2412726,17108403,21679])
