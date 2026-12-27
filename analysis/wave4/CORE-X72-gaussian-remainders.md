# CORE-X72 — Gaussian remainders from a target-selected common divisor

Let S be a set of K distinct integer shift values in a fixed target interval, with |A-B| <= H for all A,B in S and H>=2. For A in S write R_A(n)=n-A. A legal output requires R_W(n)>=0 for its chosen W in S. First handle R_W=0 directly.

## A remainder policy with unrestricted target-dependent selection

At n, choose distinct legal shift values A,B and any nonzero Gaussian divisor delta of both R_A(n) and R_B(n). The divisor may be chosen by factoring, or by inspecting the whole physical menu. Choose legal shifts U,W and take a nearest Gaussian-integer remainder r of R_U(n) modulo delta. The certificate succeeds if N(r)=R_W(n). The same count below applies to the norm of any deterministic Gaussian expression in a fixed list of canonical centered remainders of the menu, the chosen seed shifts and delta, with the expression fixed for those seeds and delta. The quotients carrying n are excluded from that extension.

For every epsilon>0 the direct policy succeeds at O_epsilon(K^4 H^epsilon) distinct target integers, even when the choices of A,B,delta,U,W depend arbitrarily on n. Add at most K targets if direct zero output is allowed.

Proof. Fix A,B. The common-divisor condition gives delta | (B-A), so the possible delta, including associates, lie in a fixed finite set. For any fixed delta and U, every admissible n satisfies
     
    R_U(n) = A-U (mod delta).

Write R_U(n)=A-U+delta*z with z Gaussian integral. The nearest Gaussian quotients of R_U(n)/delta are exactly the translates by z of those of (A-U)/delta. Thus the set of remainders is fixed and every remainder in it has the same squared length, denoted L. Ties do not change L. It follows that n=W+L is the only possible successful target for the tuple A,B,delta,U,W. This is an equality of integers at the same target, with no use of a heuristic on norm parity.

For the count, a nonzero Gaussian integer g has, including associates, 4 times the product of (e+1) over its Gaussian prime exponents e as its number of divisors. For every eta>0 this is O_eta(N(g)^eta): outside the finite set of primes of norm below 2^(1/eta), use e+1<=2^e<=N(pi)^(eta*e). For each prime in the finite set, (e+1)/N(pi)^(eta*e) is bounded independently of e. Take g=B-A and eta=epsilon/2. Counting A,B,U,W proves the result. For the stated expression extension, choose a translation-invariant tie convention, for example coordinatewise rounding down at a tie. Then each canonical centered remainder is itself fixed, and n is again uniquely determined by W and the fixed output norm. A fixed number of additional shift choices only adds fixed powers of K.

As a further check on the role of the quotients, for fixed A,B,delta, every canonical nearest quotient of R_U(n)/delta is affine in n on the admissible targets, since its remainder is constant. A Gaussian-coefficient polynomial of total degree D in these quotients and in the canonical remainders therefore evaluates to a polynomial z(n) of degree at most D. The equality N(z(n))=n-W has at most max(1,2D) real solutions: for nonconstant z, its squared norm as a real-variable polynomial has even degree and positive leading coefficient, and for constant z the equality is linear. The polynomial must be fixed by the tuple, with no n-dependent coefficients or adaptive choice from an uncounted family of polynomials.

## The actual refined physical offsets

Use #3893 and #3898. For an admissible corner T=3^c, P=5^d, use the actual n(t)=T+P+r0+Mt with 0<=t<X, r0 the least positive refined offset, and M=4*49*121*3^(L+1). The ceiling r<=P/4 and 9/25<P/T<23/50 give 3T>n and 5P>n. Thus the physical menu has 0<=i<=c and 0<=j<=d, with all residuals positive. We have K<= (c+1)(d+1)=O(c^2), H<=T+P=exp(O(c)), and log X=(log 3)c/2+O(1). The number of successful offsets is X^{o(1)}. This rules out coverage of the whole refined interval or any of its offset classes modulo a fixed positive modulus as the corners grow. The separate endpoint r=0 has an immediate witness at (c,d).

The same bound on any [Y,2Y] uses K=O(log^2 Y) and H<=2Y, hence permits only Y^{o(1)} successes. Any fixed infinite arithmetic progression has order Y targets there. This obstruction applies even to adaptive selection of the common divisor and all menu indices.

## A divisor of a single residual with a nearby second shift

Allow delta to be any nonzero Gaussian divisor of R_A(n), and reduce R_U(n) modulo delta for a legal U satisfying |A-U|<=B. By the same translation argument this is nearest division of A-U modulo delta. The zero quotient is an available competitor for A-U, so the remainder norm is at most B^2 even though delta can vary arbitrarily with n. If the norm lands at another physical shift W, the target lies in [W,W+B^2]. On an offset progression of step M there are therefore at most K(1+floor(B^2/M)) possible targets. On the refined offsets M and X are both of order 3^(c/2). For every fixed 0<eta<1, choosing B<=X^(1-eta) gives o(X) successes, even without a common divisor condition. If A=U the remainder is zero and this reproduces the direct zero check.

## Exact positive example and scope

Take n=29, common shifts A=4 and B=14, delta=2+i, and dividend shift U=2. The residuals 25 and 15 are divisible by delta because both are multiples of 5=(2+i)(2-i). Nearest division gives 27=(2+i)(11-5i)-i. With W=28=27+1, the remainder norm 1 equals n-W. At n=34 the same divisor is still common and the quotient is 13-6i, giving the same remainder -i, while n-W=6. Both divisions were checked with exact rational rounding. This shows the gap between Euclidean norm closure and the exact output identity on the target class.

The result places no bound on policies that select a divisor of just one residual and use unrestricted shift gaps, or use unrestricted target-dependent quotient logic. It gives neither a proof of A303656 nor a full-menu counterexample. The policy uses no product-parity assumption of the kind obstructed in #3884, and allows full knowledge of n as opposed to the residue-only decision model of #3898.
