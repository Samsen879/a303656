"""Check the frozen obstruction through pair-difference moments in F_31051."""
from collections import Counter
from itertools import combinations
from math import prod

P,M=31051,23
roots=[pow(9,225*r,P) for r in range(M)]
assert len(set(roots))==M and all(pow(root,M,P)==1 for root in roots)


def moment(a,b,c):
    return ((a-b)**2+(b-c)**2+(c-a)**2)%P


assert all(moment(*triple) for triple in combinations(roots,3))
fingerprints=Counter()
for i,j,k in combinations(range(M),3):
    fingerprint=prod(moment(roots[i*a%M],roots[j*a%M],roots[k*a%M])
                     for a in range(1,M))%P
    fingerprints[fingerprint]+=1
assert fingerprints=={6560:253,10846:506,26911:506,1798:506}
print("B0 1,771 triples and four nonzero modular resultant fingerprints",dict(fingerprints))
