from math import isqrt, prod

P = (7, 11, 19)
M = prod(p*p for p in P)
A,B,R,S,T = [3**(978+i) + 5**(726+j)
             for i,j in [(3,0),(1,2),(2,1),(0,6),(4,8)]]
X = 5**1468
assert max(A,B,R,S,T) < X and (B-A) % (2*M) == 0
K = 1 + (B-A)//(2*M)
f = lambda u: A + M*(u*u + (K-u)**2)
j = (K + isqrt(2*(X-A)//M - K*K))//2
u, v = j+1, K-j-1
n = f(u)
assert f(j) <= X < n < 2*X
assert n-B == M*((u-1)**2 + (v-1)**2)

def val(t,p):
    k = 0
    while t % p == 0:
        t //= p
        k += 1
    return k

assert [[val(n-t,p) for p in P] for t in (A,B,R,S,T)] == [
    [2,2,2], [2,2,2], [1,0,0], [0,1,0], [0,0,1]]
assert val(3**42-1,7) == 2 and val(3**882-1,7) == 3
print(n.bit_length())

from itertools import combinations
from math import lcm
ell=(3,7,11)
P=(7,547,67)
assert len(set(P))==3
for l,p in zip(ell,P):
    assert p%4==3 and all(p%x for x in range(2,isqrt(p)+1))
    assert next(i for i in range(1,2*l+1) if pow(3,i,p)==1)==2*l
w=[val(3**l+1,p) for l,p in zip(ell,P)]
assert all(e%2==1 for e in w)
depth=[e+3 for e in w]
mods=[p**e for p,e in zip(P,depth)]
L=lcm(*(v-v//p for p,v in zip(P,mods)))
M=prod(mods)
for k0 in (0,1,2):
    c=d=k0*L
    for nu,I in enumerate((J for j in (1,2,3) for J in combinations(range(3),j)),1):
        E=2*prod(ell[i]**2 for i in I)
        for i,(p,q) in enumerate(zip(P,mods)):
            A=(pow(3,c+3,q)+pow(5,d,q))%q
            B=(pow(3,c+1,q)+pow(5,d+2,q))%q
            T=(pow(3,c+3+E,q)+pow(5,d+L*nu,q))%q
            assert A==B and A!=T
            expected=0 if i not in I else w[i]+2*int(p in {ell[j] for j in I})
            assert val((A-T)%q,p)==expected
print("seven structural masks checked on three phases")

# Literal instance of the structural construction itself (r=1).
p,mod,l=7,7**4,3
L=mod-mod//p
c=d=L
X=5**(4*(max(mod,L,20)+L))
A=3**(c+3)+5**d
B=3**(c+1)+5**(d+2)
S=3**(c+3+2*l*l)+5**(d+L)
assert (B-A)%(2*mod)==0
K=1+(B-A)//(2*mod)
f=lambda u:A+mod*(u*u+(K-u)**2)
j=(K+isqrt(2*((X-A)//mod)-K*K))//2
assert f(j)<=X < f(j+1)
u=next(u for u in range(j+1,j+8) if (u*u+(K-u)**2)%7 and ((u-1)**2+(K-u-1)**2)%7)
v=K-u
n=f(u)
assert S<X<n<2*X and n-B==mod*((u-1)**2+(v-1)**2)
assert [val(n-z,p) for z in (A,B,S)]==[4,4,1]
print("structural literal r=1 target bit length",n.bit_length())
