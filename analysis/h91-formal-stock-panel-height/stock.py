from itertools import combinations
from math import gcd, isqrt, prod

d,g = map(int,input().split())
Q = (13,17,29,37,41,43,47,53,59,61,67,71,79,83,89,97,101,103,
     107,109,113,127,131,137,151,163,167,173,179,181,193,211,227,
     233,239,251,263,271,281,283,293,307,313,331,347,359,367,379,
     419,431,439,443,463,467,479,487,503,547,563,587,593,643,
     739,751,787,839,991,1051,1187,1423,1447,1451,1459,1543,
     1747,1879,2011,2083,2143,2179,2203,2243,2467,2539,3011,
     4007,4243,4259,17923)
assert g==600836544 and len(set(Q))==89 and prod(Q)==d
assert all(all(q%a for a in range(2,isqrt(q)+1)) for q in Q)

W=((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1),(-2,4,1),(-8,4,1))
for q in Q:
    assert all(a*b*c%q for a,b,c in W)
    for i,j in combinations(range(6),2):
        a,b,c=W[i]
        u,v,z=W[j]
        x,y=(c*v-b*z)%q,(a*z-c*u)%q
        if (a*v-b*u)%q:
            hit=bool(x and y)
        else:
            assert x or y
            hit=False
        assert hit==(i<4<=j)

P,N=prod(q-2 for q in Q),prod((q-1)**2 for q in Q)
K=4*P+28**2*(P//27)+36**2*(P//35)-4*(27+35)
T=P+sum(P//(q-2)*((q-1)**2-(q-2)) for q in Q)
a=sum(q-3 for q in Q)
I=1+2*a+sum(q*q-4*q+6 for q in Q)+a*a-sum((q-3)**2 for q in Q)
assert 0<K*2**748<N and 0<(6*T-8*I)*2**735<N

B0=191000933993150650579927834110314511253760426637629936980908869110498102416
D=d//17923
assert B0**3<=D<(B0+1)**3
assert gcd(B0,d)==263 and gcd(B0-1,d)==1
print("PASS exact six-word counts and explicit one-integer height bracket")
