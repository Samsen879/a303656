# Genus obstructions for two classes of anchored rational Gram paths

Fix the even-quartic [#88](https://github.com/Samsen879/a303656/pull/88) data \(M_*=\begin{pmatrix}450&609\\609&7578\end{pmatrix}\) and \(D_i=\operatorname{diag}(a_i,b_i)\) from \((1,9),(5,81),(25,1),(125,729)\). A necessary condition for a rational Gram path is that each \(\det(M-D_i)\) be a square in the parameter field. For two specified line families this alone rules out **every** nonconstant rational reparametrization, without bounding its degree or denominators.

1. **Every fixed rank-one direction from the anchor.** Write the nonzero rational symmetric rank-one direction as \(E=\lambda vv^{\mathsf T}\) with \(v\ne0\) and \(\lambda\ne0\), and \(Q_i=M_*-D_i\). The real positive definite order \(Q_0\succ Q_1\succ Q_3\succ0\) gives \(0<h_0<h_1<h_3\), where \(h_i=v^{\mathsf T}Q_i^{-1}v\). The determinant lemma gives \(\det(Q_i+sE)=\det(Q_i)(1+\lambda h_i s)\). Each \(\det(Q_i)\) is a nonzero rational square. If all determinants became squares at nonconstant rational \(s(t)\), their product for \(i=0,1,3\) would give a point with nonconstant \(s\) on the double cover with radicand \(\prod_{i=0,1,3}(1+\lambda h_i s)\). There are three distinct finite simple roots and one branch at infinity, hence genus one.

2. **The four lines \(M_i(s)=D_i+s Q_i\).** The own-label determinant is automatically a square. The other three are quadratic polynomials with pairwise disjoint simple roots, as verified below directly over the integers. Thus their square classes over \(\overline{\mathbb Q}(s)\) are independent: evaluating a valuation at a root belonging to only one radicand forces its binary coefficient to be zero in any square relation. On adjoining all three square roots, the cover has degree eight, exactly six branch values with inertia two, and no branch at infinity because all degrees are even. Riemann–Hurwitz gives \(2g-2=-16+6\cdot4=8\), so \(g=5\).

Over characteristic zero a nonconstant rational reparametrization with all these square roots would induce a nonconstant morphism from the smooth projective line to the corresponding smooth projective cover. This contradicts [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) in both cases. Other rational curves in matrix space, variable rank-one directions, and integer points not arising from a rational family are not excluded.

The final control below parametrizes the square conditions for \(s,s+1,s(s+1)\), where the three square classes are dependent; merely counting three conditions is insufficient.

```python
from itertools import combinations
from sympy import Matrix, symbols, Poly, discriminant, resultant, expand
s,t=symbols('s t')
D=[Matrix.diag(a,b) for a,b in [(1,9),(5,81),(25,1),(125,729)]]
M=Matrix([[450,609],[609,7578]])
for i in range(4):
    Qi=M-D[i]
    assert Qi[0,0]>0 and Qi.det()>0
    f=[expand((D[i]+s*Qi-D[j]).det()) for j in range(4) if j!=i]
    assert all(Poly(g,s).degree()==2 and discriminant(g,s)!=0 for g in f)
    assert all(resultant(g,h,s)!=0 for g,h in combinations(f,2))
for i,j in [(0,1),(1,3)]:
    E=(M-D[i])-(M-D[j])
    assert E[0,0]>0 and E.det()>0
z=(t-1/t)/2
assert expand(z*z+1-((t+1/t)/2)**2)==0
print("PASS all determinants, 12 resultants and a dependent-square control")
```
