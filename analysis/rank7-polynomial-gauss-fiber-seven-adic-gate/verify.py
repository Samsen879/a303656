from hashlib import sha256
from math import comb

def val(f,x):
    y=0
    for c in reversed(f):
        y=y*x+c
    return y

def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            h[i+j]+=a*b
    return h

def norm(a,b):
    aa,bb=mul(a,a),mul(b,b)
    n=max(len(aa),len(bb))
    aa += [0]*(n-len(aa))
    bb += [0]*(n-len(bb))
    return [x+y for x,y in zip(aa,bb)]

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
C,r=divmod(val(G,t),441*39929)
assert r==0 and C.bit_length()==832 and C%7==1
G1=[7**i*sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28))
    for i in range(28)]
assert all(x%7==0 for x in G1)
assert [x//7%7 for x in G1]==[0,5]+[0]*26

J=[5381284837157576493968095334131490299256700951879210,
   -229608164970562433477333547624,115317583173713826811253039696,
   -37901072305583309832938956677457113765162456,
   90522836455120946958258013249,419896848249333107808546023793,
   5381284837157576560703925766973939987866125002085904]
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "4d1fadf79a04c3c2ac9f8b868b710caa9c2dc778646a87be547367a0b553ec46"
)
assert val(J,t)%7==1 and 5 not in {x*x%7 for x in range(7)}

F=norm([1],[0,0,0,2])
assert F==[1,0,0,0,0,0,4]
# The derivative is 3Y^5 mod 7, and the constant term is 1.
assert [i*x%7 for i,x in enumerate(F)][1:]==[0]*5+[3]
for u in range(1,7):
    x=t+7*u
    j=7**6+4*(x-t)**6
    target=j*val(G,x)
    assert target%7**7==0
    assert (target//7**7)*pow(u,-1,7)%7==4

# Divide the two substituted polynomials by 7^2.
u=[-1,-4,1,7]
v=[-2,2,2]
assert [5*c%7 for c in norm(u,v)]==(
    [c%7 for c in mul([5,0,5],[5,0,5])]+[0,0]
)
print("J*: fail; scalar countercontrol: all six lift; polynomial test: fail")
print("nonconstant square-leading control: pass in Gauss completion")
