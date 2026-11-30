from fractions import Fraction

def hits(p):
    out = [0]*p
    for i in range(11):
        for j in range(11):
            t = (pow(3,630*i,p)+pow(5,5+90*j,p)) % p
            out[t] |= 1 << (11*i+j)
    return out

sizes = [121-(a|b).bit_count() for a in hits(23) for b in hits(67)]
bad = [s for s in sizes if s < 105]
assert bad == [100] and sum(sizes) == 121*22*66
print(Fraction(len(bad),len(sizes)), Fraction(sum(bad),sum(sizes)))
