# Wave 307 independent native D=13 audit

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Both results concern the fixed native stock \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), \(S=(B+C)/2\), \(Q=169AS\). The source pins retain the original chart and the exact limb-orientation dependency. [File pins](indices/blobs.json) · [Dependency graph](indices/dependencies.json)

## Literal orientation and height bound

For the original positive chart write \(as=A\), \(dt=S\), \(X=169ad\), \(Y=st\), and \(26U=169(a^2+d^2)+s^2+t^2\). The native congruence \(s\equiv8t\bmod13\) places the sole \(13\)-factor of \(A\) on \(a\): \(d,t,s\) are \(13\)-units, because \(S\) is a unit and \(s\equiv8t\). Thus \(v_{13}(X)=3\). This orientation remains fixed for both physical signs of \(X-Y\).

Since \(S\) is odd and \(26U\) is even, \(a,s\) have the same parity. As \(A\) is even, both are even, so \(X,Y\) are even. At 3, the trace head \(U\equiv2\bmod3\) makes \(26U\equiv1\bmod3\). Its value is the number of \(3\)-units among \(a,d,s,t\) modulo 3. Each pair \((a,s),(d,t)\) contributes at most one unit because each product has valuation \(K=22610\). There is exactly one unit in total. Consequently the \(3\)-orders of the two limbs sum to \(2K\), and one is strictly greater than \(K\). Its stride is \(m=2\cdot3^{K+1}\) if it is \(Y\), or \(13^3m\) if it is \(X\).

The actual height bound follows by grouping the crossed terms. Put \(L=169a^2+t^2\), \(M=169d^2+s^2\). Then
\[
L+M=26U,\qquad LM=(X-Y)^2+169B^2,\qquad
169U^2=LM+(L-M)^2/4.
\]
For \(U\le V=\lfloor\sqrt{2B^2+25}\rfloor\) this gives \(|X-Y|\le r_{\max}=\lfloor\sqrt{169(V^2-B^2)}\rfloor\). Membership in this magnitude range alone does not certify height or native coordinates. [Original chart](sources/1912/README.md) · [Exact limb orientation](sources/2444/README.md)

## #2452 residual-stock exclusion

Verified at `536cba6e192ab0228cac2ad6a3d0870db005309a`. Write \([a_0,b_0]=[\lfloor5r_{\max}/8\rfloor+173,\lfloor5r_{\max}/8\rfloor+173+262144m-1]\). If \(z\) is the selected high-ternary limb, then \(z-Q/z\) is the physical difference for \(z=X\) and its negative for \(z=Y\). For a branch giving the closed signed interval \([t,u]\) in this variable, the normalized positive index \(j\) obeys
\[
(jT)^2-tjT-Q\ge0,\qquad (jT)^2-ujT-Q\le0.
\]
I evaluated these inequalities at the two normalized endpoints and the adjacent indices. In particular a zero at either end is retained. The resulting counts are for the full four stride intervals before applying additional masks.

For positive integer indices in spans \([L_i,U_i]\), let \(P\) be their product with multiplicity. If \(W\mid Q\), \(T_i\mid W\) and \(T_i j\mid Q\), then \(j\mid P\) and \(j\mid (W/T_i)(Q/W)\). The prime-wise inequality \(\min(b,a+c)\le a+\min(b,c)\) gives \(j\mid (W/T_i)\gcd(P,Q/W)\). A strict inequality \(L_i>(W/T_i)\gcd(P,Q/W)\) excludes every index in that span. Overlap of index spans causes no problem. The exact equality case \(Q=24,W=T_i=4,j=6\) has a genuine divisor, so the strict comparison is needed. Also, the fixture \(R=15,j\in[6,10]\) attains \(G=15\) without a divisor, so a large aggregate gcd alone does not decide existence.

| Physical sign | High-ternary limb | Normalized indices | Lower endpoint bits | Divisibility cap bits |
|---|---|---:|---:|---:|
| Negative | \(Y\) | 200,540 | 110,581 | 36,731 |
| Negative | \(X\) | 28 | 110,568 | 36,720 |
| Positive | \(Y\) | 61,604 | 110,579 | 36,731 |
| Positive | \(X\) | 92 | 110,570 | 36,720 |

