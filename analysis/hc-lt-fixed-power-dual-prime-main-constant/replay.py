from math import gcd, isqrt, log, sqrt

X, Q = 4096, 336
U = 2*X
norms = {a*a+b*b for a in range(isqrt(U)+1)
         for b in range(isqrt(U-a*a)+1)}
P = [p for p in range(3,U+1,4)
     if p**5 > X**2 and all(p%d for d in range(2,isqrt(p)+1))]
switched = [0]*(U+1)
for i,p in enumerate(P):
    for q in P[i+1:]:
        if p*q > U:
            break
        for a in range(1,U//(p*q)+1):
            switched[a*p*q] += a in norms
for m in range(1,U+1):
    large = [p for p in P if m%p == 0]
    assert len(large) <= 2
    direct = len(large) == 2 and m//(large[0]*large[1]) in norms
    assert switched[m] == direct

# 21 * beta_Q, with Q = 16 * 3 * 7.
b16 = (1,2,2,0,2,2,0,0,1,2,2,0,0,2,0,0)
def weight(a):
    return b16[a%16]*(1 if a%3 == 0 else 4)*(1 if a%7 == 0 else 8)
assert all(weight(a*w) == weight(a)
           for w in range(1,Q,4) if gcd(w,Q) == 1 for a in range(Q))

H = [3**c+5**d for c in range(X.bit_length())
     for d in range(X.bit_length()) if 2*(3**c+5**d) <= X]
print(sum(switched))
for r, mask in ((10,{0,2,8,10}), (14,{4,6,12,14})):
    G = [h for h in H if h%16 in mask]
    bins = [0]*Q
    for n in range(X+(r-X)%24,U+1,24):
        bins[n%Q] += sum(switched[n-h] for h in G)
    print(r,len(G),sum(bins),sum(v>0 for v in bins),sum(v*v for v in bins))

alpha, steps = 2/5, 100000
step = sqrt(1-2*alpha)/steps
s = [(j+0.5)*step for j in range(steps)]
print(f"{step/2*sum(log((1-alpha-x*x)/alpha)/(1-x*x) for x in s):.11f}")
