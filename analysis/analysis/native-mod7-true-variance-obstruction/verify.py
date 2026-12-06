from fractions import Fraction
W = [0]*7
for d in range(18):
    u = (17-pow(5,d,27)) % 27
    w = 1 if u == 0 else 4 if u % 3 or u % 9 == 0 else 0
    for c in (0,2,4):
        W[(pow(3,c,7)+pow(5,d,7)) % 7] += w
assert W == [9,21,12,33,12,24,24]
assert sum(W) == 135
assert Fraction(sum((7*w-135)**2 for w in W), 7**3*162**2) == Fraction(29,11907)
print(W, 'exact normalized residue variance', Fraction(29,11907))
