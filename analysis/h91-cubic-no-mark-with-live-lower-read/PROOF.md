# H91: a cubic no-mark family that still reads the smaller prime 10531

Use [#3348](https://github.com/Samsen879/a303656/pull/3348)'s native locked index \(n=A+Bu\), \(A=E+St_0\), \(B=ST_0\), \(u\ge0\), and the same cofactor denominator \(Q\). In the Pell torus \(T=\gamma^n\) and
\[
F(T^2)=10000T^4W,\qquad F(Y)=Y^4+356Y^3+49286Y^2+356Y+1 .
\]
Both \(A\) and \(B\) are divisible by 3, so \(T^2\) always lies in the cube subgroup, even if the unconstrained torus intersects the roots of \(F\).

Fix \(\ell=10531\). Let \(p\) avoid \(110QB\), satisfy \(p=7\bmod12\), \(p=45609762\bmod\ell^2\), and split in \(\mathbb Q(\sqrt{10})\). Require that \(F\) have distinct split roots, exactly two of which are squares and none of which is a cube. Finally require \(\gamma^{(p-1)/\ell}\ne 1\) in a split coordinate. This last condition is unchanged under switching coordinates, because the norm-one coordinates are inverses. These primes are inert for the relative integer norm over \(\mathbb Q(\sqrt{11})\): at a root, the equation for \(Y+Y^{-1}\) has discriminant \(-70400=-11\cdot80^2\), so \(-11\) is a square modulo \(p\); as \(p=3\bmod4\), 11 is a nonsquare. The cubic exclusion gives \(v_p(W/Q)=0\) for every original index, regardless of the first lift depth. Thus these rows cannot mark the finite-panel ancestor core of [#3350](https://github.com/Samsen879/a303656/pull/3350).

The prime congruence gives \(v_\ell(p-1)=1\), and \(B=9036\bmod\ell\). The final condition therefore implies that the native tame period has \(\ell\) as a real divisor. The higher prime continues reading the lower-prime digit even though it cannot obstruct by odd valuation.

For positive density, take the compositum of \(\mathbb Q(\sqrt{10},\zeta_{12\ell^2})\) with the splitting fields of \(F(Y^2)\), \(F(Y^3)\), and \(Y^{2\ell}-78960998Y^\ell+1\). The congruence and factorization conditions are conjugacy invariant. At the primes in question, that last polynomial has a linear root exactly when either, hence both, split coordinates of \(\gamma\) are \(\ell\)-th powers. The explicit \(p_*=156511723\) meets the conditions. Its four nonzero \(F\)-roots are simple and \(p_*\nmid6\ell\), so the first two composite polynomials are squarefree modulo \(p_*\). The last is also squarefree: the two nonzero coordinate values are distinct at this split prime and \(p_*\nmid\ell\). Thus \(p_*\) is unramified in the compositum and its Frobenius conjugacy class has positive prime density by Chebotarev. Removing the finitely many excluded divisors preserves that density.

The replay independently proves that the native step modulo \(p_*\) has order \(10531\cdot2477\) and checks two authentic addresses with the same residue modulo 2477 that change the original lower valuation from 1 to 2. Both higher residues remain units, and both persist on the stated common stride. The unconstrained exponent \(A+(B/81)\cdot76667501\) genuinely lands on a raw root with odd \(p_*\)-valuation but does not lie on the original clock. Four explicit auxiliary Pell depth controls are also checked; they supply no actual mark. Neither the existence of a marked prime elsewhere nor a global integer norm is decided.

Use the hash-pinned `h91_first_joint_odd_veto.py` from [#3208](https://github.com/Samsen879/a303656/pull/3208).
```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B verify.py "$PINNED_NATIVE_SOURCE" | cmp EXPECTED.txt -
```
