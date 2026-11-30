# Wave 109 · H91 close-pair counts and rational-function norms

Both pinned proofs passed the independent audit. #1489 bounds the close-pair subclass in a dyadic prime and order band. #1498 rules out a uniform rational-function \(+25\) norm on every arithmetic refinement of the protected orbit, including refinements that pass the 5483 parity gate. The full critical-band tail and a tenth positive integer witness remain open. [Pinned #1489](https://github.com/Samsen879/a303656/commit/8079ea7c083f7506d8f6650507113b793284e3fe) · [Pinned #1498](https://github.com/Samsen879/a303656/commit/4bf88a7bfc6182702ff144bf77435ebf76f921c7)

## #1489 · Gap polynomials and dyadic count

Use the fixed \(x_k=\beta^{2R}E^k=u_k+z_k\sqrt{250}\), \(E=\beta^{2M}\), and \(W=100z^4+36z^2+5\). Put \(y_k=x_k^2\). The trace \(w=y+y^{-1}=2+1000z^2\) gives \(Q(w)=w^2+356w+49284=10000W(z)\). For \(H\ge4\), the prime band is \(H^2\le p<2H^2\) and the actual order band is \(H<T_p\le2H\), with \(T_p=\operatorname{ord}_p(E)\). The squared orbit has period \(t_p=T_p/\gcd(T_p,2)>H/2\). In the split case use either field component, since the norm-one group injects into that component. In the nonsplit case work in the quadratic field over \(\mathbb F_p\). This makes the inverse-pair argument valid in both cases. [Order precursor #1481](sources/pr-1481/README.md) · [Oriented squared trace #1485](sources/pr-1485/README.md)

- **Different traces.** For \(y=y_k,\ y'=y_{k+d}\), let \(q\) be the trace of \(y'/y\) and \(r\) the trace of \(yy'\). Multiplication gives \(q+r=ww'\) and \(qr=w^2+w'^2-4\). The two distinct \(Q\)-roots have sum \(-356\) and product \(49284\), so \(q^2-49284q+28164=0\bmod p\).
- **Same trace.** For \(0<d<t_p\), the \(y\) values differ and must be inverse. Then \(q=w^2-2\) and \(356w=-(q+49286)\bmod p\). Substituting in \(w^2=q+2\) gives \(q^2-28164q+2428856324=0\bmod p\).
- **Counting.** Put \(D=\lfloor\sqrt H\rfloor\le H/2\), and take the integer \(q_d=E^{2d}+E^{-2d}\). For \(d\ge1\), \(q_d>10^6\) from the size of \(\beta\). Each polynomial \(q^2-aq+b\) has \(0<b<aq_d\) and \(a<q_d\). Its evaluation lies between zero and \(q_d^2\le4E^{4d}\). The product of both evaluations over \(1\le d\le D\) has log at most \(4D(D+1)\log E+2D\log4\). Each distinct qualifying prime costs at least \(2\log H\) of that log. There are at most four addresses per squared period, since each of two traces has at most two preimages. Each address occurs at most twice in any length-\(H\) window. Thus the exact stated bound is \(8[4D(D+1)\log E+2D\log4]/(2\log H)\), bounded above by \((24\log E+4\log4)H/\log H\). The witnessing pair need only be divisible by \(p\). The count covers all odd-valuation hits in the window from those primes, including any left after earlier exclusions. [Pinned counting proof and controls](sources/pr-1489/README.md)

For \(g=\beta^4\) and \(n_p=\operatorname{ord}_p g\), the inverse of \(g^R\langle g^M\rangle\) coincides with that coset exactly when \(\gcd(n_p,M)\mid2R\). When inversion fails, each trace has at most one address. If both traces occur, the product of their \(w-2\) values is \(Q(2)=50000\). Each value is \(1000z^2\), giving a square product and forcing \((5/p)=1\). Thus \(13\mid n_p\) and \((5/p)=-1\), together with the fixed \(13\mid M,\ 2R\equiv4\bmod13\), give at most one address.

The independent matrix-power replay got \(n_{6163}=1027=13\cdot79\), \(T_p=t_p=79\), and address \(\{8\}\). At \(H=64\) this prime lies in the stated bands. In the address \(k=8+79a\), \(W/p\equiv5130+1531a\bmod p\). This affine law follows by expanding \(E^{79a}\) modulo \(p^2\) from \(E^{79}=1\bmod p\). At \(k=8\) the valuation is one. The unique lift digit \(a\equiv5741\bmod6163\) with \(p^2\mid W\) gives valuation exactly two at \(k=453547\), with divided unit 1782. The native pair controls at \(p=839\) and \(25799\) each have valuation one at both endpoints. The singleton shows that the close-pair condition leaves genuine critical-band hits outside its scope. [Pinned exact controls](sources/pr-1489/close_pair.py)

## #1498 · All arithmetic refinements

Work over \(K=\mathbb Q(\sqrt{10})\). The same trace identity gives
\[
5W=\frac{5P(x)}{10000x^4},\qquad
P(x)=x^8+356x^6+49286x^4+356x^2+1.
\]
For a root \(\alpha\) of \(P\), set \(w=\alpha^2+\alpha^{-2}=-178\pm40\sqrt{-11}\), and let \(F=K(\sqrt{-11})\), \(s=\alpha+\alpha^{-1}\), \(d=\alpha-\alpha^{-1}\). Then \(s^2=w+2,\ d^2=w-2\).

1. **Independent squareclasses.** In \(B=\mathbb Q(\sqrt{-11})\), the norms of \(w+2,w-2,(w+2)(w-2)\) are \(48576,50000,2428800000\), all nonsquare, with the same norms for their negatives. The only \(B\)-classes that square in \(F=B(\sqrt{10})\) are \(1,10\), both of square rational norm. The remaining class \(-1\) is nonsquare in \(F\) because the three quadratic subfields have radicands \(10,-11,-110\). This checks all seven nontrivial products of \(w+2,w-2,-1\). Hence \([F(i,s,d):F]=8\), and \([F(i,s,d):K(i)]=8\). The latter field equals \(K(i,\alpha)\) by \(s,d,w\) and \(\alpha=(s+d)/2\). Therefore \(P\) is irreducible over \(K(i)\).
2. **The root remains nonsquare.** Since \((\alpha+1)^2=\alpha(s+2)\), it suffices to test \(s+2\). In \(F(s)\), the kernel after adjoining \(d,i\) is generated by \(w-2,-1\). Each possible class representative is in \(F\), so its norm from \(F(s)\) is square. The actual subnorm of \(s+2\) equals \(2-w\), a nonsquare in \(F\) by the signed-class test. This proves that \(\alpha\) and \(\alpha/c\) are nonsquare in \(K(i,\alpha)\) for \(c\in K^{\times2}\).
3. **All even powers.** Starting with the nonsquare \(\alpha/c\), successively adjoin square roots. At level \(e\ge1\) the root of the irreducible \(X^{2^e}-\alpha/c\) has norm \(-\alpha/c\) to \(K(i,\alpha)\), nonsquare since \(-1=i^2\) there. The root is therefore nonsquare at that level, giving the next degree doubling. The resulting root of \(P(cU^{2^e})\) generates a degree-\(8\cdot 2^e\) extension of \(K(i)\), because its \(2^e\)-th power recovers \(\alpha/c\). This proves irreducibility there. In particular the polynomial is irreducible over \(K\) and defines a prime left inert by adjoining \(i\). Its exponent in \(5W(cU^{2^e})\) is one and it is coprime to the monomial denominator. Conjugation preserves its prime valuation, so a Gaussian norm must have even exponent there.
4. **All odd refinements.** For \(m=2^e h\) with \(h\) odd, \(U=V^h\) gives a degree-\(h\) extension. More generally a finite odd-degree extension \(L/K(U)\) is linearly disjoint from the quadratic extension by \(i\). If the base element \(a=5W(cU^{2^e})\) were a Gaussian norm upstairs, the commuting norms would make \(a^{[L:K(U)]}\) a Gaussian norm downstairs. Divide by the norm of \(a^{([L:K(U)]-1)/2}\) to get \(a\) itself, contradicting step 3. 

On \(k=k_0+dj\) with \(d\ge1\), \(x=\beta^{2(R+Mk_0)}U^{2Md}\), \(U=\beta^j\). The leading constant is square in \(K\). An identity at infinitely many of these distinct arguments, using a fixed pair of rational functions over \(K\), forces an identity in \(K(U)\) after clearing denominators. The proof leaves isolated specializations open. It also distinguishes the parity test on actual integers from the function-field obstruction. At the sparse-class parameters \(u=274,4895700\), the original 22 bans and \(2t+73\equiv4259\cdot4017\bmod4259^2\) both hold. The 5483 valuations are respectively one and two, with divided units 2678 and 4491. Passing this prime's parity test gives no \(+25\) integer witness. [Pinned #1498 proof](sources/pr-1498/README.md) · [Pinned #1494 gate](sources/pr-1494/README.md)

## Replay and index scope

The independent verifier uses \(2\times2\) modular matrix powers for the native controls and exact integer radicand arithmetic. The separate frozen runs cover #1489, #1498, the 9+47 verifier, the first-48 verifier, and the 5483 gate. Source pins and receipt hashes are machine-readable. Run the standard-library checker from this directory.

~~~bash
python3 -I -B check.py
python3 -I -B check.py --full
~~~

The #1491 global actual-integer limsup remains **224.241204457099 ppm** overall and **226.929032918468 ppm** for every fixed mod-216 slice, with worst classes 23 and 131. The #367, #356, #693 and #765–774 priority scopes are inherited from the index. [Wave 108 verified scope](../wave-108/scope.json)
