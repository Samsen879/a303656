# CORE-X136 · A sharp cofactor floor for adaptive rectangle selection

Public input: `Samsen879/a303656`, `wave4/integration`, at `f3d3b109a8e13bbc612319bce4faa6e5a31d91c1`, and the four-residual identity supplied in the X136 brief. This is an intermediate obstruction. The representation conjecture remains open in this work.

## Exact extraction criterion

Fix the target n. For nonnegative c,d and positive k,l, put
$$
x=3^k3^c-3^c,qquad y=5^l5^d-5^d,qquad r=n-3^c-5^d.
$$
Take only rectangles with r-x-y>0. Write A=r(r-x-y), B=(r-x)(r-y), D=xy, g=gcd(A,D), U=A/g, H=D/g, and V=U+H. Thus B=A+D, gcd(U,V)=1, and AB=g²UV.

A positive integer is a Gaussian norm exactly when every prime congruent to 3 modulo 4 has even valuation. Coprimality therefore gives AB a norm if and only if U and V are both norms. Conditional on that product certificate, A and B are both norms exactly when g is a norm. Either norm diagonal then contains at least one norm residual provided one of its two factors shares no odd inert prime with the other. For positive factors, this follows by comparing inert valuation parities. The criterion extracts norms of the two diagonal products, with this extra check needed for original factors.

There is also an integral Gaussian construction for the coprime step. Given Z in Z[i] with N(Z)=UV, choose a Gaussian gcd of Z and U. Its norm is U. At a split prime dividing U, each conjugate prime occurs in Z with exponent at most its exponent in the rational integer U. At an inert prime the exponent in Z is half its exponent in U. At the ramified prime above 2 it is the exponent of 2 in U, while the exponent in the rational integer U is twice as large. Primes dividing V contribute nothing. This constructs the normalized factors from an existing product certificate.

## Progression obstruction

Let n be any positive integer congruent to 45 modulo 60. An adaptive selector may choose any positive legal rectangle after n is prescribed. Suppose it seeks an AB norm certificate together with g a norm, so that both diagonal products are norms. Every residual is odd. For a given 3-exponent e, its residue modulo 4 is -3^e, independently of the 5-exponent. If c and c+k have opposite parities then A and B are 3 modulo 4, ruling out the sought certificate. If the parities are equal and both even, this mod-4 test alone allows A and B. In that case both factors on either diagonal are 3 modulo 4, which disqualifies any extraction requiring a diagonal with no shared odd inert prime. Indeed, if the diagonal product is a norm then the two factors have identical inert parity supports, and each support is nonempty. Thus an extraction using a norm g and a diagonal with no shared odd inert prime requires c and c+k both odd.

On these odd rows all four residuals are units modulo 30. They are odd, and modulo 3 they reduce to minus a power of 5. Modulo 5 the powers of 3 are 2 or 3. Subtracting 5 to a positive power leaves their negatives, and subtracting 5⁰=1 gives -3 or -4. Hence g is coprime to 30, and exact lifting in the true gaps gives
$$
\begin{aligned}
v_2(H)&=4+v_2(k)+v_2(l),\\
v_3(H)&=c+\mathbf{1}_{2\mid l}(1+v_3(l)),\\
v_5(H)&=d+\mathbf{1}_{4\mid k}(1+v_5(k)).
\end{aligned}
$$
Here k is even. The first formula follows from the even-exponent lifting formula for 3 and from 5 being 1 modulo 4. For the second formula, 5 has order 2 modulo 3 and v₃(5²−1)=1. For the third, 3 has order 4 modulo 5 and v₅(3⁴−1)=1. In particular,
$$
H\ge 32\,3^c5^d,\qquad
g\le (3^k-1)(5^l-1)/32.
$$

Consequently the adaptive selector requiring g ≥ √D and 3^k5^l ≤ 3^c5^d cannot extract on this entire progression. Indeed D < (3^c5^d)² there, whereas g ≥ √D would give H ≤ √D. The condition on shifts permits both shifts and both starting indices to grow. More generally the selector is obstructed whenever √D < 32·3^c5^d. Mixed-parity rows and pairs of even rows are excluded for this extraction rule by the mod-4 argument above.

The constant 32 is attained, including by successful extraction. Take n=345, c=d=1, k=2, l=1. The residuals in row order are 337, 317, 313, 293, with respective norm coordinates (9,16), (11,14), (12,13), (2,17). Here D=480 and g=1. The pair on the A diagonal is coprime, since its gcd divides 44 and neither factor is divisible by 2 or 11. This also shows a successful extraction can occur above the forbidden range of the selector based on g.

These restrictions leave open Gaussian norm products using small g, as well as other ways of extracting a residual.
