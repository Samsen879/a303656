from fractions import Fraction as F
from math import isqrt, prod

def prime(q):
    return q > 1 and all(q % d for d in range(2, isqrt(q)+1))

def up(x, y=1):
    return -(-x//y)

p, ell, scale = 36343, 673, 10**24
assert prime(p) and prime(ell) and p-1 == 54*ell
readers = [q for q in range(2*ell+1,p,4*ell) if prime(q)]
assert readers == []

inv = scale
for q in range(7,p,4):
    if prime(q):
        inv = up(inv*q,q-1)
row = up(inv*p,(p-1)**2*ell)
assert row == 101659971178437573

H = {pow(9,u,p) for u in range(ell)}
assert len(H) == ell and H == {pow(5,18*u,p) for u in range(ell)}
D = [0]*p
for x in H:
    for y in H:
        D[(x-y)%p] += 1
rho_max = F(sum(n*n for n in D),ell**4)
b_inv = pow(pow(5,5,p),-1,p)
rho_E = F(sum(D[t]*D[t*b_inv%p] for t in range(p)),ell**4)

B = (7,19,31,11,71)
M = prod(B)
J = [d for d in range(18) if (11-pow(5,d,27))%3
     or (11-pow(5,d,27))%27 in (9,18)]
ks = [sum(all((pow(9,u,q)+pow(5,d+18*v,q))%q != 3 for q in B)
          for u in range(315) for v in range(5)) for d in J]
assert J[ks.index(max(ks))] == 5 and max(ks) == 1341
W, E = 216*M, 3+M*(8*pow(M,-1,216)%216)

# Frozen upper certificates from PR #238.
C_cert = F(272962975397210,10**18)
K = F(15007470831624601,14371504259765625)
avg_old = F(227803047565269,10**18)
max_old = F(230534015944024,10**18)

m = F(1341,1575)
ratio_E = m*ell*(rho_E-F(1,p))
ratio_all = ell*(rho_max-F(1,p))
C_E = C_cert-F(row,scale)*(1-ratio_E)
C_all = C_cert-F(row,scale)*(1-ratio_all)
S_B = m*F(M,prod(q-1 for q in B))
q_E = C_E*K/(S_B+C_E*K)

s = C_all/F(273,10**6)
factor = s/(1-(1-s)*max_old)
print(W,E,ks)
print(p,ell,len(readers),row,rho_E,rho_max)
print(ratio_E,ratio_all,up(C_E*10**18),up(C_all*10**18))
print(up(q_E*10**18),up(factor*avg_old*10**18),
      up(factor*max_old*10**18))

