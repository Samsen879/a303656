# The exact shift-10 gate and three-shift synchronization

Fixed inputs are draft
[#3569, d60451eee997c05a936afb636c46af5f9a0eefb5](https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md)
and
[#3572, d8919c48fe7272170d38d7ce349cd41079892cd0](https://github.com/Samsen879/a303656/blob/d8919c48fe7272170d38d7ce349cd41079892cd0/analysis/jr6-shift2-first-band-gate/PROOF.md).
No Hall rows are added.

Use the actual \(M_B\) of #3569 for even \(B\ge10\).
Its exact full matrix order is \(k=2\operatorname{lcm}(1,\ldots,B)\),
so \(j=kt\), \(t\ge0\), means a full native return for
\(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\).
Put \((u_j,v_j)^T=T^j(1,1)^T,\ n_j=70u_j^2+4\).
The selected hard residuals \(n_j-2,n_j-6,n_j-10\) are positive.

A first-band candidate is an odd prime \(p=2q^a+1\), for \(q\)
an odd prime, \(a\ge1\), \(B<h=q^a<2B\), \((15/p)=1\), and
exact scalar order \(h=\operatorname{ord}(\lambda^2\bmod p)\),
where \(\lambda=4+\sqrt{15}\) in a split coordinate. These are
the pinned necessary conditions for \(2B-1<p<4B-1\).

## Exact gate for shift 10

Let \(Y_j=\lambda^{2j+1}\). Since
\((5u_j+\sqrt{15}v_j)^2=10Y_j\),
the exact original residual is
\[
 R_j=n_j-10=8+7(Y_j+Y_j^{-1}).
\]
The reciprocal roots are \(\beta^{\pm1}=(-4\pm\sqrt{-33})/7\).
Let
\[
 c_0=2,\quad c_1=-8,\quad c_{m+2}=-8c_{m+1}-49c_m,\qquad
 K_m=c_m-7^m(\lambda^m+\lambda^{-m}).
\]
Indeed \(c_m=7^m(\beta^m+\beta^{-m})\), and \(K_m<0\) for
\(m\ge1\), since \(\beta\) has complex modulus one.

Since \(q^{a-1}<B<q^a\), \(\gcd(k,h)=q^{a-1}\).
At full returns the accessible \(Y_j\) are exactly the coset
\(\lambda\mu_q\), where \(\mu_q\) is the group of \(q\)-th roots
of unity mod \(p\). This conclusion uses the full return
condition \(j=kt\), not a scalar return at \(M_B\).
In the algebraic closure put \(\eta_\pm=\beta^{\pm1}/\lambda\).
The exact identity is
\[
 K_q=-7^q\lambda^q(\eta_+^q-1)(\eta_-^q-1).
\]
Hence \(p\mid K_q\) is necessary and sufficient for a native
mod-\(p\) hit. If the product vanishes, that root lies in
\(\mathbb F_p\), as every \(q\)-th root of unity does.
There are two accessible roots for \(a=1\), by inversion
stability of \(\lambda\mu_q\). For \(a>1\) both ratios cannot
lie in \(\mu_q\), since their product \(\lambda^{-2}\) has
order \(q^a\). Each accessible root gives one residue of \(t\bmod q\).

Write \(\lambda^h=x_h+y_h\sqrt{15}\), \(w=v_p(y_h)\), \(b=v_p(K_q)\).
If \(b>0\), the full exact finite depth rule on each accessible
phase is

| Case | Attainable depths |
| --- | --- |
| \(a>1,\ b<w\) | only \(b\) |
| \(a>1,\ b\ge w\) | all depths at least \(w\) |
| \(a=1,\ b<2w\) | only \(b/2\), with \(b\) even |
| \(a=1,\ b\ge2w\) | all depths at least \(w\) |

Here are the lifting details. The chosen roots lift in
\(\mathbb Z_p\) by their unit derivatives. The identity
\(\lambda^{2h}-1=2\lambda^h\sqrt{15}\,y_h\) gives exact depth \(w\).
Since \(h\mid jq\), \(Y_j^q\equiv\lambda^q\bmod p^w\).
In \(R_j=7(Y_j-\beta)(Y_j-\beta^{-1})/Y_j\), the opposite root
is a unit distance away. Raising the root and \(Y_j\) to
power \(q\) leaves their difference valuation unchanged
because \(q\) is a unit. Thus the branch depth truncated at
\(w\) is \(\min(w,v_p(\eta_\pm^q-1))\). For \(a=1\),
\(\lambda^q\equiv\epsilon\bmod p^w\) for \(\epsilon=\pm1\);
inversion makes the two truncated depths equal.
The product identity now gives both frozen cases and both
thresholds in the table.

On a hit phase use \(j=j_0+kqz\). The exponent ratio \(kq/h\)
is prime to \(p\), so binomial lifting gives
\(v_p(Y_j-Y_{j'})=w+v_p(z-z')\).
The same identity for \(R_j-R_{j'}\) follows by multiplication
by \(7(1-(Y_jY_{j'})^{-1})\), a unit on that phase.
If depth \(w\) is reached, injectivity between the \(p^r\)
parameter classes proves that \(R_j/p^w\) takes all residues
mod \(p^r\). A chosen depth \(d\ge w\) locks a congruence of
\(t\bmod q p^{d+1-w}\). Frozen depths below \(w\) need only
\(t\bmod q\). Consequently the test decides exact odd depth
even if \(w>1\).

The same proof is uniform for \(s=2,6,10\), replacing \(8\)
by \(18-s\), \(c_1\) and the recurrence trace by \(s-18\),
and using the corresponding two roots. Thus the exact
phase-lock argument is valid for already witnessed shift 2
(as in #3572) and shift 6 as well.

## Characters and the exact simultaneous selection condition

For all three shifts \(q=3\) is excluded. The three \(K_3\)
values (using their respective traces) are
\[
 -2^3 3^6\cdot29,\quad -4\cdot17\cdot23\cdot107,\quad
 -2^6\cdot5\cdot521.
\]
None has a divisor of the required prime form \(2\cdot3^a+1\).
For \(q\ne3\), primality of \(p\) implies \(q^a\equiv2\bmod3\),
so \(a\) is odd, \(p\equiv11\bmod12\) and \((3/p)=1\).

The ratio of either target root to \(\lambda\) must be a square,
since it is in \(\mu_q\). The relevant square forms are
\[
 \lambda=(3+\sqrt{15})^2/6,\quad
 \beta_2=(1-\sqrt{15})^2/(-14),\quad
 \beta_6=(1+\sqrt{-13})^2/14,\quad
 \beta_{10}=(3+\sqrt{-33})^2/42.
\]
Therefore the local necessary character conditions, in addition
to splitting of 15, are

| shift | \(p\bmod7\) | other root field |
| --- | --- | --- |
| 2 | \(1,2,4\) | already split |
| 6 | \(3,5,6\) | \((-13/p)=1\) |
| 10 | \(3,5,6\) | \((-33/p)=1\), equivalently \((p/11)=1\) |

For shift 10 the ratio character is \((42/p)(6/p)=(7/p)\).
For shift 6 it is \((21/p)=(7/p)\); for shift 2 it is
\((-21/p)=(-7/p)\). Quadratic reciprocity at \(p\equiv3\bmod4\)
gives the table. When \(a=1\), these character conditions are
also sufficient for a mod-\(p\) hit, because \(\mu_q\) is then
the entire square subgroup of \(\mathbb F_p^\times\); the scalar
order is automatically \(q\) for a split prime \(p=2q+1\) since
the matrix is not scalar. If in addition \(w=1\), every hit
can lift to exact depth one.

At a given \(B\), let \(S_s\) be the set of **actual first-band
primes with attainable odd depth** for shift \(s\).
Then the three shifts have first-band witnesses at one native
return if and only if each \(S_s\) is nonempty and
\[
 |S_6\cup S_{10}|\ge2.
\]
Indeed \(S_2\) is disjoint from the other sets by the character
table. A prime common to \(S_6,S_{10}\) cannot witness both at
the same index, since it would divide 4. With the stated selection
condition, choose three distinct primes. Their order primes
\(q_i\) are distinct: differing powers of the same odd prime
cannot both lie in \((B,2B)\), while equal powers give equal \(p\).
Also every \(p_i>2B-1\) is larger than every \(q_i\).
Therefore the exact-depth congruences on \(t\) have disjoint prime
support, and the CRT gives an infinite single full-return
progression with the three chosen exact odd depths.

There is no further character obstruction even to an affine
safe-prime pattern. For \(L=60060\), use
\[
 (q_2,q_6,q_{10})(m)=(9539,11369,15569)+Lm(1,1,1),
 \qquad B(m)=8000+Lm,\quad m\ge0.
\]
All three \(q_i(m)\) lie in \((B(m),2B(m))\), and the six
linear forms \(q_i(m),2q_i(m)+1\) satisfy all fixed character
congruences needed for their designated rows whenever prime.
They have no fixed prime divisor of their product:
every prime dividing \(L\) is avoided by all constants, and
each other prime is at least 17 and excludes at most six
parameter residues. This admissibility is only a local check.
Unbounded success of this affine family is conditional on
simultaneous primality and the three attainable-odd-depth
conditions, for example \(w_i=1\). Neither is supplied by
the CRT or admissibility. No first-band existence claim for
every \(B\) follows.

## Independent native controls

At \(B=8000\) use the three already certified rows from
[line 12 of #3552](https://github.com/Samsen879/a303656/blob/65c09bbd15bc01086754a79abbe3c0f91d626a6d/analysis/jr4-forty-return-gates/table.txt#L12).
The replay constructs \(M_{8000}\), independently verifies
all its local full orders, and checks the exact same ordinary
return \(j=k\cdot4262527220391264393418970\).

| \(s\) | \(p\) | \(q\) | \((n_j-s)/p\bmod p\) |
| --- | ---: | ---: | ---: |
| 2 | 19079 | 9539 | 3425 |
| 6 | 22739 | 11369 | 627 |
| 10 | 31139 | 15569 | 14099 |

All three exact depths are one and lock on the parameter
step \(22809589271695729709509861\).
This is one control, not an extrapolation from it.

At \(B=600\), \(p=2099\) is genuinely available to each of
6 and 10 at separate full native returns, at depth one.
It cannot supply both at one return. This verifies that the
two sets need not be disjoint and the distinct-choice condition
is real.

At \(B=122\), \(p=251,\ q=5,\ a=3\) has exact scalar order 125
and passes both shift-10 quadratic tests. Its two unrestricted
roots are \(15,109\bmod125\), with depth-one representatives
in the replay. Neither root is divisible by 25, a divisor of
the native full order. Equivalently \(K_5\equiv171\bmod251\).
Thus using the quadratic gate alone at \(a>1\) would be false.

Run `python3 -I -O -B replay.py | cmp - REPLAY.txt`.
This applies only to the three selected shifts in the first band.
It gives neither witnesses outside the stated existence hypotheses
nor a result for the full original menu.
