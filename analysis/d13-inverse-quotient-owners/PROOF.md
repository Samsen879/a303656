# D13 inverse quotient owners and the square readback

This uses the complete \(U\) of tag 1694572635, frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d\), and the
[original Gaussian sources at #3570](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
The replay authenticates the exact input blobs and preserves both original
physical endpoints.

Put \(j=3^{22609},\ g=3j,\ B=3^{92378},\ A=(B-g)/2,\ S=(B+g)/2\),
\(A_0=A/g,\ F=f_{34},\ G=f_{36}\), and \(N=S/(gFG)\).
Thus \(A_0+1=FGN\) and \(\gcd(A_0,N)=1\).

## The inverse quotient with literal owners

Let \(r=q/(2F)\) be the positive integer from the directed dual-norm
quotient, so \(r\mid A_0N\). Define
\[
 \alpha=\gcd(A_0,r),\quad z=\gcd(N,r),\quad
 \beta=A_0/\alpha,\quad K=N/z .
\]
Here \(K\) denotes the factor attached to \(G\) in either slot.
The extraction is exact because \(A_0,N\) are coprime. The original
factorization is as follows.

| Slot | Literal \((a,b,d,t)\) | Original \((e,k)\) | Original quotient owner |
|---|---|---|---|
| \(F,\tau=0\) | \((j\alpha,3\beta,gFz,GK)\) | \((z,K)\) | \(r=e(a/j)\) |
| \(G,\tau=22610\) | \((3\beta,j\alpha,GK,gFz)\) | \((K,z)\) | \(r=k(b/j)\) |

Both retain \(ab=A,\ dt=S,\ ek=N\). For the \(F\) slot retain
\(K\equiv1\bmod96\). With the usual \(L=b-13a\), \(M=b+13a\),
\(T=t-13d\), \(V=t+13d\), require \(T>0\), the lower circle
\(L^2+T^2=26(U-B)\), both exact square differences, and the original
Gaussian inverse in \(\mathbf Z[i]\). The physical cuts are
\(L_0\le L\le L_1<0,\ t_0\le t\le t_1\).
The fixed complete \(U\) retains the ordinary height, both heads and
the 49 valuation and 42 inert checks.

The two exact physical \(K\) boxes are
\[
 I_F=[\lceil t_0/G\rceil,\lfloor t_1/G\rfloor],\qquad
 I_G=[\lceil S/(Gt_1)\rceil,\lfloor S/(Gt_0)\rfloor].
\]
The original source has \(t_0^2>S\). The boxes are disjoint: the
two possible plus axes for the same \(K\) have \(t\) values whose
product is \(S\). Thus at most one label can use the same \(K\).

## Exact square readback modulo \(j^2\)

The original \(R\) congruences are \(R\equiv U\bmod j^2\) on \(F\)
and \(R\equiv-U\bmod j^2\) on \(G\). Keep their actual owner side:
\[
 9\beta^2+G^2K^2\equiv
 C_\sigma\bmod j^2,\qquad C_F=26U,\quad C_G=26U/169 .
\]
Here division by 169 on \(G\) means modular inversion. To derive
the identity, use the exact energy
\(26U=169(a^2+d^2)+(b^2+t^2)\) with the original axis table.
The scaled term has a factor \(j^2\) in either label.

Both physical \(K\) upper endpoints are less than \(j\).
In fact their bit lengths are 7501 and 7496 respectively, while
\(j^2\) has 71669 bits. Consequently the exact value of \(K^2\)
must be the least nonnegative residue
\[
 K^2=\bigl((C_\sigma-9\beta^2)G^{-2}\bmod j^2\bigr).
\]
Given the actual minus owner \(\alpha\), this is a single integer
square test and an exact divisibility check in \(N\). It avoids a
search over possible complementary plus divisors. The proof uses
both real \(t\) endpoints, the fixed slot, and the exact \(j^2\)
modulus. Passing it still leaves the original signed squares,
Gaussian inverse, and both cuts to check.

There is also at most one **original point** per \(K\) over both
slots combined. The real \(t\) box chooses at most one slot.
Then \(d,t\) and \(T\) are fixed. The negative sign of \(L\)
uniquely fixes \(L=-\sqrt{26(U-B)-T^2}\), the positive sign of
\(M\) fixes \(M=\sqrt{L^2+52A}\), and exact divisions give
\(a=(M-L)/26,\ b=(M+L)/2\).

## A whole complementary owner subclass excluded

Reducing the owner congruence modulo 27 gives necessary addresses
\[
 K_F\in\{11,16\}\pmod{27},\qquad K_G\in\{5,22\}\pmod{27}.
\]
The \(F\) head \(K\equiv1\bmod96\) keeps only 16 there.

For a divisor \(d\mid8721\), use the genuine plus block
\(\Phi_{16d}(3)\). Remove the full \(d=969\) block \(F\), retain only
5302369 from the \(d=8721\) block, and pull \(17^2\cdot193\)
out of the \(d=1,17\) blocks. Call the resulting \(d\ge2\) stocks
\(E_d\), with the \(d=969\) term omitted. Their exact product with
\(17^2\cdot193\) is \(N\), and they have disjoint rational support.
Every prime of \(E_d\) has order \(16d\) for 3. To see the possible
exceptions, if \(p\mid16d\) then reducing a cyclotomic polynomial
modulo \(p\) removes the \(p\)-power of its index and sets the
order to the remaining index. This follows from
\(\Phi_{p^a n}(X)\equiv\Phi_n(X)^{\varphi(p^a)}\pmod p\)
for \(p\nmid n\). Thus 3 never divides the stock, 19 would require
an order divisible by 16 dividing 18, and 17 can occur in the
\(d=1,17\) blocks only. The replay checks the exact divisions and
separation of all blocks.

Allow **arbitrary internal divisors** of every \(E_d\) with
\(9\mid d\), arbitrary powers of 17 up to 2, and either choice of
193. For the six remaining shallow owners
\[
 d=3,\ 17,\ 19,\ 51,\ 57,\ 323
\]
allow their entire \(E_d\) or no factor. The high-owner primes are
\(1\bmod9\) by the exact order. The actual whole shallow residues
are 1 except \(E_{17}\equiv8\bmod9\).
The resulting \(K\bmod9\) set is \(\{1,4,5,8\}\).
It misses both \(F\) targets \(\{2,7\}\). For \(G\), if 193
is absent, the set is \(\{1,8\}\), missing both targets \(\{4,5\}\).
Therefore every original \(F\) dividend must assign a proper
nontrivial part of at least one of these six shallow stocks to
\(K\). The same conclusion holds for \(G\) when \(193\nmid K\).
This applies to the entire assigned subclass including unknown
internal factors of the deep stocks.

A separate native adverse pairs the authentic #3548 plus stock
with \(\alpha=(b_{\rm anchor}/g)\,2977/5453\), using actual
divisions of the source minus factors. It satisfies the two
original directed cuts, \(ab=A,\ dt=S,\ ek=N\), the oriented
Gaussian inverse, both square differences and \(K\equiv1\bmod96\).
It has \(r=\alpha e\), \(K\equiv151\bmod243\), and
\(\beta^2\equiv4\bmod27\), while the required residue is 13.
The fixed energy difference has exact 3 valuation 4.
Thus the same raw owner class fails modulo 243 although its
\(K\bmod27\) address is correct. Its different receiver has
64 head 11. The reflected \(G\) stock for this very same \(r\)
falls below the actual \(G\) \(t\) endpoint.

## Counting without enumerating the unknown factors

For each \(E_d\), put \(b_d=\lfloor\log_2(16d+1)\rfloor\) and
\(m_d=\lfloor(\operatorname{bitlength}(E_d)-1)/b_d\rfloor\).
Since every prime is at least \(16d+1\), there are at most \(m_d\)
prime occurrences counted with multiplicity. Label the occurrences
of each prime and represent its exponent choice by the first
chosen occurrences, an injection into subsets. Give every
occurrence in \(E_d\) weight \(b_d\). Give the powers of 17
weights \(0,4,8\), and give 193 weights \(0,7\).
Since the original \(K<2^{7501}\), every eligible choice has
total weight at most 7500. The number of choices is bounded by
\[
 \left\lfloor
 x^{-7500}(1+x^4+x^8)(1+x^7)\prod_d(1+x^{b_d})^{m_d}
 \right\rfloor,\qquad x=9/10 .
\]
For each subset of weight at most 7500 the weighting gives at
least 1 after multiplication by \(x^{-7500}\). The replay
uses exact integer numerator and denominator. The resulting
integer bound is less than \(2^{2045}\) across both original
slots combined. This replaces counting Gaussian allocations
by a bounded true plus-owner projection. The remainder is
still much too large for a direct ordinary search.

## Offline replay

Use the five byte-pinned inputs listed in `sources.json`.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt | cmp - receipt.json

Only the Python standard library is used. The replay counts
hypothetical weighted subsets algebraically and does not enumerate
factor allocations or original candidates.
