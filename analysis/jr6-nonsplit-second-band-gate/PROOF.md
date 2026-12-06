# Nonsplit witnesses in the second band of the native LCM tower

Use the actual moduli \(M_B\) from
[#3569, pinned draft head d60451eee997c05a936afb636c46af5f9a0eefb5](https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md).
For even \(B\ge10\) their full matrix order is
\(k=2\operatorname{lcm}(1,\ldots,B)\). The original indices here
always have \(j=kt\), \(t\in\mathbb Z_{\ge0}\).
Thus \(T^j=I\bmod M_B\) for the original
\(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
and \(n_j=70u_j^2+4\).
The hard residuals for \(s=2,6,10\) are strictly positive.
The second band in this proof is \(4B-1<p<8B-1\).

## 1. Composite scalar orders survive, but no composite missing factor does

For an odd inert prime \(p\equiv3\bmod4\) in this band set
\(\lambda=4+\sqrt{15}\), \(\chi=(15/p)\),
\(h=\operatorname{ord}(\lambda^2\bmod p)\) in one split coordinate
or the nonsplit quadratic field. The eigenvalue units are reciprocal,
so \(h\mid N=(p-\chi)/2<4B\). If \(h\mid k\), the state modulo \(p\)
is scalar \(\pm I\) at every return, so the original residuals
are \(72,68,64\bmod p\), all nonzero here.

Call \(h/\gcd(h,k)\) the missing part of the scalar order.
There cannot be two independent missing prime-power factors:
each exceeds \(B\), so their product exceeds \(4B\).
A missing power of 2 would require
\(D=2^{\lfloor\log_2 B\rfloor+2}>2B\) to divide \(h\).
Then \(h=N=D\) and \(p=2D-1\), with \(\chi=-1\).
If this Mersenne number is prime, its exponent is an odd prime,
hence \(p\equiv7\bmod24\) and \((-6/p)=1\).
In the norm-one group of \(\mathbb F_{p^2}\), the element
\((3+\sqrt{15})/(3-\sqrt{15})=-\lambda\) is a square:
for \(\alpha\in\mathbb F_{p^2}^\times\), the square character of
\(\alpha/\bar\alpha\) in the norm-one group equals the quadratic
character of \(N(\alpha)\) in \(\mathbb F_p^\times\).
This follows by writing \(\alpha\) as a power of a generator.
Since \(-1\) is also a square in this group, \(\lambda\) is a
square, implying \(h\le(p+1)/4\), a contradiction.

The only possible composite missing part left is \(9\).
Indeed if at least two powers of an odd \(q\) are missing,
\(h\ge q^a>qB\), which forces \(q=3\); three missing powers
would require \(h>9B\).
In that case \(h=N=3^a>3B\) and \(p=2\cdot3^a+1\), \(\chi=1\).
Put \(Y_j=\lambda^{2j+1}\).
On this return class \(Y_j\) belongs to \(\lambda\mu_9\), where
\(\mu_9\) is the group of ninth roots of unity.
For a shift \(s\), define
\[
 c_0=2,\quad c_1=s-18,\quad c_{r+2}=(s-18)c_{r+1}-49c_r,\qquad
 K_{s,m}=c_m-7^m(\lambda^m+\lambda^{-m}).
\]
If \(R_j=n_j-s=18-s+7(Y_j+Y_j^{-1})\) hits a root mod \(p\)
in \(\lambda\mu_9\), then \(p\mid K_{s,9}\).
This follows directly from the product identity in the next section.
The exact factorizations of \(-K_{s,9}\) are
\[
\begin{array}{c|l}
2&2^3\,3^8\,29\,11321\,272141\\
6&2^2\,17\,23\,107\,28023077629\\
10&2^6\,5\,521\,51769\,543349 .
\end{array}
\]
None includes an inert prime of the required form \(2\cdot3^a+1\).
The replay verifies products and all constituent primalities.
This is a fixed trace-support exclusion, not a scan of the bands.
Hence every actual hard witness in the second band has a missing
part equal to a single **odd prime**.

## 2. Complete gate for the nonsplit relaxation

Suppose \(\chi=-1\). The preceding argument forces an odd
prime power \(Q=q^a\mid h\) with \(Q>B\). As \(N=(p+1)/2\)
is even and \(N<4B\), this gives \(N=2Q\), so
\(p=4Q-1,\ B<Q<2B\).

If \(q\ne3\), primality forces \(Q\equiv2\bmod3\).
Thus \(p\equiv7\bmod12\), \(p\equiv3\bmod8\),
and \((-6/p)=-1\). The character identity of section 1 shows
\(\lambda\) is nonsquare in the norm-one group of order \(4Q\).
Therefore \(h=2q^u\) for some \(u\le a\).
If \(u<a\), then \(q^u<B\) and \(h\mid k\), so no witness is
possible. For \(a=1\), the full \(q\)-part is automatic:
an order of \(\lambda\) equal to 4 would force its trace 8
to vanish mod \(p\). Thus the relevant composite scalar order
is exactly \(2Q\), for every odd \(q\ne3\).

If \(q=3\), then \(p\equiv11\bmod12\) and \((-6/p)=1\);
\(\lambda\) is square in the norm-one group and \(h\mid Q\).
A witness again requires the full \(q\)-part, so \(h=Q\).
In both cases \(v_q(k)=a-1\) (because \(Q<2B\)) and the
accessible states on full returns are exactly \(\lambda\mu_q\).

For the chosen original \(s\), put
\(\beta_\pm=((s-18)\pm\sqrt{(s-18)^2-196})/14\),
the reciprocal roots of \(R_j\) in the \(Y_j\) coordinate.
For \(\eta_\pm=\beta_\pm/\lambda\), direct multiplication gives
\[
 K_{s,q}=-7^q\lambda^q(\eta_+^q-1)(\eta_-^q-1).
\]
(Use \(Y_j+Y_j^{-1}=10u_j^2-2\), from the original matrix.)
Thus \(p\mid K_{s,q}\) is exactly the scalar hit test.
At most one root hits: both would imply
\(\lambda^{-2}\in\mu_q\), impossible for \(h=2Q\), or
for \(q=3,\ h=Q>B\). There is no two-root doubling here.

For \(q=3\), the complete supports of the three \(K_{s,3}\)
are recorded below. Only \(p=107\) for shift 6 has the form
\(4\cdot3^a-1\). It has true scalar order 27, and
\(j\equiv18\bmod27,\ j\equiv0\bmod107\) yields digit 16 mod
107 after dividing \(n_j-6\) by 107. This address is compatible
with the literal \(j=0\bmod k\) for each even \(14\le B\le26\).
No other \(q=3\) nonsplit candidate hits.

### Exact odd depth on the unique phase

Write \(w=v_p(y_h)\), where \(\lambda^h=x_h+y_h\sqrt{15}\).
In the unramified \(p\)-adic quadratic ring this is the exact
depth of \(\lambda^{2h}-1=2\lambda^h\sqrt{15}\,y_h\).
When \(p\mid K_{s,q}\), the simple hit root lifts in that ring
and the other root has unit distance. Let \(b=v_p(K_{s,q})\).
On the native hit phase, \(h\mid jq\), so
\(Y_j^q\equiv\lambda^q\bmod p^w\).
Taking \(q\)-th powers of two units in the same residue
preserves their difference valuation. The residual depth
truncated at \(w\) therefore equals \(\min(b,w)\).

If \(b<w\), the only attainable depth is \(b\).
Otherwise every exact depth \(d\ge w\) is attainable:
the branch step is \(L=kq\), \(p\nmid L/h\), and for
\(j=j_0+Lz,\ j'=j_0+Lz'\) we have
\[
 R_j-R_{j'}=7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1}).
\]
The last factor is a unit on the branch, because the hit
root is not \(\pm1\bmod p\). Binomial lifting gives the exact
depth \(w+v_p(z-z')\). Hence \(R_j/p^w\) is bijective mod
\(p^r\) on \(z\bmod p^r\). In particular the test for an
odd witness is “\(b\ge w\), or \(b<w\) and \(b\) is odd.”
A chosen lift \(d\ge w\) fixes \(t\bmod q p^{d+1-w}\);
a frozen depth needs only \(t\bmod q\). Each is still a
full original matrix return.

### Conditional first-power case

For \(q\ne3,\ a=1\), a scalar hit is equivalent to a root
being nonsquare in the norm-one group of size \(4q\):
its two inverse classes in the quotient by \(\mu_q\) are
the two odd classes, and exactly one equals the class of
\(\lambda\). The norm-square test gives the following exact
conditions for membership (in addition to \(\chi=-1\)).

| Shift | Target field condition | \(p\bmod7\) |
| --- | --- | --- |
| 2 | automatic | \(1,2,4\) |
| 6 | \((-13/p)=-1\) | \(3,5,6\) |
| 10 | \((-33/p)=-1\) | \(1,2,4\) |

Indeed, when the required roots are in the norm-one group,
they are ratios \(\alpha/\bar\alpha\) of elements with norms
\(-14,14,42\) respectively. These follow from
\(\beta_2=(1-\sqrt{15})^2/(-14)\),
\(\beta_6=(1+\sqrt{-13})^2/14\), and
\(\beta_{10}=(3+\sqrt{-33})^2/42\).
Here \((2/p)=(3/p)=(-1/p)=-1\);
requiring the norm's quadratic character to be \(-1\) gives
the table by reciprocity. If the target field splits for
shift 6 or 10, the two roots are in \(\mathbb F_p^\times\)
but neither equals \(\pm1\), so neither is norm one.
If in addition \(w=1\), there is an exact depth-one witness.
This is conditional on prime existence and the stated
criteria, not an existence assertion for the band.

## 3. Synchronization with a first-band witness

For a first-band witness \(p_F=2Q_F+1\) and one of the
nonsplit witnesses \(p_N=4Q_N-1\) above, a shared order prime
would force \(Q_F=Q_N=Q\): two different powers of the same
odd prime cannot lie in \((B,2B)\).
For \(q\ne3,5\), primality gives \(Q\equiv2\bmod3\).
Splitting at 15 then forces \((5/p_F)=1\);
nonsplitting at 15 forces \((5/p_N)=1\) as well.
The latter requires \(Q\equiv3\bmod5\) for \(5\nmid Q\),
but then \(p_F\equiv2\bmod5\), a contradiction.
For \(q=3\) there is no first-band hard witness by \(K_{s,3}\);
for \(q=5\) there is none by \(K_{s,5}\). The exact
supports are
\[
\begin{array}{c|l|l}
s&-K_{s,3}&-K_{s,5}\\
2&2^3\,3^6\,29&2^3\,3^2\,11^2\,79\,739\\
6&4\,17\,23\,107&4\,17\,7475701\\
10&2^6\,5\,521&2^6\,379\,20959 .
\end{array}
\]
The only inert prime in the latter support of form
\(2\cdot5^a+1\) is 11, which has \(Q=5\le B\).
The first-band scalar test here is the same product identity
on its \(q\)-element accessible coset, as in
[#3572](https://github.com/Samsen879/a303656/blob/d8919c48fe7272170d38d7ce349cd41079892cd0/analysis/jr6-shift2-first-band-gate/PROOF.md).

Thus there is no shared \(q\) between actual first-band
and nonsplit second-band hard witnesses at the same \(B\).
Their witness primes are distinct by band, and exceed every
\(q\) used. Their exact-depth congruences on \(t\) are
therefore coprime, so any such witnessed shifts synchronize
on a single infinite progression of full native returns.
Both witnesses must actually exist at that \(B\).

## Controls and scope

Run `python3 -I -O -B replay.py | cmp - REPLAY.txt`.
At \(B=60\) the actual \(M_B\) is reconstructed. With
\(j/k=225797939\) the first-band \(p=179\) witnesses shift 2
and the nonsplit \(p=331=4\cdot83-1\), with scalar order
166, witnesses shift 10. Their exact depth-one digits
are 37 and 52, respectively. The common return-parameter
step is 437672363. At \(B=80\) both raw power-of-five shapes
\(251,499\) occur, but their required native residue gates
fail as verified in the replay. At \(B=1500\) the nonsplit
Mersenne shape 8191 has scalar order 2048 inside \(k\),
so it does not supply the missing dyadic factor.

The nonsplit criterion and the missing-part obstruction
leave the split second-band families and prime existence
open. They do not extend the Hall table or settle
simultaneous failure for the original full menu.
