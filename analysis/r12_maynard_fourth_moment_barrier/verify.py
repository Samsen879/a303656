from fractions import Fraction as F

S = [[3**c+5**d for c in (4,10,16)] for d in (5,23)]
A = 443+1512*((max(map(max,S))+3024-443)//1512+1)
B = [[(A-s)//9 for s in row] for row in S]
def roots(p,row):
    return {j for j in range(p) if any((168*j+b)%p == 0 for b in row)}

P = (3,7,11,19,47)
H = {p: roots(p,B[0]) | roots(p,B[1]) for p in P}
assert [len(H[p]) for p in P] == [0,0,5,3,6]
assert roots(19,B[0]) == roots(19,B[1])
assert not roots(47,B[0]) & roots(47,B[1])

M = 3*7*11*19*47
N = S2 = S4 = S19 = 0
for j in range(M):
    if any(j%p in H[p] for p in (3,7,11)):
        continue
    hit = j%19 in H[19]
    d = 656 + (-656 if hit else 123) + (-656 if j%47 in H[47] else 96)
    N += 1
    S2 += d*d
    S4 += d**4
    S19 += hit*d*d
result = (F(N,M), F(S19,S2), F(S4*N,S2*S2), F(S4*M,S2*S2))
assert result == (F(6,11), F(288,16625),
                  F(662164019,502250000), F(7283804209,3013500000))
print(*(str(t) for t in result))

