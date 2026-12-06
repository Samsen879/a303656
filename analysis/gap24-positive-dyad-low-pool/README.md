# Gap-24 low-pool words with many positive primes in the top dyad

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. GitHub identifies the three inputs below as unmerged drafts based on that commit. The arguments use the fixed files, not a mutable branch.

| Input | Immutable head | Use |
|---|---|---|
| [#3539](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md) | 4013e990f32da8448badf6bc0c9c74fcaa89aec9 | Original word projections and same-projection spectral subtraction |
| [#3546](https://github.com/Samsen879/a303656/blob/9b8df23f62a2b172e35c97fa64afad0a18fb6490/analysis/gap24-polylog-negative-discrete-tail/README.md) | 9b8df23f62a2b172e35c97fa64afad0a18fb6490 | Uniform reduced-class shifted-divisor estimate, original matrix majorant and Brun mean |
| [#3555](https://github.com/Samsen879/a303656/blob/3aed8070832c5965667485c36eb87c009539628b/analysis/gap24-low-support-selected-projection/README.md) | 3aed8070832c5965667485c36eb87c009539628b | Exact boundary of its earlier selected prefix projection |

## Result and quantifiers

Fix \(C>0\) and \(0<\epsilon\le 1/100\). Use \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(B_{\log}=(1+\operatorname{bitlength}(v))^7\). Let
\[
 \mathcal V_v=\{p\equiv1\ (4): v/2<p\le v\},\qquad
 \mathcal R_X=
 \{(a,b):(a,b)=1,\ ab\le D,\ b\le B_{\log},
                  \ \#\{p\mid a:p\in\mathcal V_v\}\ge7\}.
\]
As in #3539, all word supports are squarefree products of split primes at most \(v\). At \(p\mid b\) retain the full negative normalizer remainder. Keep the identity at level 216. For every sufficiently large real \(X\), every real \(Z\in[X/3,X]\), and each phase \(\alpha=73,181\bmod216\) separately,
\[
 \begin{split}
 \mathcal G^{\rm abs}_{\alpha,\mathcal R_X}(X,Z)
    &\ll_{C,\epsilon}H(1+\log X)^{-3/2},\\
 |\mathcal D_{\alpha,\mathcal R_X}(X,Z)|
    &\ll_{C,\epsilon}Ha_v(1+\log X)^{-1/2}.
 \end{split}
 \tag{1}
\]
Here \(\mathcal G^{\rm abs}\) sums the absolute original word weights at each actual matrix against the nonnegative original kernel. \(\mathcal D\) is the grouped real discrete net on \(X^{1/6}<t<X^{3/8}\), with full eigenvalue multiplicities. Its multiplier is still
\[
 \widehat j_{\delta/4}(t)^4\!
 \left[b_{\operatorname{arcosh}(1+(Z+H)/12)}(t)
             -b_{\operatorname{arcosh}(1+Z/12)}(t)\right].
\]
The proof works inside each fixed real window.

## A reusable marked-prime estimate

For any set \(\mathcal V\) of original split primes, a fixed integer \(k\ge1\), and any allowed negative-support set \(\mathcal B\), select original words with \(b\in\mathcal B\) and at least \(k\) primes of \(\mathcal V\) in \(a\). The geometric absolute bound is
\[
 \mathcal G^{\rm abs}\ll_{C,\epsilon}
 H(1+\log X)^{11/2}
 \frac{8^k}{k!}\left(\sum_{p\in\mathcal V}\frac1p\right)^k
 \sum_{\substack{b\in\mathcal B\\b\le D}}\frac{27^{\omega(b)}}{b^2}.
 \tag{2}
\]
The same bound holds for any subset of those words. To bound a union over several sets \(\mathcal V\), add their positive bounds in (2). The original spectral projection of a union still counts each word once.

**Marking inside the original Brun expansion.** Choose an unordered \(k\)-element subset \(S\) of the positive primes in \(\mathcal V\) of a word, and let \(d_S=\prod_{p\in S}p\). Each selected word has at least one such mark, so the overcount is permitted in \(\mathcal G^{\rm abs}\). At fixed \(b,S\) keep \((b,d_S)=1\) and \(bd_S\le D\). In
\[
 B_{ab}=\sum_{r:ab\mid r}\rho_v(r)y(r)G(r/(ab))
\]
expand the exact original coefficient. For the upper bound only, take absolute values and relax the Brun box restrictions at primes outside \(b,S\). Such a prime can be absent, active positive, or in the extra original support. Summing these choices gives the factor \(1+y_p(G_p+|k_p^+|)\). The marked primes instead retain \(y_p|k_p^+|\), and \(y(b)\le1\). Therefore at fixed matrix the positive weight is bounded by
\[
 \prod_p\bigl[1+y_p(G_p+|k_p^+|)\bigr]\,
 \prod_{p\in S}y_p|k_p^+|\prod_{p\mid b}|k_p^-|.
 \tag{3}
\]
Restoring the first positive factors for the marked and negative primes only enlarges the bound. This bookkeeping does not modify a signed \(B_{ab}\).

**Physical weight and literal window.** Write \(n=4m\), so the phase is \(m\equiv\alpha\bmod216\) and its two norms are \(m,m+24\). From the three exact local states in #3539,
\[
 y_p|k_p^+|\le 2/p+\mathbf1_{p\mid m(m+24)},\qquad
 |k_p^-|\le3/p^2+(2/p)\mathbf1_{p\mid m(m+24)}
                         +\mathbf1_{p^2\mid m(m+24)}.
\]
The square term is retained. By the same three-state bound for the first product of (3), the determinant-24 representation count times that product is \(\ll P_v F_3(m)F_3(m+24)\). Here \(P_v=\prod_{p\le v,\ p\equiv1(4)}(1+4/p)\ll(1+\log v)^2\). The multiplicative \(F_3\) takes split prime-power value \(\binom{e+2}{2}\), inert prime-power value \(1\) for even \(e\) and \(0\) for odd \(e\), and value \(1\) on powers of two. This retains the exact inert parity from the two-square representation formula. The original physical kernel lies between zero and one and vanishes outside a real interval in \(m\asymp X\) of length \(O_{C,\epsilon}(H)\). Using that interval is only a geometric upper bound. The two radii in the physical multiplier remain literal.

**Combined CRT modulus.** Expand negative primes as \(b_0 b_1 b_2=b\) for the constant, first-power and square terms, and choose the event primes \(d_{S,1}\mid d_S\) among the marks. The complete forced modulus is
\[
 Q=b_1 b_2^2 d_{S,1}\le b^2d_S\le D^2\le X^{29/64}.
\]
The inequality uses \(bd_S\le D\) before dropping any constraints. Each prime-power event places its entire forced power on exactly one of \(m,m+24\), since \(p\nmid24\). Every assignment is thus a pair of coprime forced divisors \(U\mid m,V\mid m+24\) with \(UV=Q\), coprime to 216. Both \(\alpha,\alpha+24\) are units modulo 216. After factoring \(U,V\), the two progressions have moduli \(216V,216U\) and are reduced. The #3546 bound (2) applies on the same \(O(H)\) real interval and gives
\[
 \ll H(1+\log X)^{7/2}\frac{\tau_3(U)\tau_3(V)}{UV}.
\]
For clarity, its Shiu length exponent \(1/3\) and modulus exponent \(3/4\) still have respective positive margins \(1/32\) and at least \(3/64\) for \(UV\le X^{29/64}\). There is no per-class endpoint error. This is the previously proved shifted-divisor input on the new combined modulus.

For a marked prime, the constant option contributes \(2/p\). The event option contributes \(2\cdot3/p=6/p\), counting both roots and \(\tau_3(p)=3\). For a negative prime the three options contribute \(3/p^2,\ 12/p^2,\ 12/p^2\), the last using \(\tau_3(p^2)=6\). The products give \(8/p\) and \(27/p^2\) respectively. After these estimates one can drop the remaining positive coprimality and product constraints. The unordered marked elementary symmetric sum is bounded by the \(k\)-th power of its linear sum divided by \(k!\). This gives (2).

## From the dyad to the complete real band of this subprojection

By the elementary prime upper bound, \(\sum_{v/2<p\le v}1/p\ll 1/\log v\). The negative-support sum in (2) is bounded by the convergent \(\prod_{p}(1+27/p^2)\). Taking \(k=7\) gives the first bound of (1). The #3546 Brun lower bound \(a_v\gg(1+\log v)^{-1}\) gives the relative saving \((1+\log X)^{-1/2}\). As a second application of the same estimate, for fixed \(\eta>0\), a union over dyadic strips above \(v^\eta\) with at least eight positive primes in one strip has the same saving, since there are \(O(\log v)\) strips and each reciprocal-prime mass is \(O_\eta(1/\log v)\).

Use the #3539 same-projection subtraction for the selected original words. Their coefficient budget is bounded by \(D(1+\log D)^4\), and their constant term is zero because they have nontrivial local support. With the original endpoints, the nonconstant low and middle errors have relative power margin at least \(3/128\), the far error is \(O_{C,\epsilon}(X^{85/128}(1+\log X)^4)\), and the in-band continuous contribution is \(O_C(X^{215/384}(1+\log X)^{61/2})\). Those bounds apply to an arbitrary selected set of original words by their absolute coset and word estimates. Every one is negligible compared with the first bound in (1). After subtraction the lower spectral endpoint is included in the middle and the upper one in the far tail. The resulting open-band coefficient is summed over the complete eigenspace at each \(\lambda=1/4+t^2\). This gives the second bound of (1).

## Nontriviality and separation from prior payments

For fixed \(b=5\) and any 13 distinct primes in the top dyad with product \(a\), \(B_{5a}>0\). In fact at \(x_p=2/p\), \(B_d=y(d)\partial_d W_v(x)\) using the original finite polynomial. For \(v>50\) the dyad is in box 0, whose ordinary factor has degree 12. Differentiating in 13 top-box variables kills every term except its unique overflow, giving
\[
 \partial_a W_v(x)=-\prod_{j\ne0}U_j(x).
\]
The box containing 5 has top endpoint below 25 and its entire factor is the exact product of \(1-x_p\). Thus \(\partial_{5a}W_v(x)=\prod_{j\ne0}U_j(x)/(1-x_5)>0\). All these supports obey \(5a\le D\) for large \(v\). The number of split primes in top dyads is unbounded along arbitrarily large \(v\): bounded dyadic counts would contradict the divergent split reciprocal-prime sum already used in #3546. The coefficient family therefore contains arbitrarily many nonzero original words even at fixed \(b=5\). This nontriviality assertion concerns original coefficients and does not require isolated spectral eigenvalues for each word.

The #3555 prefix admits only primes at most \(p(v)\le 2\operatorname{bitlength}(v)<v/2\) for large \(v\). No word in \(\mathcal R_X\) belongs to that prefix projection. The #3546 high tail has \(b>B_{\log}\), so it is disjoint as well. After these three payments, the unpaid full-band complement consists of \(b\le B_{\log}\), at most six positive primes in the top dyad, and the words outside the #3555 prefix projection. The prior \(b=5\) narrow spectral payment can still be used where it applies. The entire \(b=5\) band, a per-window bound for the unselected low pool, and the Boolean gate remain open. The estimate in (1) concerns a net spectral sum and an absolute geometric majorant.

## Replay

Run python3 -I -B replay.py. The standard-library controls separately test the exact original coefficients, the marked comparison for actual determinant-24 matrices in both phases, and literal endpoint/CRT quotient identities. They do not evaluate Maass parameters or certify a numerical asymptotic onset.
