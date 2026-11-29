from fractions import Fraction as F
from math import gcd, isqrt, prod

B = (7,19,31,11,71)
M, r = prod(B), 11
W = 216*M
n0 = 3+M*((r-3)*pow(M,-1,216)%216)

phases = [(c,d) for c in range(2) for d in range(18)
          if (r-pow(3,c,8)-pow(5,d,8))%8 in (1,5)
          and ((r-pow(5,d,27))%3 or (r-pow(5,d,27))%27 in (9,18))]
counts = [
    sum(all((pow(9,u,q)*3**c+pow(5,d+18*v,q))%q!=3 for q in B)
        for u in range(315) for v in range(5))
    for c,d in phases]
assert phases[counts.index(max(counts))] == (0,5)
print(W,n0,counts)

p = 36343
assert all(p%d for d in range(2,isqrt(p)+1))
def orbit(a):
    out,x = [1],a%p
    while x!=1:
        out.append(x)
        x = x*a%p
    return out

a,b = orbit(9),orbit(pow(5,18,p))
assert gcd(len(a),315)==gcd(len(b),5)==1
cnt = [0]*p
for u in a:
    for v in b:
        cnt[(u+pow(5,5,p)*v)%p] += 1
assert cnt[41]==22
rho = sum(F(n,len(a)*len(b))**2 for n in cnt)
m = F(max(counts),1575)*F(cnt[41],len(a)*len(b))
gap = m*(1-F(1,p))-rho
assert gap>0
print(p,len(a),len(b),rho,m,gap)

c,d,a,b = 1204,1031,675531417,541137810
assert (c%2,d%18)==(0,5)
assert all((pow(3,c,q)+pow(5,d,q))%q!=3 for q in B)
assert (pow(3,c,p)+pow(5,d,p))%p==41
n = 3**c+5**d+a*a+b*b
assert n%W==n0
print(c,d,a,b,n%W)

