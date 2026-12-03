# H91 exact-step cap and order-25799 depth certificate

Replay with `sha256sum -c SHA256SUMS` and `python3 -I -B verifier.py` using Python 3.8 or later. All four certificate files are local inputs. The verifier uses the standard library.

## Literal clock and notation

Use the constants in `SOURCE.json`. Set \(A=E+St_0\), \(B=ST_0\), and \(n=A+Bu\) for \(u\ge0\). In the basis \(1,\sqrt{250}\), write \(\gamma^j=X_j+Z_j\sqrt{250}\) and \(\beta=\gamma^2\). At a good prime write \(x=\beta\bmod p\). The cofactor is \(W(Z_n)/Q\), where \(W(z)=100z^4+36z^2+5\) and \(Q=1621(10079\cdot1439\cdot90227)^2\). The verifier checks the exact four denominator depths on the full locked clock and the inherited orientation normalization modulo 88. The original orientation is \(a\equiv3(-1)^b\pmod {11}\) for the coordinates of the relative-norm certificate.

## Theorem 1. Exact step order in the cyclic model

Let \(A,B,D,m,c\) be positive integers. Consider a generator \(x\) of a cyclic group of order \(L\). Assume an order of \(x^B\) dividing \(D\) and require that some integral \(s\) satisfy \((x^{cA+Bs})^m=1\). For the single root take \(c=1\). For the product of two reached roots take \(c=2\) and \(s=u_1+u_2\).

For positive \(a,b\), put \(\operatorname{sat}_a(b)=\prod_{p\mid b}p^{v_p(a)}\). This can be evaluated without factorization by starting at \(g=\gcd(a,b)\) and iterating \(g\gets\gcd(a,g^2)\) to stability. Define

\[
H=B/\gcd(B,cA),\qquad T=\operatorname{sat}_{DB}(H),\qquad K=(DB/T)\gcd(T,mcA).
\]

The admissible ambient orders are exactly \(L\mid K\). If the step order is **exactly** \(D\), the admissible orders are exactly
\[
 \operatorname{sat}_{DB}(D)\mid L\mid K.
\]
In particular, exact-\(D\) feasibility holds in this cyclic model if and only if \(\operatorname{sat}_{DB}(D)\mid K\).

**Proof.** The step-divisibility hypothesis is \(L\mid DB\). The remaining equation is \(mBs\equiv-mcA\pmod L\). It has a solution precisely if \(\gcd(L,mB)\mid mcA\). At \(\ell\mid H\) we have \(v_\ell(B)>v_\ell(cA)\), so this reduces to \(v_\ell(L)\le v_\ell(mcA)\). At every other prime the divisibility is automatic. This proves the first formula. For \(L\mid DB\), \(\operatorname{ord}(x^B)=L/\gcd(L,B)\). At each prime dividing \(D\) its exponent equals \(v_\ell(D)\) precisely if \(v_\ell(L)=v_\ell(DB)\). The other primes contribute zero to the step order. One may add a multiple of the congruence period to make \(s\) nonnegative. These statements describe an order-multiple condition, including any exact step order. Actual spectral roots and their assignment impose further conditions.

### Corrected 66587 control

Use the split projection \(\sqrt{250}\mapsto22073\bmod66587\). The verifier checks \(\operatorname{ord}(x)=13^2\cdot197\), \(\operatorname{ord}(x^B)=13\), \(v_{13}(B)=1\), and \(13\nmid A\). For \((D,m,c)=(13,1,2)\), \(K=600836544\) while \(\operatorname{sat}_{DB}(D)=169\). This excludes a reached reciprocal pair even though the two tested reciprocal spectral roots \(34528,1753\) belong to the full ambient cyclic group. Their thirteenth powers are \(21364,7446\), while \((x^A)^{13}=59868\).

The product coset test uses **\((x^{2A})^{13}=x^{26A}=\gamma^{52A}\bmod66587=65562\)**. The distinct exponent \(x^{52A}=\gamma^{104A}\) yields \(51820\). In Pell coordinates the two powers are \((31904,33381)\) and \((32667,56479)\), respectively. The earlier displayed equality between these exponents was erroneous. The earlier original, unlocked value \(t=1725\) is a separate depth-one control with leading digit \(7562\).

## Theorem 2. Exclusion on the complete reached order-25799 family

Put \(q=25799\). Let \(p\nmid 2\cdot3\cdot5\cdot11\cdot23\cdot BQ\) be a prime at which the native step order divides \(q\). Suppose an actual clock residue \(y=x^{A+Bu}\) has exact order \(q\) and \(W(Z_{A+Bu})\equiv0\pmod p\). Then its tame clock class contains indices of both parities of \(v_p(W(Z_n)/Q)\). In particular, this family has no intrinsically odd row. Its inverse is also reached. The family includes \(p=51599\) at the two labels \(2806,17090\), with residues \(48429,5518\) and respective first valuation digits \(22690,4220\).

