from collections import Counter
from fractions import Fraction as F
from itertools import combinations

P = (7,19,31,11,71)
t = 566731091
assert t%216 == 11 and all(t%l == 3 for l in P)

def tag(c,d,u,v,l):
    return (pow(3,c+2*u,l)+pow(5,d+18*v,l))%l

def live(c,d):
    return [(u,v) for u in range(315) for v in range(5)
            if all(tag(c,d,u,v,l) != 3 for l in P)]

phases = [(c,d) for c in range(2) for d in range(18)
          if (1,2,2,0,1,2,0,0)[(11-3**c-5**d)%8]
          and ((11-5**d)%3 or (11-5**d)%27 in (9,18))]
c,d = max(phases,key=lambda z:len(live(*z)))
S = live(c,d)
assert (c,d,len(S)) == (0,5,1341)

p,q = 43,127
H = Counter()
for u,k in Counter(u%63 for u,v in S).items():
    for v in range(7):
        H[tag(c,d,u,v,p),tag(c,d,u,v,q)] += k
A = [sum(H[x,y] for y in range(q)) for x in range(p)]
B = [sum(H[x,y] for x in range(p)) for y in range(q)]
n = 7*len(S)
assert sum(A) == sum(B) == n
g = F(p*q,n*(p-1)*(q-1))
U = [[g*(n-A[x]-B[y]+H[x,y]) for y in range(q)] for x in range(p)]

ell = F(5407686363684509,5796623360354400)
V = F(6596538701637223364875576721456129,
      77162428309189300957372500000000000000)
b = 1+V/(1-ell)

def psi(z):
    return (z-ell)*(z-b)**2/(ell*b*b*z) if z>b else F(0)

def slope(z):
    return (2*z-ell-2*b)/(ell*b*b)+1/z**2 if z>b else F(0)

tot = [sum(row) for row in U]
def two(x,s):
    return 64*psi(s/64)+63*psi((tot[x]-s)/63)

lo = [y for y in range(q) if B[y]<67]
tie = [y for y in range(q) if B[y]==67]
assert (len(lo),len(tie)) == (58,9)
prefix = [sum(row[y] for y in lo) for row in U]

def head(C):
    return [prefix[x]+sum(row[y] for y in C) for x,row in enumerate(U)]

def value(S):
    return sum(two(x,s) for x,s in enumerate(S))/(p*q)

best,C = max((value(head(C)),C) for C in combinations(tie,6))
assert C == (35,42,56,89,104,108)
a = head(C)
delta = [row[81]-row[51] for row in U]
assert 51 in lo and 81 in tie and 81 not in C
assert (B[51],B[81]) == (66,67) and delta[0]<0<delta[14]
better = value([x+y for x,y in zip(a,delta)])
linear = sum((slope(a[x]/64)-slope((tot[x]-a[x])/63))*delta[x]
             for x in range(p))/(p*q)
assert better-best >= linear > 0
out = [z*10**15//1 for z in (best,better,better-best,linear)]
assert out == [2073388420,2073458482,70061,67007]
print(*out)

v = sorted(U[5])
prefix = [F(0)]
for z in v:
    prefix.append(prefix[-1]+z)
def block(i,j):
    return (j-i)*psi((prefix[j]-prefix[i])/(j-i))

states = {0:(F(0),())}
for k,expected in enumerate(((127,), (41,127), (27,99,127)),1):
    states = {j:max((s+block(i,j),ends+(j,))
                    for i,(s,ends) in states.items() if i<j)
              for j in range(k,q+1)}
    s,ends = states[q]
    assert ends == expected
    print(k,ends,s*10**15//q)
