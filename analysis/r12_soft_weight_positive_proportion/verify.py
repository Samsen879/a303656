from fractions import Fraction as F

labels = [3**c+5**d for d in (5,23) for c in (4,10,16)]
A = 11920928998128131             # n = 168*9*j + A
b = [(A-s)//9 for s in labels]
P = (19,47)
roots = {p: {j for j in range(p) if any((168*j+t)%p == 0 for t in b)}
         for p in P}
assert [len(roots[p]) for p in P] == [3,6]

W = []
hit = 0
for j in range(19*47):
    nroot = sum(j%p in roots[p] for p in P)
    w = F(3,4)**nroot
    W.append(w)
    hit += w*(j%19 in roots[19])
mean = sum(W)/len(W)
ratio = (sum(w*w for w in W)/len(W))/mean**2
assert (mean,hit/sum(W),ratio) == (
    F(6643,7144),F(9,73),F(89715245,88258898))

X, n = 3*10**18, 4145178291538367459
assert X < n <= 2*X and n%216 == 11 and n%7 == 5
assert (n-3**10-5**23)%47 == 0
for d,u in [(5,678657031),(23,677680469)]:
    assert n-3**4-5**d == 9*(u*u+866**2)
print(mean, hit/sum(W), ratio, n)

