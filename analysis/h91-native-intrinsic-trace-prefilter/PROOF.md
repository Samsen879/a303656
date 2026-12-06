# H91: a degree-two trace prefilter before exact order and lift tests

Use the pinned H91 clock \(n=A+Bu\), \(C=\gamma^{2A}\), \(\beta=\gamma^{2B}\) and the denominator \(Q\) of [#3348](https://github.com/Samsen879/a303656/pull/3348). For an eligible prime put \(\chi=(10/p)\), \(N=p-\chi\). Since \(\gamma=(3+\sqrt{10})^{10}\), a multiple of the folded tame order \(d\) is
\[
L=\begin{cases}N/\gcd(N,20B)&\chi=1,\\N/\gcd(N,10B)&\chi=-1.\end{cases}
\]
Indeed the split scalar has order dividing \(p-1\), whereas in the nonsplit case the square of \(3+\sqrt{10}\) lies in the norm-one group of order \(p+1\). This calculation uses a gcd and no factorization of \(p-\chi\).

Write \(J(X)=X^2+356X+49284\) and let \(D_k(y+y^{-1})=y^k+y^{-k}\) be the Dickson trace. For every known multiple \(k\) of \(d\), a necessary condition for a hit is that
\[
\gcd(J(X),D_k(X)-\operatorname{Tr}(C^k))\bmod p
\]
is not constant. It is exact at \(k=d\): the roots of \(J\) are reciprocal traces of roots of the native \(F\), and equality of the powered traces implies one of the reciprocal orientations satisfies \(y^d=C^d\); that is exactly membership in \(C\langle\bar\beta\rangle\). The test needs only binary trace doubling. At 191 and 156511723 the simple filter rejects all roots. The original p=3108319 example rigorously separates the ambient and exact filter: both traces pass at \(L=518053\), but one modular order reduction proves \(d=3727\) and both fail at that order.

For a truly reached root, comparing \(y^k-C^k\) at any \(d\mid k\mid L\) gives the same depth as at \(d\), since \(k/d\) is a \(p\)-adic unit. Thus a candidate can be rejected before finding its exact order if no ambient survivor has a possible frozen-odd depth. An ambient survivor is not itself a reachability proof. Write \(z=y^k,U=C^k\). The ordinary reciprocal trace difference is \((z-U)(z-U^{-1})/z\); when the two orientations have the same residue it adds their depths. The signed anti-trace difference
\[
(z-z^{-1})-(U-U^{-1})=(z-U)(1+(zU)^{-1})
\]
instead has the single matched depth near \(U=\pm1\bmod p\), because the second factor is a unit there. On a nonsplit torus it can be tested by the scalar anti-invariant coefficient. This is complementary to [#3359](https://github.com/Samsen879/a303656/pull/3359)'s matrix count.

For a retained stride \(M\), the adjustable depth increases from \(h_0\) to \(h_0+v_p(M)\) by the odd-prime unit step expansion. A depth \(h_0\le e<h_0+v_p(M)\) is a held digit, not an intrinsic mark. The adjusted parity is always \(e-v_p(Q)\). The replay checks both split 5399 and nonsplit 10531 original depth-one steps and depth-two held charts. The actual downstream control at 25799 stays on the same 51599 tame address in both rows (2806 mod 25799), but its higher 25799 digit changes and permits a unit read when the retained condition is changed; the revised address keeps 51599 at exact depth two. Neither these examples nor this tool proves an intrinsic marked row or an integer norm witness.

Run `python3 -I -B verify.py "$PINNED_NATIVE_SOURCE"` with the hash-pinned `h91_first_joint_odd_veto.py` from [#3208](https://github.com/Samsen879/a303656/pull/3208); stdout matches `EXPECTED.txt`.
