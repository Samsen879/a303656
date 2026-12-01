"""Check local likelihood increments and compute the full physical Fourier profile."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod

def local_density(p,k,a):
    m=p**k
    if a%m==0:
        return F(p**k,p**(2*((k+1)//2)))
    for j in range((k+1)//2):
        if a%p**(2*j)==0 and a%p**(2*j+1):
            return F(p**k,p**(2*j))*(1-F(1,p*p))/((p-1)*p**(k-2*j-1))
    return F(0)

def ramanujan_prime_power(p,k,a):
    m=p**k
    return m*(a%m==0)-(m//p)*(a%(m//p)==0)

for p in (7,11,23):
    for k in (1,2,3):
        m=p**k
        for a in range(m):
            assert local_density(p,k,a)-local_density(p,k-1,a)==F((-1)**k*ramanujan_prime_power(p,k,a),m)
        assert sum(local_density(p,k,a) for a in range(m))==m

d=11**2*23

def orbit(a,m):
    residues=[1]
    v=a%m
    while v!=1:
        residues.append(v)
        v=v*a%m
    return residues

u=orbit(3**8,d)
v=orbit(5**216,d)
print('shared prime-power orders',len(u),len(v))

def ramp(a):
    return ramanujan_prime_power(11,2,a)*ramanujan_prime_power(23,1,a)

ram=[ramp(a) for a in range(d)]
profiles=[]
for j in (8,80):
    hist=Counter((a+pow(5,j,d)*b)%d for a in u for b in v)
    profiles.append([sum(freq*ram[(n-a)%d] for a,freq in hist.items())
                     for n in range(d)])
den=d**3*(len(u)*len(v))**2
energies=[F(sum(a*b for a,b in zip(profiles[i],profiles[j])),den)
          for i,j in ((0,0),(0,1),(1,1))]
assert energies==[F(12,203729515)]*3
print('cyclic-profile energies',energies)

# Check the physical original labels are open in all four cells for the
# full exponent orbits, and check the two cited finite endpoint errors.
for M,r in ((216,71),(216,179),(1512,287),(1512,1043)):
    # 3 is not a unit modulo M.  Exponents of 3 are positive multiples of 8.
    a=pow(3,8,M)
    third=[a]
    while (next_residue:=third[-1]*a%M) not in third:
        third.append(next_residue)
    for j in (8,80):
        assert all(gcd(r-c-pow(5,j,M)*e,M)==1 for c in third for e in orbit(5**216,M))
X=5**2880
M,x=1512,3*X//5+5
Y=M*8192+17
s,t=3**1000+5**224,3**2008+5**296
for r,expected in ((287,F(619,704099)),(1043,F(498,704099))):
    left=x+1+(r-x-1)%M
    total=0
    count=0
    for n in range(left,x+Y+1,M):
        total+=ram[(n-s)%d]*ram[(n-t)%d]
        count+=1
    assert count==8192
    correction=F(total-count*ram[(t-s)%d],d*d)
    assert correction==expected
    print('physical endpoint',r%216,count,correction)