**Cap and primitive norm.** Exact \(q\) order at one root and \(q\nmid B\) force step order \(q\). Raising the physical root and step to \(q\) gives \(x^{qA}=x^{qB}=1\), so \(x^A\) lies in the step subgroup and the inverse is reached. Both the single-root cap \((q,q,1)\) and reciprocal-product cap \((q,1,2)\) give \(K=15500981998656\).

Put \(F(U)=U^2+356U+49284\). The identity \(F(2X_{2n})=10000W(Z_n)\) follows from \(X_{2n}=1+500Z_n^2\). The polynomial \(Y^2F(Y+Y^{-1})\) has simple roots at the good primes in the statement. Indeed \(\operatorname{disc}(F)=-70400\) and \(F(2)=50000, F(-2)=48576\). Let \(\alpha\) be the unique lift of the assigned \(y\). In the split case use the chosen component. In the nonsplit case use the unramified quadratic ring and conjugation sends \(\alpha\) to \(\alpha^{-1}\) by uniqueness. Put \(N=p-(250/p)\); both residues lie in the associated norm-one torus of order \(N\).

For prime \(q\), with \(D_j(z+z^{-1})=z^j+z^{-j}\), use
\[
\Psi_q(U)=\frac{D_{(q+1)/2}(U)-D_{(q-1)/2}(U)}{U-2}.
\]
On substituting \(U=\alpha+\alpha^{-1}\) this is \(\alpha^{-(q-1)/2}(\alpha^q-1)/(\alpha-1)\). Its valuation is \(s_p=v_p(\alpha^N-1)\), because \(q\mid N\), \(p\nmid N\), and the denominator is a unit. The verifier computes \(\Psi_q\bmod F=a+bU\) with \(\gcd(a,b)=1\). At a matched prime the two roots of \(F\) are distinct in \(\mathbb F_p\), so the other branch is a unit. Thus \(v_p(M)=s_p\) for \(M=|a^2-356ab+49284b^2|\).

**Normalized depth certificate.** Let \(h=v_p(\gamma^N-1)\). The equality \((\gamma^{2K})^N=(\gamma^N)^{2K}\) and odd-prime lifting give \(v_p(Z_{2K})=h+v_p(K)\). Here the valuation of the unit difference agrees with that of the second Pell coordinate since \(\gamma^{2K}\equiv1\pmod p\). In particular every matched prime divides \(\gcd(M,Z_{2K})\). The verifier computes this gcd modulo \(M\) and sets \(R=\operatorname{sat}_M(\gcd(M,Z_{2K}))\), retaining full matched valuations. With \(T'=\operatorname{sat}_K(R)\), compute
\[
r=(BZ_{2K})\bmod R^2T',\qquad J=\gcd\bigl(R,r/\gcd(RT',r)\bigr).
\]
Since \(p\nmid B\), at every matched prime this gives \(v_p(J)=\min(s_p,\max(h-s_p,0))\). This follows by subtracting the valuation of the divisor from the numerator, and the residue modulus preserves the full clipped range even when \(r=0\). The exact values are \(M\) of 201081 bits, \(R=23961595219=51599\cdot464381\), \(T'=1\), \(R^2=574158045439203657961\) of 69 bits, and \(J=1\). Therefore \(s_p\ge h\) for every matched prime.

**Physical consequence.** Since \(p\nmid N\), the \(N\)-th power preserves valuation on principal units. We have \((\gamma^{2n})^N\equiv1\bmod p^h\) and \(\alpha^N\equiv1\bmod p^h\), hence the reached residue already satisfies \(\gamma^{2n}\equiv\alpha\bmod p^h\). Changing \(u\) by multiples of \(q\) multiplies this unit by powers of \(\gamma^{2Bq}\), of exact initial depth \(h\). For every \(j\ge h\) these powers traverse the corresponding principal norm-one subgroup modulo \(p^{j+1}\). One way to see this is to use \(z\) as coordinate for a norm-one unit near 1, with first coordinate uniquely fixed by \(X^2=1+250z^2\) and \(X\equiv1\pmod p\). That subgroup has order \(p^{j+1-h}\), which is the order of the step by lifting. Thus every exact depth \(j\ge h\) can be attained in the same tame class with a nonnegative index. The valuation agrees with that of \(W/Q\), by the simple root and the unit denominator. This proves the assertion about both parities and makes no all-prime or complete norm claim.