The two exact GMP replays at block sizes 16 and 32 used \(W=16\cdot3^{2K}\cdot2197\). Each produces the same 882-bit gcd and all four strict size bounds, with 262,264 branch-labelled indices. The SHA-256 of the lowercase hexadecimal gcd is `8812c745369e290c20f91b73a2a681fb8aca2967abd9fd16ddd210fa54dd3f5e`. The product of \(s\) consecutive factors is a degree-\(s\) polynomial in the block index. The initialization computes its forward differences exactly modulo the residual stock. Updating the difference array in increasing order uses the prior value in its next slot. Short tails are multiplied individually. Composite modulus and overlapping spans require no extra hypotheses.

The masked replay is separate. It performs exact remaining divisibility checks on 18,998, 6, 5,804 and 8 retained candidates, respectively, with zero hits. The unmasked gcd proof already excludes all four spans and does not depend on the masks. The #2444 exact allocation replay also matched its own distinct bounded certificate. [16-block receipt](receipts/2452-16.txt) · [32-block receipt](receipts/2452-32.txt) · [Masked receipt](receipts/2452-masked.txt) · [Earlier allocation replay](receipts/2444.txt)

## #2453 rational-center descent

Verified at `1e7a151faaf64f694856bfee10a4bea12791cecb`. For positive \(B>C\) of like parity and positive coprime \(u,v\), compare the roots for the actual product \(Q=169(B^2-C^2)/4\) with the roots for \(q_0=169B^2/4\). At \(c=13B(u^2-v^2)/(2uv)\), the model roots are \(13uB/(2v)\) and \(13vB/(2u)\). The root map \(F(t,q)=(t+\sqrt{t^2+4q})/2\) is 1-Lipschitz in \(t\), also directly by the reverse triangle inequality applied to \((t,2\sqrt q)\). Rationalizing its difference from the model gives
\[
0<F(t,q_0)-F(t,Q)
=\frac{169C^2}{2(\sqrt{t^2+169B^2}+\sqrt{t^2+4Q})}
<1
\]
under \(13C^2<2B\).

With \(|X-Y-c|\le w\), the integers \(x=2vX-13uB\), \(y=2uY-13vB\) therefore obey \(|x|<2v(w+1)\), \(|y|<2u(w+1)\). Expansion gives \(13B(vx+uy)+xy=-169uvC^2\). The second strict guard makes the absolute value of \(13B(vx+uy)\) smaller than \(13B\). The multiple is zero. Coprimality gives \(x=uz, y=-vz\) and then \(z=\pm13C\). This proves the two rational pairs with no scan. Nonintegral pairs are discarded. If \(u,v\) are \(13\)-units, any first coordinate of the two integral candidates has valuation 1 or 2 at 13, which fails the original \(13^3\) requirement.

At \((u,v,w)=(2,1,3^{46189})\), write \(39B=4n+3\). The positive integer endpoints are \(n-w+1\) and \(n+w\), inclusive. The negative interval is their reflected interval and comes from \((u,v)=(1,2)\), with \(X\) still the oriented limb. Both are strictly interior to \([-r_{\max},r_{\max}]\) and disjoint from the finite #2452 signed spans. There are exactly \(2\cdot3^{46189}\) integer magnitudes, each excluded at both signs. Each sign has one actual integral product pair: \((26S,13A/2)\) and its swap. Their ordered valuations are \((1,2)\) and \((2,1)\). These controls pass the product and signed-interval conditions and fail the original orientation. They make no claim of physical representability.

The independent boundary replay retains exact product pairs at both ends of a small signed interval and checks their removal after moving either end by one. It also compares the two adjacent integer radii at the exact boundary of the second sufficient inequality for the native rational center. The largest passing radius is \(\lfloor\sqrt{\lfloor(13B-338C^2-1)/8\rfloor}\rfloor-1\), above \(3^{46189}\). Its next integer fails that sufficient inequality. This is a check of the lemma's radius condition and does not assert maximality of the exclusion gap. [Pinned rational replay](receipts/2453.txt) · [Independent controls](receipts/independent.txt)

Both results are fixed-stock exclusions. The original seven-row witness count and the full D=13 question keep their existing scope. GitHub was read-only.

Run `python3 -IB verify_bundle.py` to authenticate and repeat the two pinned GMP replays, the masked check, and the boundary controls. Add `--direct` for the independent term-by-term GMP multiplication across all 262,264 factors. Python 3.10+, C++17 and GMP development headers are required.
