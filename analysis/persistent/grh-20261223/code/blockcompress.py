"""Here: python3 -I -B -S code/blockcompress.py | cmp - code/receipts/blockcompress.txt"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from realblock import mm, add, neg, transpose

# Compress into the three residue classes and the singled-out position.
# On their orthogonal complement each shifted matrix is scalar.
G=[[int(i==j)*[21,21,21,1][i] for i in range(4)] for j in range(4)]
I=[[int(i==j) for i in range(4)] for j in range(4)]
C=mm([[1]*4 for _ in range(4)],G)
D=mm([[3*int(i%3==j%3)-1 for i in range(4)] for j in range(4)],G)
E=[[int(i==j==3) for i in range(4)] for j in range(4)]
def inertia(M,s):
    L=mm(G,add((1,M),(F(1,2**30),I)))
    assert L==transpose(L)
    return neg(L)+60*(s+F(1,2**30)<0)

cases=[]
for err,x,y in product([0,F(1,2**48),F(-1,2**48)],[1,0],[1,0]):
    A=add((x,I),(157,C),(err,E))
    B=add((y,I),(-89,D),(-err,E))
    for t,h in [(1,0),(2,0),(0,1),(0,2),(F(1,2),F(1,4)),(1,1)]:
        v=1-t*x
        s=v*v-h*x*y
        P=add((1,I),(-t,A))
        S=add((1,I),(-2*t,A),(t*t,mm(A,A)),(-F(h,2),mm(A,B)),(-F(h,2),mm(B,A)))
        ok=(v>=0 and s>=0)
        bad=inertia(P,v)+inertia(S,s)
        assert bad<=6 if ok else bad>=61
        cases.append((ok,bad))
print("two-block trials",len(cases),"true max negatives",max(b for v,b in cases if v),
      "false min negatives",min(b for v,b in cases if not v),"PASS")
