from rank8 import D, d, ints
from math import gcd
Q=10368
H=5215595*d
def U(j,M):
    return (D(ints(M),1728*j,38)-1)%M
p,q=8566145281,67763063787851521
M=(p*q)**2
assert gcd(M,U(H,M))==p*q
assert gcd(6*H,U(H,6*H))==1
labels=(37555,75997550365)
assert all(H%j==0 for j in labels)
assert gcd(M,U(labels[0],M))==p
assert gcd(M,U(labels[1],M))==q
def prime_factors(n):
    out=[]
    i=2
    while i*i<=n:
        if n%i==0:
            out.append(i)
            while n%i==0:n//=i
        i+=1 if i==2 else 2
    if n>1:out.append(n)
    return out
def selected(t,b,M):
    a=gcd(H,b)
    r=t//gcd(t,a)
    u=r*a
    rd=1
    for l in prime_factors(r):
        rd=(rd*U(u//l,M))%M
    g=gcd(M,U(u,M))
    return g//gcd(g,rd)
tc=19683365544535
assert H%tc==0
assert {selected(tc,b,M) for b in (524121037,259)}=={p,q}
assert selected(labels[0],Q*labels[0],M)==p
assert selected(labels[0],Q*labels[0]//2,M)==p
print("PASS full-depth protected Pell label gcd",p,q,labels)
