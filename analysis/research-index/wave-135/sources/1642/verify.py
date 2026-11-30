from hashlib import sha256
from math import comb, gcd, isqrt

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def add(a,b):
    out=[0]*max(len(a),len(b))
    for f in (a,b):
        for i,x in enumerate(f):
            out[i]+=x
    return out

def gcd_degree(a,b,p):
    def trim(f):
        f=[x%p for x in f]
        while f and not f[-1]:
            f.pop()
        return f

    a,b=trim(a),trim(b)
    while b:
        inv=pow(b[-1],-1,p)
        while len(a)>=len(b):
            v=a[-1]*inv
            i=len(a)-len(b)
            for j,c in enumerate(b):
                a[i+j]-=v*c
            a=trim(a)
        a,b=b,a
    return len(a)-1

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
g=[sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28))
   for i in range(28)]
N,der=g[:2]
C,r=divmod(N,441*39929)
assert r==0 and C.bit_length()==832 and gcd(N,der)==1
assert 39929==100**2+173**2 and gcd(100,173)==1

# Coefficients in d=X-t.
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
J=add(add(mul(U,U),mul(V,V)),[0]+add(mul(W,W),mul(Z,Z)))
K=73357241204652568100409148
assert J[-1]==K*K and gcd(J[0],C)==1
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
H=[0]+[-v for v in mul(J,g)]
assert len(H)==35 and H[-1]%11
assert gcd_degree(H,[i*H[i] for i in range(1,35)],11)==0

assert gcd(U[0],V[0])==2*21**8
assert gcd(U[-1],V[-1])==4*863
assert 863%4==3 and all(863%p for p in range(2,isqrt(863)+1))
assert N%863 and gcd(K,863**2)==863
assert (W[-1]%863,Z[-1]%863)==(270,509)
assert (N%27,N%343,der%3,der%7)==(9,98,1,5)

for f in ([49,1,2,1],[49,5,0,1]):
    h=[0]+[-x for x in f]
    assert gcd_degree(h,[i*h[i] for i in range(1,len(h))],11)==0
assert (49+5*7+7**3)%49==35
assert 5 not in {i*i%7 for i in range(7)}
print("genus 16; exact scalar support; matched divisor-class controls")
