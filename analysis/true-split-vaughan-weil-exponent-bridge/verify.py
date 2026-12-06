from fractions import Fraction as F
from math import isqrt

X, p, J, B, r = 2**22, 331, 432*49, 9940, 11
S, T = 3**9+5**7, 3**3+5
Z = isqrt(isqrt(X**3))
prime = lambda n: n > 1 and all(n%d for d in range(2,isqrt(n)+1))
qs = [q for q in range(X//(8*p)+1, X//(6*p)+1)
      if q%12 == 7 and prime(q) and (T-S)%q]
assert prime(p) and p%12 == 7 and p**3 > X and p**13 < X**6
assert (T-S)%p and (T-S)%r and B%216 == 4
assert (B-T)%16 == (B-S)%16 == 4
assert all((B-u)%7 or (B-u)%49 == 0 for u in (S,T))
assert all(q>p and q*q>Z and r*q<=Z and p*q>Z for q in qs)

def check(s,t,lo,hi,mode):
    cell = range(B+J*((lo-B)//J+1), hi+1, J)
    a = r if mode else 1
    D, h = J//4*a, (t-s)//4
    hits = []
    for q in qs:
        v0 = ((B-t)//4)*pow(q,-1,J//4)%(J//4)
        if mode:
            z = (-h*pow(q,-1,r))%r if mode==1 else 0
            v0 += (J//4)*((z-v0)*pow(J//4,-1,r)%r)
        y = F((-h*pow(q,-1,p)-v0)*pow(D,-1,p)%p,p)
        left,right = [(F(x-t,4*q)-v0)/(D*p) for x in (lo,hi)]
        direct = [(q,n) for n in cell if (n-s)%p==(n-t)%q==0
                  and (not mode or (n-(s if mode==1 else t))%r==0)]
        assert (right-y)//1-(left-y)//1 == len(direct)
        hits.extend(direct)
    err = len(hits)-F(len(cell),a*p)*sum(F(1,q) for q in qs)
    return hits,(err>0)-(err<0)

print(len(qs),qs[0],qs[-1])
for s,t in [(S,T),(T,S)]:
    print(s,[check(s,t,X,2*X,j) for j in range(3)])
print(check(S,T,X,4624564,0),check(S,T,4624564,2*X,0))

