# Sixty aggregate residue moments of the ordinary A303656 witnesses

Let \(r(k)\) count integer \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). For each original label \(\lambda=(c,d)\), \(c,d\ge0\), let \(s_\lambda=3^c+5^d\) and \(a(n)=\sum_\lambda r(n-s_\lambda)\). On either \([1,X]\cap\mathbb Z\) or \((X,2X]\cap\mathbb Z\), write the interval as \(I=(L,U]\cap\mathbb Z\) with integer cuts, and let \(W=U-L\), \(N=\#\{\lambda:s_\lambda\le U\}\). For every \(j\bmod60\) there is a limit
\[
 \frac{1}{WN^2}\sum_{\substack{n\in I\\n\equiv j\ (60)}}a(n)^2
 \ \longrightarrow\ C_j^{(60)}.
\]
The convergent positive series below gives all sixty limits. The exact replay lists an outward-rounded interval for each and certifies a support liminf of at least **89.58281042%** on each window using the new caps and the earlier mod-\(6\) and mod-\(3\) caps. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

## A positive dyadic expansion

Use the uniform fixed-pair mod-\(60\) theorem in `PAIR_INPUT.md`. For a nonzero gap \(h=|s-t|\), let \(v=v_2(h)\ge1\). Let the nonnegative dyadic kernel \(B_j(s,t)\) have the following values. For \(v=1\) it is \(1/2\) when \(j\) is even, and zero otherwise. When \(v\ge2\) the shifts agree mod \(4\), so use the common offset \(r=(j-s)\bmod4\).

| Gap stratum | \(r=0\) | \(r=1\) | \(r=2\) | \(r=3\) |
|---|---:|---:|---:|---:|
| \(v=2\) | \(1/2\) | \(2\) | \(0\) | \(0\) |
| \(v\ge3\) | \(1/4\) | \(2\) | \(1\) | \(0\) |

The kernel uses \(s,t\bmod8\) alone. Its contribution with the prefactor \(1/16\) is the full dyadic coefficient in the first two strata and the \(v=3\) base in the last. For \(v\ge3,\ r=0\), the exact additional coefficient is
\[
 \sum_{\ell=4}^{v}\frac{3}{8\cdot2^\ell}.
\]
Indeed \(1/64\) plus this finite sum is \(1/16-3/(8\cdot2^v)\). The extra terms retain all high dyadic valuations. Each is an ordinary divisor test \(2^\ell\mid h\). Let \(G_{2,0,j}=B_j\), and for \(\ell\ge4\) put \(G_{2,\ell,j}=\mathbf1_{s\equiv t\equiv j\ (4)}\).

For \(p=3,5\) the fixed pair shares satisfy
\[
 \left(\sum_{e'=0}^{v_p(h)}p^{-e'}\right)\lambda_{p,j}
 = B_{p,j}(s,t)+\mathbf1_{s\equiv t\equiv j\ (p)}\sum_{\ell=2}^{v_p(h)}p^{-\ell},
 \qquad
 B_{p,j}=\frac{N_p(j-s)N_p(j-t)-\mathbf1_{s\equiv t\equiv j\ (p)}}{p(p^2-1)} .
\]
Here \(N_p\) counts norm vectors modulo \(p\). Its values at zero and nonzero are \(1,4\) for \(3\), and \(9,4\) for \(5\). Thus \(G_{p,0,j}=B_{p,j}\), and \(G_{p,\ell,j}=\mathbf1_{s\equiv t\equiv j\ (p)}\) for \(\ell\ge2\). At the split prime this includes the nonzero rank-one contribution even when \(v_5(h)=1\).

For \(m=2^b3^i5^k q\), \((q,30)=1\), use indices \(b\in\{0,4,5,\ldots\}\), \(i,k\in\{0,2,3,\ldots\}\), and weight
\[
 a_m=\begin{cases}
  1/(16m)& b=0,\\
  3/(8m)& b\ge4 .
 \end{cases}
\]
Set \(K_{m,j}(s,t)=G_{2,b,j}(s,t)G_{3,i,j}(s,t)G_{5,k,j}(s,t)\), a nonnegative kernel bounded by two. Multiplying the dyadic identity, the two odd expansions, and the reciprocal divisor sum of the part of \(h\) prime to \(30\), gives the exact fixed-pair coefficient
\[
 F_j(s,t)=\sum_{\substack{m\mid h\\ b,i,k\ \mathrm{allowed}}}a_m K_{m,j}(s,t).
\]
In particular all dyadic factors that depend on the value of the offset and on the actual gap are applied to the same pair.

## The joint counting series

Let \(P_m(r,x)\) be the one-label law of \(s_\lambda\bmod m=r\) and \(s_\lambda\bmod120=x\), from the joint exponent cycles. The modulus \(120\) records the \(8,3,5\) coordinates. The eventual phases at \(120\) are given by the eight uniform states \((c\bmod4,d\bmod2)\). Indeed \(3^c\bmod5\) determines \(c\bmod4\), \(5^d\bmod3\) determines \(d\bmod2\), and \(3^c+5^d\bmod8\) depends on the parity of these same exponents. These are two projections of each original label and its original exponent clocks. The series is
\[
 C_j^{(60)}=\sum_{\substack{m\\ b,i,k\ \mathrm{allowed}}}a_m
   \sum_{r\bmod m}\sum_{x,y\bmod120}P_m(r,x)P_m(r,y)K_{m,j}(x,y).
\]
Two separate labels are sampled under their product law, but no product of the marginal dyadic and odd kernels is taken after the label sum. For instance, the eight native states with \(1\le c\le4,\ 1\le d\le2\) give shifts \(8,28,14,34,32,52,86,106\). In the \(m=1,\ j=1\) term, the joint kernel expectation on their 56 ordered unequal shifts is \(4/315\), while the product of its dyadic and odd expectations is \(19/840\). On all 64 phase pairs in the limiting law the corresponding values are \(1/60\) and \(11/384\). In particular the shift residue mod \(5\) already determines \(c\)'s parity, hence the shift residue mod \(4\).

The verifier projects each eventual cycle modulo \(\operatorname{lcm}(m,15)\) onto \(m\), keeping the mod-\(5\) class of \(3^c\) and the mod-\(3\) class of \(5^d\). These recover the full mod-\(120\) phase just described. Within each projected group a residue mod \(m\) has multiplicity at most one, since this projection and the prime tag determine the lifted residue, with the other prime coordinate eventually zero. Cyclic folding of base-\(2^{16}\) indicator products gives the probabilities exactly at the cutoff \(m\le4096\). Small cases are compared to direct enumeration in \(\operatorname{lcm}(m,120)\).

## Physical window and convergence proof

For \(s\ne t,\ \max(s,t)=z\le U\), the exact availability length is
\[
 D_I(z)=(U-z+1)_+-(L-z+1)_+.
\]
Using the fixed-pair theorem on the two exact cuts gives main term \(D_I(z)F_j(s,t)\), with a uniform error \(O_\epsilon(U^{15/16+\epsilon})\) per pair. Integer and continuous main lengths differ by at most one; the exact correlation includes the \(n=z\) atom. The normalized aggregate error tends to zero when \(\epsilon<1/16\). Since \(W-D_I(z)\le s+t\), and \(\sum_{\lambda:s_\lambda\le U}s_\lambda=O(U\log U)\), replacement by \(W\) costs a normalized \(O((1+\log\log U)/\log U)\). Here \(F_j\ll1+\log\log U\) follows from the usual reciprocal-divisor bound, and \(N\asymp(\log U)^2\).

For numerical shift \(z\) let \(M_z\) be its label multiplicity. The exact equal-shift part in class \(j\) is
\[
 \sum_z M_z^2 \sum_{\substack{n\in I\\n\equiv j\ (60)}}r(n-z)^2 .
\]
Both labels \((1,2),(3,0)\) at \(28\) are retained, giving four ordered pairs at \(n=28\). If different labels coincide, sorting by \(c<c'\) gives \(d>d'\) and \(c=v_3(5^{d-d'}-1)=O(1+\log\log U)\). The valuation is zero for odd \(d-d'\); for even difference it is \(1+v_3((d-d')/2)\). There is at most one \(c'\) for given \(c,d,d'\), so \(\sum_z M_z^2=O((\log U)^2(1+\log\log U))\). A single shift's squared sum is \(O(U\log U)\), even with all signed vectors. For a nonzero difference, express it as a multiple of a primitive direction \(v_0\); the vector sum is on its perpendicular integer line. The two multiples have \(O(\sqrt U/\|v_0\|)\) choices each, and summing over dyadic shells gives \(O(U\log U)\). Equal vectors cost \(O(U)\). Thus the equal-shift part is \(o(WN^2)\).

For fixed \(m\), the eligible region differs by \(O(\log U)\) labels from the full exponent rectangle, and the preperiods have vanishing relative size. This yields the joint cycle law and a vanishing normalized count of equal shifts. Write \(u=m/3^{v_3(m)}\), \(\ell(u)=\operatorname{ord}_u(3)\), and \(\ell(1)=1\). Fixing the second label and the first label's exponent of \(5\) restricts the first exponent of \(3\) to at most one class mod \(\ell(u)\) in its available initial interval. The normalized finite collision count is at most \(1/\ell(u)+O(1/\log U)\), uniformly in \(m\). The order envelope \(\sum_m a_m/\ell(u)\) converges as below. Between \(T\) and \(U^\eta\), the normalized finite tail is bounded by its envelope tail times two, plus \(O(\eta)+o(1)\). Larger \(m\) are divisors of nonzero gaps and contribute at most \(O(\tau(h)U^{-\eta})=O_\eta(U^{-\eta/2})\) per pair. Taking \(U\to\infty\), then \(\eta\downarrow0\), then \(T\to\infty\) proves the limits on both windows.

## Directed tails and the support consequence

Write \(p_r(x)=P_m(r,x)\) on the eight phase states. The collision argument gives \(\sum_x p_r(x)\le1/\ell(u)\). For fixed \(x\), the label has \(c\bmod4\) and \(d\bmod2\) pinned, with total probability \(1/8\). For each fixed \(d\), the conditional \(c\) period mod \(u\) is \(\ell(u)/\gcd(4,\ell(u))\). Thus \(p_r(x)\le1/(2\ell(u))\). For each column \(y\) of the nonnegative kernel, multiplying its two largest entries' sum by \(1/(2\ell(u))\) bounds \(\sum_x p_r(x)K_{m,j}(x,y)\). Entries incompatible with a collision are set to zero, using equal mod-\(8\) residues when \(b\ge4\), equal mod-\(3\) when \(i\ge2\), and equal mod-\(5\) when \(k\ge2\). Summing over \(r,y\), each \(y\) has mass \(1/8\). This is a directed classwise bound, independent of any assumption of clock independence. Take the maximum of these factors over \(k=0,k\ge2\) for each of the four envelope types \((b=0\text{ or }\ge4,\ i=0\text{ or }\ge2)\).

For the \(3\)-free envelopes use orders through \(16384\) and smooth-prime cutoff \(P=177147\) as in the earlier certificate. On the smooth part of \(3^n-1\), with \(2\)-power \(2^e\), the weighted reciprocal divisor factors at \(2\) are \(1/16\) and \((3/8)\max(0,1/8-2^{-e})\), respectively. The odd factor is the ordinary reciprocal divisor sum. Subtract exact proper-divisor orders to count each smooth divisor at its precise order. The integer remaining above \(P\) has at most \(k\) distinct prime factors if it is less than \((P+1)^{k+1}\). Those primes are odd and their added reciprocal-divisor mass is bounded by \(k/(P-k)\) times the smooth mass. Both low-order sums are rounded upward by rational arithmetic.

For higher orders, the public dyadic bound on the unweighted sum is \(3773/122880\). In each dyadic block its divisor-product proof uses \(B_V=\prod_{n\le V}(3^n-1)\), whose \(v_2(B_V)\ge16\). The two weighted factors above are at most \(4096/131071\) and \(3/128\) of its unweighted factor \(2-2^{-e}\), respectively. These ratios give the directed high-order additions and convergence for both weights. The deep-\(3\) versions multiply the full envelopes by \(\sum_{i\ge2}3^{-i}=1/6\). Subtract their exact prefixes through \(m=4096\), using all powers of \(5\) in the envelopes. The four remaining envelopes are less than \(0.001678724883,\ 0.000411582467,\ 0.001127462501,\ 0.000433181481\), in the order \((0,0),(0,\ge2),(\ge4,0),(\ge4,\ge2)\). Apply the kernel factors to these directed tails. The replay prints all sixty outward-rounded intervals. [Public dyadic order-envelope proof](https://github.com/Samsen879/a303656/pull/2743/files)

For the support certificate, write the known mod-\(60\) first profiles as \(\mu f_r\), with \(\mu=\pi/8\). The bundled input computes \(f_r\) from the same \(4\times2\) exponent states and the norm-residue counts. Let \(a_r=\mu_{\rm lo}^2 f_r^2>0\) for the rational lower enclosure of \(\mu^2\), let \(z_r=C_r^{(60)}\), and let \(U_r\) be its directed cap. Cauchy–Schwarz gives a support liminf at least \(\sum_r a_r/z_r\). The caps alone give the lower certificate \(0.8837297891\), below the earlier combined bound \(0.8848644002\).

A short rational improvement uses the tangent at every cap,
\[
 \sum_r\frac{a_r}{z_r}\ge
 \sum_r\frac{a_r}{U_r}+\sum_r\frac{a_r}{U_r^2}(U_r-z_r).
\]
In a class \(k\bmod6\), put \(S_k=\sum_{r\equiv k(6)}U_r\), let \(d_k=(S_k-U_k^{(6)})_+\), and let \(\gamma_k=\min_{r\equiv k(6)}a_r/U_r^2\). Its deficit is at least \(d_k\). For the pair \(k=j,j+3\), the two deficits also sum to at least \(S_j+S_{j+3}-U_j^{(3)}\). Hence the tangent improvement is at least the sum for \(j=0,1,2\) of
\[
 \gamma_jd_j+\gamma_{j+3}d_{j+3}
 +\min(\gamma_j,\gamma_{j+3})
       (S_j+S_{j+3}-U_j^{(3)}-d_j-d_{j+3})_+ .
\]
All bounds constrain the same second-moment vector. Exact arithmetic encloses this particular lower certificate in \([0.8958281042,0.8958281043]\). This is about \(1.09637\) percentage points above the previous bound. The interval describes the certificate, and the support conclusion has no numerical onset.

## Deterministic replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The standard-library replay checks the positive finite expansion against the fixed-pair coefficient through dyadic valuation eight, exact availability on both integer cuts from \(X=107/4\), the native decoupling counterexample, and the separate equal-shift term including all four ordered pairs at \(28\). It uses the existing modulus cutoff and the two exact weighted order recurrences. The support calculation uses rational arithmetic only.
