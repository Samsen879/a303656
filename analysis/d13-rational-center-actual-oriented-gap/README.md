# Rational-center exclusion for native D=13 limb products

Frozen context #1912, fixed stock B=3^92378 and C=3^22610. This is an analytic gap separate from the finite aggregate-gcd gap in #2452. It excludes both signs of the physical difference under the original 13-cube orientation, but not all heights or other stocks.

**Lemma.** Take positive integers B>C of like parity, A=(B−C)/2, S=(B+C)/2, and Q=169AS. Let u,v be coprime positive integers, and w be nonnegative. Use the signed center
```text
c = 13 B (u²−v²)/(2uv).
```
Suppose 13 C² < 2 B and uv(4(w+1)²+169 C²) < 13 B. Every positive integer pair X,Y of product Q with |X−Y−c| ≤ w belongs to the two rational pairs
```text
(13(u/v) A, 13(v/u) S),  (13(u/v) S, 13(v/u) A).
```
The lemma holds for u<v as well, or one may swap the pair and the center sign.

**Proof.** For product q>0 and difference t, the first coordinate is F(t,q)=(t+√(t²+4q))/2 and the second is F(−t,q). F is 1-Lipschitz in its first argument by differentiation. Put q0=169 B²/4, so F(c,q0)=13uB/(2v) and F(−c,q0)=13vB/(2u). By rationalizing the square roots,
```text
F(t,q0)−F(t,Q) = 169 C²/[2(√(t²+169 B²)+√(t²+4Q))] < 1.
```
The strict bound uses √(t²+169 B²) ≥ 13B and the first hypothesis. Consequently the integers x=2vX−13uB, y=2uY−13vB obey |x|<2v(w+1), |y|<2u(w+1). Expanding the actual product gives
```text
13 B(vx+uy)+xy = −169 uv C².
```
The second hypothesis implies |13B(vx+uy)|<13B, so vx+uy=0. Coprimality gives x=uz, y=−vz with z integral; substitution gives z²=169 C². The two pairs follow.

**Native application.** Here v13(A)=1 and v13(S)=0. If u and v are 13-units the two possible first coordinates, when integral, have valuations 1 or 2, never the required 13³. For u=2,v=1,w=3^46189 the exact integer inequalities hold, the positive center is 39B/4, and the signed intervals are inside the physical height cutoff. There are exactly 2·3^46189 integer magnitudes in the resulting gap. Both signs are excluded. The actual integral pair (26S,13A/2), and its swap at negative sign, lie strictly within their signed windows and satisfy the literal product, but fail the cube condition in either orientation. Thus the absence of native indices is not the absence of integral product pairs.

Run `python3 -I -B verify.py` for the inequalities, exact integer endpoints, control, and comparison to the disjoint finite #2452 window. No scans or nonstandard libraries are required. This establishes one fixed analytic gap and makes no assertion about its complement.
