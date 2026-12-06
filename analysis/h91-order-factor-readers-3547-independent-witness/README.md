# Frozen order-factor readers and the independent 3547 witness

**The frozen prime \(3547\) gives a new valuation-one witness that survives arbitrary-depth complete Pell reads at every smaller inert prime.** Its frozen period is \(197\), well below the half-order \((3547-1)/2\). The proof uses an order-factor test that also identifies when smaller reads can constrain a witness.

### Order-factor criterion

For an inert prime \(r\equiv3\bmod4\), put \(\chi_r=(250/r)\), \(o_r=\operatorname{ord}_r(\gamma)\), and \(d_r=\operatorname{ord}_r(\gamma^S)\). Then
\[
o_r\mid r-\chi_r,\qquad d_r=\frac{o_r}{\gcd(o_r,S)}.
\]
If \(h_r\) is the exact depth of \(\gamma^{Sd_r}-1\), the period of complete reads modulo \(r^k\) is \(d_r r^{\max(0,k-h_r)}\). Thus a factor \(\ell^a\) of a target period can enter a smaller retained read either through the reader \(r=\ell\) itself, or through \(\ell^a\mid d_r\).

For the order case, put \(L=\ell^{a+v_\ell(S)}\). A candidate reader must satisfy \(L\mid r-\chi_r\), and its actual order must be divisible by \(L\). For odd \(\ell\), the smaller inert candidates have only two shapes:
\[
r=(4k+2)L+1\quad(\chi_r=+1),\qquad
r=4kL-1\quad(\chi_r=-1).
\]
A split \(\ell\equiv1\bmod4\) has no inert reader at \(\ell\) itself. The target prime \(q\) also cannot enter a smaller read period, since \(r+1<q\) for smaller odd primes.

An overlap of periods is a constraint on the phase. If \(V_q\) is the set of valuation-one residues modulo \(q d_q\), a realized retained class \(t\equiv t_0\bmod B\) reaches the witness exactly when \(t_0\bmod\gcd(B,q d_q)\) is in the projection of \(V_q\). For example, every actual frozen witness with even \(d_q\) has a smaller parity reader at \(127\): \(v_2(S)=6\), so such a \(q\) must have \(q+1\equiv0\bmod128\), and the row at \(127\) has exact period two and keeps \(W\) a unit.

### Exact witness at \(3547\)

Here \(d_q=197\), \(S\equiv87\bmod197\), and \(197\equiv1\bmod4\). The candidate test for smaller inert readers leaves:

- Through \(r-1\): \(395,1183,1971,2759\), all composite.
- Through \(r+1\): \(787,1575,2363,3151\). Only \(787\) is prime, and \((250/787)=+1\), so its order divides \(786\).

Thus \(197\) has no smaller inert reader. The full witness period \(197\cdot3547\) is also coprime to every ladder period \(811\cdot1621^j\).

The frozen hit phases are \(88,166\bmod197\), and \(\gamma^{197S}\equiv(1,790\cdot3547)\bmod3547^2\) in the coefficient-pair basis. The exact lift data are:

| Phase \(a\) in \(t=a+197u\) | \(W/3547\bmod3547\) | Sole zero lift \(u\) |
|---:|---:|---:|
| 88 | \(2405+1333u\) | 243 |
| 166 | \(285+2214u\) | 716 |

Hence any jointly realized collection of smaller complete reads, through any exact \(1621\) ladder class, admits a refinement with \(v_{3547}(W)=1\). The relative fraction with that valuation is exactly \(7092/698759\). These are cofactor vetoes on subprogressions.

The replay checks a matched pair at \(t=491207798966110784574768\) and \(t=774346316799941708068046\). They preserve the same depth-one ladder read and the same full \(1439^2\) and \(1523^2\) reads, with both older primes units. At the first index \(3547\) is a unit, and at the second it has valuation one.


Run `python3 -I check.py` for the full frozen step periods, exhaustive smaller-reader candidates and lift arithmetic, and the matched older full reads. The exact 127 parity obstruction is specific to witnesses with even native step periods. Actual global tenth H91 remains open.
