from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,M = 2**120,2**72,432*343
q,w = 4304109499,4322983723
Q,J = q*w,32*M
xs=(4315119463,4389077131,4305279523)
ys=(4326129427,4326129439)
ps=(19,23,163,167)
s,t=3**33+5**41,3**41+5**33
h=t-s
n0=1428056216230616132961699010649753788
a=n0%M
assert X<n0<=2*X and a%432==220
assert (n0-s)%(xs[0]*ys[0]*19)==(n0-t)%Q==0
assert all(z%7!=0 or (z%49==0 and z%343!=0) for z in (n0-s,n0-t))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
assert all(prime(n) and n%4==3 for n in (q,w,*xs,*ys,*ps))
assert gcd(prod((q,w,*xs,*ys,*ps)),h*M)==1

def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)
def V(cap,p):
    terms={1:F(1)}
    for l in range(11,cap+1,4):
        if l!=p and h%l and prime(l):
            terms.update({m*l:g*F(2,l-2) for m,g in terms.items()
                          if m*l<=cap})
    return sum(terms.values())
def branch(x,y,p):
    core=sorted((q,w,x,y))
    K=Q*x*y
    assert min(core)**5>X and prod(core[1:])<=2**128<K
    assert K*min(core)>Z**2
    cap=min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert cap>=1
    c=crt(crt((a-s)%M,M,0,y*x*p),M*y*x*p,h,Q)
    low=F((a-s)*pow(K*p,-1,M),M)
    high=F(h*pow(M*x*y*p,-1,Q),Q)
    phase=F(c,M*K*p)
    assert (phase-low-high).denominator==1
    return V(cap,p),phase,low

tab={(x,y,p):branch(x,y,p) for x in xs for y in ys for p in ps}
jp=((J+19*23-1)//(19*23))*19*23
r=jp%M
js=list(range(J+(r-J)%M,2*J+1,M))
assert jp in js and max(js)<min(q,w,*ys) and 2*max(js)*max(ys)<Q
addr={j*pow(y,-1,Q)%Q for j in js for y in ys}
assert len(addr)==len(js)*len(ys)
counts=[sum(j%L==0 for j in js) for L in (1,19,23,19*23)]
assert counts[0]-counts[1]-counts[2]+counts[3]==sum(
    j%19!=0 and j%23!=0 for j in js)

pairs=[]
D=X//(Q*ys[0])
for x in xs:
    for xp in xs:
        for p in ps:
            for pp in ps:
                m,mp=x*p,xp*pp
                if x!=xp and abs(mp-m)>D and gcd(mp-m,Q)==1:
                    pairs.append((m,mp,(mp-m)*pow(m*mp,-1,Q)%Q))
for m,mp,d in pairs:
    assert gcd(d,Q)==1
    for n,np,d2 in pairs:
        f=(mp-m)*n*np-(np-n)*m*mp
        assert (f%Q==0)==(d==d2)
        if f==0:
            assert (m,mp)==(n,np)
cnt=Counter(d for m,mp,d in pairs)

m,mp=xs[0]*19,xs[1]*23
_,ph,low=tab[xs[0],ys[0],19]
_,php,lowp=tab[xs[1],ys[0],23]
assert low!=lowp
for j in js:
    u=h*j*pow(M*ys[0],-1,Q)*(pow(m,-1,Q)-pow(mp,-1,Q))%Q
    assert (j*(ph-php-low+lowp)-F(u,Q)).denominator==1

print("slice",a,a%432,n0%343)
print("first factors",*[str(tab[xs[0],ys[0],p][0]) for p in ps])
print("frequencies and ratios",r,counts,len(addr))
print("primitive pairs / collision energy",len(pairs),
      sum(k*k for k in cnt.values()))
