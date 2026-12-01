# Derive split odd-conductor 4-rank and dyadic-lift obstruction

For odd split conductors derives the square-lift character and rank formula, including nonmaximal bases. All 32 ambiguous literal dyadic lifts are nonsquares for arbitrary positive exponents on the five-prime support, but this says nothing about the original square test. Exact norm and nonnorm controls replayed.

**The literal rank-7 \(C\) and genus-16 \(T\) remain UNKNOWN.** I proved an exact obstruction to the odd-conductor route. At every conductor supported on the five split primes \(3,5,13,79,179\), with arbitrary positive exponents, all **32 ambiguous lifts** of the original dyadic class are nonsquares. Two independent conductor characters, at \(5\) and \(13\), force this outcome. The same outcome occurs in an exact control where the original dyadic class **is** a square.

### Exact rank and lifting rule

Let \(D\equiv1\bmod4\) be positive and nonsquare, \(G=\operatorname{Pic}(\mathbb Z[\sqrt{-D}])\), and \(G_f=\operatorname{Pic}(\mathbb Z[f\sqrt{-D}])\). Suppose every prime dividing the odd integer \(f\) is prime to \(D\) and splits for \(-D\). Extension of ideals gives
\[
0\longrightarrow K\longrightarrow G_f\longrightarrow G\longrightarrow0,
\qquad
K\simeq\prod_{p^e\Vert f}(\mathbb Z/p^e\mathbb Z)^\times.
\]

Indeed, ideals prime to \(f\) correspond under extension and contraction. A kernel class is principal downstairs, and its generator modulo \(p^e\) has two unit coordinates in the split ring. The upstairs principal condition is that their ratio be \(1\). Every unit ratio is attained by CRT. The units \(\pm1\) of the original order are scalar, so they impose no additional quotient. This proof also applies when the original order is nonmaximal.

The map is surjective on two-torsion. In half-middle-coefficient notation, an ambiguous form of discriminant \(-4D\) is represented by \((d,0,D/d)\) or \((2d,d,(d+D/d)/2)\), where \(d\) is a saturated divisor of \(D\). This follows from the three reduced-form boundaries \(r=0,\ 2r=a,\ a=b\) for a form \((a,r,b)\). On the last boundary the basis change with first vector \((1,-1)\) gives the second type, up to changing the sign of the middle coefficient. Replacing the radicand by \(Df^2\) in these representatives gives ambiguous lifts of the same classes. Thus the increase in two-torsion rank is exactly the number of distinct primes dividing \(f\).

For each conductor prime \(p\), the Legendre symbol of a represented value prime to \(p\) defines a character on \(G_f\). On the \(p\)-component of \(K\), it is the Legendre symbol of the ratio of the two split coordinates. It is trivial on the other components. These characters detect \(K/K^2\), so an upstairs class whose image downstairs is a square is itself a square exactly when all conductor characters are positive. To see sufficiency, lift a square root from downstairs and divide its square out. The remaining kernel element has positive characters and hence lies in \(K^2\).

The order-two element in a conductor component is the ratio \(-1\). Twisting an ambiguous lift therefore toggles its sign at \(p\equiv3\bmod4\) and fixes it at \(p\equiv1\bmod4\). In particular, write \(r_4(G)=\dim_{\mathbb F_2}(G[2]\cap G^2)\) and let \(s_+\) count the conductor primes congruent to \(1\bmod4\). The fixed signs define a linear map \(\Lambda:G[2]\cap G^2\to\mathbb F_2^{s_+}\), and
\[
r_4(G_f)=r_4(G)+s_+-\operatorname{rank}\Lambda.
\]
Each class in \(\ker\Lambda\) has exactly \(2^{s_+}\) square ambiguous lifts. The other classes have none.

### Literal application and controls

For the literal \(C\), denote the original dyadic class by \(\tau=(2,1,(C+1)/2)\). Its untwisted lift has conductor signs \((2/p)\). The signs at \(3,79,179\) can be toggled, while the signs at \(5,13\) are both \(-1\) and fixed. The 32 lifts have exactly eight sign vectors. Increasing conductor exponents preserves this conclusion. **The failure of all 32 lifts leaves the original square test for \(\tau\) open.** Nor does it supply an ambiguous class encoding a new divisor of \(C\).

For the true norm \(73=3^2+8^2\), complete reduced-form computations give a square dyadic class downstairs. At split conductor \(11\), exactly one of its two ambiguous lifts is a square. At split conductor \(37\), both fail. For the nonnorm \(33\), the dyadic class already fails downstairs, and \(v_3(33)=1\). The calculation distinguishes the downstairs obstruction from the one caused by the auxiliary conductor.

### Standalone Python verifier

Run `python3 -I -B check.py` in this directory.
