# Shift 6 and exact synchronization in the native first band

Use the actual \(M_B\) of
[#3569, pinned draft head d60451eee997c05a936afb636c46af5f9a0eefb5](https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md).
For even \(B\ge10\), the full order of the original
\(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\) is
\(k=2\operatorname{lcm}(1,\ldots,B)\).
Write \(j=kt\), \(t\ge0\), for its full native returns.
Use \(n_j=70u_j^2+4\), \((u_j,v_j)^T=T^j(1,1)^T\).
All residuals for shifts 2 and 6 are strictly positive.

A first-band candidate means an odd prime \(p=2q^a+1\), with \(q\) an
odd prime, \(B<h=q^a<2B\), \((15/p)=1\), and exact scalar order
\(\operatorname{ord}((4+\sqrt{15})^2\bmod p)=h\).
These are the necessary candidates for \(2B-1<p<4B-1\) in the pinned
tower. They each have \(v_q(k)=a-1\), so the parameter \(t\) only
chooses among \(q\) scalar states. Also \(p\nmid k\).

## 1. Shift-6 locus and exact odd depths

Put \(\lambda=4+\sqrt{15}\) and \(Y_j=\lambda^{2j+1}\).
The original identity
\((5u_j+\sqrt{15}v_j)^2=10Y_j\), together with its conjugate, gives
\[
 R_j=n_j-6=12+7(Y_j+Y_j^{-1}).
\]
Thus the two roots are \(\beta,\beta^{-1}=(-6\pm\sqrt{-13})/7\).
In either chosen split coordinate for \(\lambda\), work if needed
over the algebraic closure mod \(p\); the accessible states are exactly
\(\lambda\mu_q\), where \(\mu_q\subset\mathbb F_p^\times\).

Define
\[
 c_0=2,\quad c_1=-12,\quad c_{m+2}=-12c_{m+1}-49c_m,\qquad
 K_m=c_m-7^m(\lambda^m+\lambda^{-m}).
\]
Here \(c_m=7^m(\beta^m+\beta^{-m})\) and \(|c_m|\le2\cdot7^m\)
over the complex numbers, so \(K_m<0\) for \(m\ge1\).
For \(\eta_\pm=\beta^{\pm1}/\lambda\),
\[
 K_q=-7^q\lambda^q(\eta_+^q-1)(\eta_-^q-1).
\]
A return hits shift 6 mod \(p\) exactly when \(p\mid K_q\): every
\(q\)-th root of unity is already in \(\mathbb F_p\), so the implication
also recovers \(\beta\in\mathbb F_p\). For \(a=1\), the coset
\(\lambda\mu_q\) is inversion-stable, hence both roots hit if either
does. For \(a>1\), both hits would give \(\lambda^{-2}\in\mu_q\),
contradicting order \(q^a\). Each accessible root is one class \(t\bmod q\).

Write \(\lambda^h=x_h+y_h\sqrt{15}\), \(w=v_p(y_h)\), and \(b=v_p(K_q)\).
When \(b>0\), the exact attainable finite depths on each accessible
phase are as follows.

| Case | Depths on each accessible phase |
| --- | --- |
| \(a>1,\ b<w\) | the single depth \(b\) |
| \(a>1,\ b\ge w\) | every depth at least \(w\) |
| \(a=1,\ b<2w\) | the single depth \(b/2\), with \(b\) necessarily even |
| \(a=1,\ b\ge2w\) | every depth at least \(w\) |

To see this, lift both square roots in the chosen hit coordinate
by their unit derivatives. The identity
\(\lambda^{2h}-1=2\lambda^h\sqrt{15}\,y_h\) gives exact depth \(w\).
At every return \(h\mid jq\), so \(Y_j^q\equiv\lambda^q\bmod p^w\).
In \(R_j=7(Y_j-\beta)(Y_j-\beta^{-1})/Y_j\), the opposite
factor on the branch is a unit. Taking \(q\)-th powers of two
units agreeing mod \(p\) preserves their difference valuation.
Thus the residual depth truncated at \(w\) is
\(\min(w,v_p(\eta_\pm^q-1))\).
When \(a=1\), \(\lambda^q\equiv\pm1\bmod p^w\), so the two
truncated depths equal one another. They either both reach \(w\),
or both equal \(b/2<w\) by the product identity.

On a hit phase write \(j=j_0+Lz\), \(L=kq\).
Since \(p\nmid L/h\), the binomial expansion supplies
\(v_p(\lambda^{2L(z-z')}-1)=w+v_p(z-z')\).
On the same root,
\[
 R_j-R_{j'}=7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1}).
\]
The final factor is a unit, since the trace roots are distinct and
neither is \(\pm1\). Therefore the same valuation difference holds
for \(R_j-R_{j'}\). If the branch reaches \(w\), \(R_j/p^w\) over
\(z\bmod p^r\) runs through every residue mod \(p^r\), by injectivity
and finiteness. This proves the table, with no assumption \(w=1\).
A chosen depth \(d\ge w\) fixes a congruence of \(t\) mod
\(q p^{d+1-w}\). A frozen nonnegative depth \(d<w\) needs only the
root congruence mod \(q\). These keep the full return \(j=kt\).

## 2. Local quadratic gates and a genuine failure

For \(q\ne3\), primality of \(p\) gives \(q^a\equiv2\bmod3\),
so \(p\equiv11\bmod12\) and \((3/p)=1\).
The ratio \(\beta/\lambda\) has character
\((14/p)(6/p)=(21/p)=(7/p)\) because
\(\beta=(1+\sqrt{-13})^2/14\) and
\(\lambda=(3+\sqrt{15})^2/6\).
Consequently shift 6 needs \((-13/p)=1\) and
\(p\bmod7\in\{3,5,6\}\) (since \(p\equiv3\bmod4\)).
For \(a=1\), those conditions are sufficient for membership, because
\(\mu_q\) is the entire square subgroup. The scalar order is then
automatically \(q\), since \(q\) is prime and \(T\bmod p\) is not scalar.
For comparison, the shift-2 ratio has character
\((-21/p)=(-7/p)\), using
\(\beta_2=(-8+\sqrt{15})/7=(1-\sqrt{15})^2/(-14)\).
Its congruences for \(q\ne3\) are the complementary set
\(p\bmod7\in\{1,2,4\}\), sufficient when \(a=1\).
The shift-6 \(q=3\) candidates are all excluded:
\(K_3=-4\cdot17\cdot23\cdot107\), with no prime divisor of
the form \(2\cdot3^a+1\) for \(a\ge1\).

The quadratic conditions alone fail for \(a>1\). Take
\[
 B=12000000,\quad q=29,\quad a=5,\quad
 h=20511149,\quad p=41022299.
\]
This is in the first band, split for 15 and for \(-13\), and has
\((21/p)=1\) and exact scalar order \(h\).
The two unrestricted roots are \(j=8355459,12155689\bmod h\).
At those literal indices the depths are both 1. Neither root is
divisible by \(q^4=707281\), which divides the full native order \(k\).
Independently \(K_{29}\equiv2712734\pmod p\), excluding any
native scalar hit. The countercontrol concerns a real tower member
past the fixed Hall clocks, not a lack of ordinary roots.

## 3. No additional synchronization obstruction in a common band

Take any two witnesses, one for each of shifts 2 and 6, each with
attainable exact odd depth, at the **same** \(B\) and in its first band.
They must use distinct \(p_i\), since a shared odd prime divides
the difference 4. If they had the same \(q\), two different powers
of that prime would have to lie in \((B,2B)\), impossible for
\(q\ge3\). Equal powers would give equal \(p_i\).
Thus the two \(q_i\) differ. Also \(q_i\le h_i<2B\) and
\(p_i>2B-1\), so none of the \(p_i\) equals either \(q_i\).
The exact phase/depth locks on \(t\) therefore have relatively
prime moduli \(q_i p_i^{r_i}\), including \(r_i=0\) when frozen.
CRT gives the original residuals with both exact odd valuations
on an infinite **single** progression of complete native returns.

One can also multiply the odd-depth proportions on the return
parameter \(t\), for any two fixed witnessed first-band primes.
A mod-\(q\) root contributes a fraction \(1/q\) of the indices.
In a frozen branch its entire fraction is included or excluded
according to parity. In a lifting branch the fraction within the
root is \(p/(p+1)\) if \(w\) is odd and \(1/(p+1)\) if \(w\)
is even, by counting exact extra \(p\)-adic digits. Finite
truncations are independent by CRT. The deeper tails have
upper density at most \(1/(q p^r)\) per root at extra depth \(r\),
so the ordinary parameter densities multiply in the limit.
This is a fixed-\(B\) statement about return indices.

**Missing existence.** At the given \(B\), one still requires an
eligible first-band prime for each shift with an accessible root
and attainable odd depth. For example it suffices to find two
safe-prime pairs \(p_i=2q_i+1\) with \(B<q_i<2B\), both split for 15,
with the respective quadratic conditions above and \(w_i=1\).
No availability in every band, or even an unbounded sequence of
bands with both, follows from these arguments. No claim is made
about other shifts or the full original menu.

## Replay

Run `python3 -I -O -B replay.py | cmp - REPLAY.txt`.
The script reconstructs the literal \(M_{122}\) and checks \(359,479\)
for shifts 2 and 6 on one actual return, first with depths \((1,1)\)
and then \((1,3)\), without releasing the shift-2 lock.
It also checks every arithmetic premise and the two off-return
depth-one roots of the \(p=41022299\) countercontrol. The replay is
standard library only and adds no Hall rows.
