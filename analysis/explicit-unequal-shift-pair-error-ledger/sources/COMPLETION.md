# Explicit completion for pinned modular inverse rectangles

This gives an explicit constant for the completed-sum stage in the pinned A303656 unequal-shift proof. It covers simultaneous mod-\(3\), mod-\(5\) and eligible mod-\(4\) pins, including singular multipliers and exact interval endpoints. The geometric, progression and tie estimates remain separate stages of the full pair theorem.

## Exact graph count and usable bounds

For integers \(Q\ge1\), \(e\mid Q\), a unit class \(\alpha\bmod e\), and any integer \(k\), let
\[
 \mathcal G=\{(x,y)\bmod Q:\ (x,Q)=1,\ x\equiv\alpha\bmod e,\ xy\equiv k\bmod Q\}.
\]
There is one value of \(y\) for each permitted \(x\). Reduction of units from \(Q\) to \(e\) is onto by the prime-power decomposition, so \(|\mathcal G|=G=\varphi(Q)/\varphi(e)\).

Let \(P_1,P_2\) be finite consecutive runs of integer progressions of respective positive steps coprime to \(Q\), with lengths \(M,N\) counted exactly. The count \(C\) is over \(P_1\times P_2\) with residues in \(\mathcal G\), keeping repetitions from full periods. Define \(c_Q=2^{\omega(Q)+\mathbf1_{2\mid Q}}\), and for \(j=1,2\) write
\[
 D_j(Q)=\sum_{d\mid Q}
     \frac{H_{\lfloor Q/(2d)\rfloor}^{\,j}}{d^{j-1/4}},
 \qquad H_s=\sum_{r=1}^s\frac1r,\quad H_0=0.
\]
Then
\[
 \boxed{\;
 \left|C-\frac{GMN}{Q^2}\right|
 \le c_Q Q^{3/4}(e\gcd(k,Q))^{1/4}
          \left(D_2(Q)+\frac{M+N}{Q}D_1(Q)\right).
 \;}
\]
At \(Q=1\), the right side is zero and \(C=MN\). The multiplier may be zero or any divisor multiple. This is an absolute error. There is no lower bound on either progression length.

In particular one may use
\[
 D_2(Q)\le \tfrac73(1+\log Q)^2,\qquad
 D_1(Q)\le\tau(Q)(1+\log Q).
\]
The first uses \(\sum_{d\ge1}d^{-7/4}\le1+\int_1^\infty x^{-7/4}dx=7/3\), and the second drops \(d^{-3/4}\). For an entirely rational replay of a finite instance, replace \(H_h\) with \(1+\lceil\log_2 h\rceil\) for \(h>0\), and replace \(d^{1/4}\) by \(\lceil d^{1/4}\rceil\). Raising the resulting upper bound to the fourth power gives a rational comparison, with the factor \(c_Q^4Q^3e\gcd(k,Q)\) evaluated exactly.

## An explicit elementary complete-sum factor

Write \(e_q(z)=\exp(2\pi iz/q)\) and
\[
 {\cal K}(a,b;q)=\sum_{\substack{z\bmod q\\(z,q)=1}}e_q(az+bz^{-1}).
\]
The inherited elementary bound can be made explicit:
\[
 |{\cal K}(a,b;q)|\le c_q q^{3/4}\gcd(a,b,q)^{1/4}.
\]

For a prime \(p\), sum \(|{\cal K}(a,b;p)|^4\) over both frequencies modulo \(p\). Orthogonality gives \(p^2\) times the number of ordered unit quadruples with equal sums and equal inverse sums. If the common sum is nonzero, equal inverse sums fix the common product. For each ordered first pair there are at most two second pairs. With common sum zero there are \(p-1\) first pairs and \(p-1\) second pairs. Thus the quadruple count is at most \(3(p-1)^2\). A nonzero frequency pair has an orbit of size \(p-1\) under \((a,b)\mapsto(au,b/u)\), with constant Kloosterman magnitude. Its fourth power is at most \(3p^2(p-1)\), so the magnitude is at most \(3^{1/4}p^{3/4}\). The zero pair gives \(p-1\).

At \(p^k\), strip the common \(p^u\), where \(u=\min(v_p(a),v_p(b),k)\) and a zero coefficient has infinite valuation. If \(u<k\), reducing the unit variable gives a factor \(p^u\) and a sum at \(p^{k-u}\). The fully zero case is immediate. It remains to handle at least one unit coefficient and exponent \(k\ge2\). Put \(f=\lfloor k/2\rfloor\), \(m=\lceil k/2\rceil\). Express every unit as \(z+p^m t\), with \(z\) a unit modulo \(p^m\) and \(t\bmod p^f\). Expanding the inverse modulo \(p^k\) leaves a linear additive character in \(t\). The sum vanishes unless
\[
 a z^2\equiv b\bmod p^f.
\]
If exactly one coefficient is a unit, there are no such roots. If both are units, the number of roots modulo \(p^f\) is at most two for odd \(p\) and four for \(p=2\). At odd \(p\) use the field root bound and the unique lift given by the unit derivative. At \(2\), after dividing by one solution the equation is \(w^2\equiv1\), with at most four roots. For \(f\ge3\) one of \(w-1,w+1\) has valuation one and the other must have valuation at least \(f-1\), giving \(w\equiv\pm1\bmod2^{f-1}\); \(f\le2\) is immediate. Thus the primitive sum is at most \(2p^m\) at odd \(p\) and \(4p^m\) at \(2\), and \(m\le3k/4\). Restoring the stripped factor gives the common-divisor exponent \(1/4\). Finally CRT multiplies the prime-power sums, with unit frequency rescalings. This gives the stated \(c_q\) and accounts for every zero or singular local frequency.

