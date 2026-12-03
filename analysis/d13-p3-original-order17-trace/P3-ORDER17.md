# Order-constrained trace at the original fixed-U j=9 mod-17 cube gate

This result covers the current high-s $p_3$-only unmarked
triple inventory under the inherited original allocation
and witness-to-quotient assumptions. Both certified
owner-29 and owner-35 floors remain in force. The input
inventory contains 366 live rows. The mixed $qp_3$ chart
is separate.

## Structural theorem

Let $R,D$ be positive integers and work modulo $M=RD^2$.
Suppose $u,v$ are units, $u\equiv v\bmod D$, and
$$
T(z)=\alpha z^{-1}-\beta z.
$$
The exact cross identity is
$$
uv(T(u)-T(v))=-(u-v)(\alpha+\beta uv).
$$
If $R\mid\beta$ and $RD\mid\alpha+\beta v^2$, then the
second factor on the right is divisible by $RD$, since
$\beta v(u-v)$ is divisible by $RD$. Therefore
$T(u)\equiv T(v)\bmod RD^2$. This gives a fixed residue
for both square tests on the forced product class.
The Lean theorem uses congruences for both input traces
and an explicit inverse witness for $uv$.

## Transfer from the original quotient

For a row with $E=p_3s$, let $u_i\mid R_i$ be its
allocated product in owner $i$, counting multiplicity.
Write $u=\prod_i u_i$. The original equations use
$$
e=Eu,\qquad
k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad N=ek,
$$
and the radicands $\sigma-T^2$ and $\sigma+52A-T^2$
with $T=gk-13He$. If $E=cE_0$, $N=cN_0$, and $c\ne0$,
cancelling $c$ in the literal quotient gives $N_0=E_0uk$.
At a modulus where $E_0$ and $u$ are units,
$$
T\equiv\alpha u^{-1}-\beta u,\qquad
\alpha=gN_0E_0^{-1},\quad\beta=13HE.
$$
This cancellation precedes modular inversion. In
particular the unnormalized denominator $e$ can be a
nonunit.

The row check preserves both integer cuts on $e$ and $k$
by taking their intersection for $u$ and checking the
reciprocal bounds by cross multiplication. It retains
the exact signed residue $e\bmod(32\cdot3^{19})$ and the
product residue 1 modulo the gcd of the three owner
orders. The owner floors are used once per occurrence.
For each surviving row it finds an exact signed product
address in the physical cut satisfying the new local
condition. Stock divisibility and the original square
equalities remain requirements for an actual candidate.

## Native obstruction and controls

For $s=2523089$ the data give $c=17$. At $M=4913$ the
normalized coefficients are $\alpha=476$, $\beta=1258$,
$\sigma=638$, and $52A=4564$. If every factor is in an
owner whose order is divisible by 17, then
$u\equiv1\bmod17$. The theorem applies with $R=D=17$
and $v=1$: $17\mid1258$ and $289\mid(476+1258)$.
The trace is 4131. The lower residue 3239 is
$734^2\bmod4913$. The upper residue is $2890=289\cdot10$,
which is a square modulo 289. Any square root modulo
4913 would be divisible by 17. Its quotient by 17
would have square 10 modulo 17, which is impossible.
Both masks pass the forced class at depths 1 and 2.
Depth 3 eliminates exactly 14 rows, seven owner
multisets at both tags. The resulting projection has
352 live rows.

The mixed $(29,30,31)$ row at the same $s$ and tag 1
has a signed and physically clipped projected product
with $u\equiv3\bmod4913$. Its two local radicands have
roots 133 and 51 modulo 4913. It fails exact $e\mid N$.
This checks why the all-owner order condition cannot
be inferred from the presence of some owners with
orders divisible by 17. The synthetic cancellation
control takes $\alpha=\beta=17$ and changes the trace
between $u=1$ and $u=18$.

## Verification boundary and cold replay

OrderedTrace.lean uses only Std. It proves the general
trace theorem, the exact quotient bridge and the
native upper-square contradiction with explicit
coefficient congruence premises. The Python replay binds
those premises and the 14 excluded row keys to the
archived inputs and authenticated stock receipts. It
compares the direct modular inverse and denominator-
cleared square tests at all unit residues for depths
1 through 3. It reads the earlier unit stock receipts
by exact hash. The old products and the archive-to-source
witness classification are external to this Lean file.

Use Python 3.9 or newer with the standard library and
Lean 4.28.0. The replay verifies hashes, compiles the
Lean declarations and compares the exact receipt.
The [archived stock inputs](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the original data.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply --include=check_p3_floor_transfer.py /path/to/D13-multiprime-p3-floor-transfer.patch
git apply --include=P3-29TAG1-TAIL.receipt.json /path/to/D13-multiprime-p3-29tag1-tail.patch
git apply --include=check_p3_owner35_floor.py --include=P3-OWNER35-FLOOR.receipt.json \
  /path/to/D13-multiprime-p3-owner35.patch
git apply /path/to/D13-multiprime-p3-order17.patch
bash replay-p3-order17.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

When Lean is outside PATH, give its executable as the third
argument. The toolchain marker pins the official release.
