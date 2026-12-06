# Replay 107 ordinary-height D=1 targets with four physical Fano rows

**The original-exponent \(D=1\) chart now has 107 distinct ordinary-height targets with four complete physical Fano rows, across five different row profiles.** Every target has both literal integer Gaussian norm certificates, both heads, and all 42 inert checks. The two divisor families were replayed from their factor addresses.

| Retained physical rows | Projected pairs | At least 4 prime-level rows | At least 4 full \(p^2\) rows, retaining the pair | Exact witnesses after height and inert checks |
|---|---:|---:|---:|---:|
| \(53,5301533\) | 5,897 | 54 | 43 | 7 |
| \(29,956353\) | 118,098 | 614 | 477 | 100 |

The 107 witnesses have distinct \(U\bmod 2^{32}\). Their exact profiles are:

| Complete physical rows | Count | Example \(U\bmod 2^{32}\) |
|---|---:|---:|
| \(73,29,53,5301533\) | 6 | 3480414491 |
| \(1181,29,53,5301533\) | 1 | 4239908443 |
| \(73,29,53,956353\) | 81 | 3085364443 |
| \(73,1181,29,956353\) | 9 | 2525922203 |
| \(1181,29,53,956353\) | 10 | 1798114331 |

The enumeration covers **each of the two specified fixed-plus-divisor families, all allocations of the specified 48 minus factors, and candidates retaining that family’s two anchor rows**. Within that scope the maximum is four. The previously accepted \(D=13\) five-row target and fixed \(\Xi\) are separate charts.

### Exact join and physical-lift control

Set \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), \(S=(B+C)/2\), and \(H=25+B^2\). For each of two actual plus divisors \(d\mid S\), let \(t=S/d\) and \(T=d^2+t^2\). The minus allocations have the form
\[
a=K\prod_i f_i^{k_i},\qquad
s=J\prod_i f_i^{e_i-k_i},\qquad
J=A\big/\left(K\prod_i f_i^{e_i}\right),\quad 0\le k_i\le e_i .
\]
The two half menus have \(16{,}777{,}216\) and \(25{,}165{,}824\) assignments.

For an anchor prime \(p\), put \(w=(a/K)^2\). The factor menu is coprime to both anchor primes. The literal prime-level row is therefore equivalent to
\[
K^2w^2-(2\sigma-T)w+(A/K)^2=0\pmod p
\]
for \(\sigma=\pm1\), with \(w\) a nonzero square. The dyadic head requires \(K^2w+64+T\equiv54\bmod128\) and gives a condition on \(w\bmod32\). The \(3\)-head follows from \(a\) being a unit and \(s,d,t\) being multiples of \(3\). The join uses all these base classes. Its real pruning uses outward rational logarithmic intervals for the exact upper-height condition
\[
(2a^2-W)^2\le W^2-4A^2,\qquad
W=2\lfloor\sqrt{2B^2+25}\rfloor-T .
\]

**The additional rows use a joint check on the recovered factor address.** Compute both complementary products \(a^2,s^2\) modulo the product of the seven primes, then lift only the rows that pass at prime level. The same product formula works at each \(p^2\). This handles \(73\mid\prod_i f_i^{e_i}\), where extending the anchor join by inverting the whole factor menu modulo 73 would fail. For example, the witnesses with fingerprints `3480414491` and `2580615195` pass the same four rows with the factor 73 assigned to opposite sides.

The physical lift is decisive. In the \(5301533\) family, address `(6000998, 12846925)` gives \(U\bmod2^{32}=1774105371\). It passes ordinary height, both heads, all 42 inert checks, and the four prime-level rows \(73,29,53,5301533\). But \(U\equiv1678\bmod73^2\), and \(1678^2-3^{15708}\equiv0\bmod73^2\). Its complete profile is \(29,53,5301533\).

For the integer norm identities, write \(x=(s-a)/2,\ y=(t-d)/2\), and \(v=x^2+y^2\). Then \(U=B+2v\), \(n=25+U^2\). The two Gaussian products in the replay have norms \(4v(v+B)=U^2-B^2\) and \(4(v+A)(v+S)=U^2-C^2\). Thus they certify the original labels \(25+3^{184756}\) and \(25+3^{45220}\) on the **same integer target**.


### Replay

Build `g++ -O3 -std=c++17 bucket.cpp -o bucket`; run `python3 -I -B replay.py 48 5301533` and `python3 -I -B replay.py 48 956353`. Both exact receipts are included. No five-row D=1 witness or change to fixed Xi.