## Completion with the pin and interval weights

The Fourier coefficient of the pinned graph at \((a,b)\) is
\[
 C_{\cal G}(a,b)=
 \frac1e\sum_{u=0}^{e-1} e_e(-u\alpha)\,
                 {\cal K}(a+uQ/e,bk;Q).
\]
First taking gcds modulo \(Q/e\), and then restoring the lost factor \(e\), gives
\[
 \gcd(a+uQ/e,bk,Q)
 \le e\gcd(k,Q)\gcd(a,b,Q).
\]
Here \(\gcd(a,bk,Q/e)\le\gcd(k,Q)\gcd(a,b,Q/e)\), by checking prime valuations. This proves the needed bound on \(C_{\cal G}\) with the explicit complete factor. The zero pair is kept at its exact value \(G\).

For a progression of unit step \(u_1\) and length \(M\), its finite exponential sum at nonzero frequency \(a\bmod Q\) is at most \(Q/(2|a u_1|_Q)\), with \(|\cdot|_Q\) the distance to \(0\bmod Q\). This is the geometric progression formula and \(\sin(\pi r/Q)\ge2r/Q\) for \(0\le r\le Q/2\). Full periods vanish at nonzero frequency. Its zero coefficient is \(M\). Since multiplication by \(u_1\) preserves divisibility by \(d\mid Q\), the sum of its absolute coefficients over nonzero frequencies divisible by \(d\), after division by \(Q\), is at most \(H_{\lfloor Q/(2d)\rfloor}/d\). Counting both signs also bounds the middle frequency when \(2\mid Q\). The second progression obeys the same bound with its own step.

Expand
\[
 \gcd(a,b,Q)^{1/4}
       \le \sum_{d\mid\gcd(a,b,Q)}d^{1/4}.
\]
In the two nonzero frequencies, the preceding sums give \(D_2(Q)\). When exactly one frequency is nonzero, the other gives \(M/Q\) or \(N/Q\), producing the \(D_1(Q)\) term. The zero pair contributes \(GMN/Q^2\) exactly. These computations prove the boxed inequality.

## Real endpoints and the inherited chart constant

For a real interval of length \(L_i\) and progression step \(u_i\), put \(\lambda_i=L_i/u_i\). Its exact count differs from \(\lambda_i\) by at most one for either choice of inclusion of either endpoint. This includes a closed singleton and an empty interval. Replacing \(MN\) by \(\lambda_1\lambda_2\) costs at most
\[
  (G/Q^2)(\lambda_1+\lambda_2+1)
\]
in the main term. This cost is added to the boxed error when comparing to the real rectangle density.

Here is the application to the pinned A303656 rectangles. Write \(h=t-s>0\) for an even difference of eligible original shifts on either physical cut \((L,U]\). The determinant chart has \(a=gA>0\), \(b=gB\), \((A,B)=1\), and reduced equation \(Ad-Bc=\delta\). The normalized rectangle is in \(|b/a|,|c/a|\le1\). The inherited reduced class modulo \(15\) uses \(D=\gcd(A,15)\), \(E=15/D\). Its graph modulus is \(Q=Dq\), where \(q=A\) or \(2A\), and its first-coordinate pin has modulus \(e=D\). The other progressions have step \(E\), with factors \(2\) for parity where the modulus is odd. The graph uses \(B,c\) or the affine coordinates from the odd chart. For the latter one can use \(c\) itself as the second progression coordinate when its specified parity is odd. The table and class pins appear in the bundled proofs.

The additional mod-\(4\) pin for \(v_2(h)=1\) has the following explicit substitutions. For odd \(A\), the coordinates are \(r=B/2,w=c/2\) and the modulus is \(Q=DA\) with \(e=D\); each remaining progression has step \(2E\). The multiplier is \((A\widetilde d-\delta)/4\) modulo \(Q\). Division by \(4\) is multiplication by a unit. For even \(A\) take \(Q=4DA,e=4D\); use \(B,c\) with step \(E\) and multiplier \(A\widetilde d-\delta\). These steps are units modulo \(Q\) because the remaining primes in \(E\) divide neither \(A\) nor \(2D\). The first-coordinate pin is a unit at primes in \(D\) and at the prescribed mod-\(4\) pin when present. All required scalars cover singular odd-prime multipliers as well. The reductions for even \(h/2\) in the earlier proof use exact norm halving and inherit the same graph bounds on each of their cuts.

In these charts \(A\le Q\le60A\), \(e\le60\), and
\[
 \gcd(A,k)=\gcd(A,\delta),\qquad
 \gcd(k,Q)\le(Q/A)\gcd(A,\delta).
\]
The first relation follows by reducing the lifted multiplier modulo \(A\), where the denominators of an odd pivot are units. The graph coordinate intervals have lengths at most \(2A,2gA\) before their unit progressions, also after the affine changes that shorten them. Consequently \((M+N)/Q\le6g\) and endpoint replacement costs at most \(5g\). This gives, for any of the stated rectangles, the explicit bound
\[
 |\Delta_{\rm rect}|
 \le 5g+3240\,g\,\tau(Q)^2(1+\log Q)^2
                      A^{3/4}\gcd(A,\delta)^{1/4}.
\]
Indeed \(Q^{3/4}(e\gcd(k,Q))^{1/4}\le60^{5/4}A^{3/4}\gcd(A,\delta)^{1/4}<180 A^{3/4}\gcd(A,\delta)^{1/4}\), \(c_Q\le2\tau(Q)\), and the bracket in the boxed bound is at most \(9g\tau(Q)(1+\log Q)^2\).

For \(0<\epsilon\le1\), set \(j=\lceil4/\epsilon\rceil\). The inherited rectangle form
\[
 |\Delta_{\rm rect}|
 \le C_{\epsilon,\mathrm{rect}}\,
                g A^{3/4+\epsilon}\gcd(A,\delta)^{1/4}
\]
therefore holds with the explicit, deliberately coarse constant
\[
 C_{\epsilon,\mathrm{rect}}
 =5+194400(1+4/\epsilon)^2(2j)^{2^{j+1}}.
\]
For this conversion, \(\tau(Q)\le(2j)^{2^j}Q^{1/j}\). For each prime \(p\ge2^j\) use \((a+1)\le2^a\le p^{a/j}\). For smaller primes \((a+1)p^{-a/j}\le (1-p^{-1/j})^{-2}\le(2j)^2\), and there are at most \(2^{j-1}\) of them. Also \(1+\log Q\le(1+4/\epsilon)Q^{\epsilon/4}\), so the cost in \(Q\) is at most \(Q^\epsilon\le60A^\epsilon\). The divisor-sum or factored bounds above can be used directly in place of this coarse uniform constant.

For a fixed chart and sector, this also prices the sum over pivots if at most \(K_0\) rectangles per \((g,A)\) are provided. With determinant \(J_0>0\) and \(gA\le T\), sum the preceding bound using
\[
 \sum_{A\le Z} A^{3/4+\epsilon}\gcd(A,\delta)^{1/4}
 \le Z^{7/4+\epsilon}\sum_{d\mid\delta}d^{-3/4}.
\]
This follows by expanding the common divisor and bounding the multiples of \(d\) by \(Z/d\). The resulting upper bound is
\[
 K_0 C_{\epsilon,\mathrm{rect}} T^{7/4+\epsilon}
 \sum_{g\mid J_0}g^{-3/4-\epsilon}\sum_{d\mid J_0/g}d^{-3/4},
\]
per chosen sequence of reduced classes and sector. One can multiply by a supplied bound on the number of classes or sectors. The lemma itself applies uniformly to every even \(0<h=t-s\le U-2\), with no restriction to a shorter shift range. For real \(X\) the physical cuts are \((0,\lfloor X\rfloor]\) and \((\lfloor X\rfloor,\lfloor2X\rfloor]\). Their exact inclusions are retained in the original determinant regions. This bound prices each rectangle chosen for those regions.

## Controls and remaining stages

The replay includes two native canonical pairs in the physical class \(8\bmod60\). At \(s=4,t=14,n=248\) use vectors \((10,12),(3,15)\). The rotated chart has \(A=20,Q=400,e=20\) and \(\gcd(k,Q)=5\). At \(s=2,t=652,n=2828\) use \((15,51),(24,40)\). The rotated chart has \(A=5,Q=25,e=5\), again with \(\gcd(k,Q)=5\). The rotation preserves determinant and the norm sum. Each atom is tested for both exact physical-cut endpoint conventions and an open or closed graph-interval endpoint. The remaining controls include composite and prime-power lifts with zero multipliers, and a pin-frequency shift where the gcd grows by exactly the pin factor.

The source pair theorem combines rectangle completion with bounded-variation geometric covers and their area errors, summatory totient progressions, and tie and boundary handling. Those constants still require pricing. The active signed-tail surcharge and the score stay fixed. The explicit rectangle constant is a constituent of the unequal-shift error, while the full \(C_\epsilon\) and a concrete finite onset remain open.

## Replay

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
