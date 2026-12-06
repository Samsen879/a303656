# Balanced signed fibre bounds for the class-8 finite comparator

Use the frozen positive weights \(v_x\) and original labels
\((c,d)\) of shifts \(s=3^c+5^d\). The represented class is
\(8\bmod60\). The literal cuts \((L,U]\) are
\((0,\lfloor X\rfloor]\) and \((\lfloor X\rfloor,\lfloor2X\rfloor]\).
For each cut retain \(W=U-L\), the full eligible original label
count \(N\), and \(B=\lfloor\log_2 U\rfloor\).
The frozen mixed score is \(S_{xy}=1-v_xv_y\).
Only its raw prefix terms of degrees two through four change.
The same direct positive support calculation, first moments,
unweighted upper bound, linear shared-period prefix, and
endpoint, repeat and tail costs are carried.

## 1. A directed contraction using a separate balanced factor

Fix a divisor \(r\le4096\) of the inherited prefix, with
scalar \(a_r>0\) and type \(\tau\). Put \(M=\operatorname{lcm}(120,r)\).
The raw pair law has four axes, of bases \(3,5,3,5\). The
\(b\)-axis has empirical law \(\mu\) from its actual first
\(n=1+\lfloor\log_b U\rfloor\) exponents, compressed by its
ordered head and cycle at \(M\). Its complete-cycle law is
\(\nu\) and its signed deviation is \(\Delta=\mu-\nu\).
The exponent state keeps its tag and actual mark modulo 120.

The signed kernel on the collision \(s=t\bmod r\) is
\(F_\tau=S_{xy}K_\tau\) with its exact compatibility
condition. Define \(-u_\tau\) and \(v_\tau\) to be lower
and upper endpoints for it, allowing zero. They are found
over all marked records obtained from \(0\le c\le4,\ 0\le d\le2\).
These representatives cover the heads and all later phases
modulo 120. The sign heights here concern the actual mixed
score and local kernel. The code finds each exact maximum,
then rounds it upward to a multiple of \(2^{-32}\) before
computing the two directed corner maxima.

In a tensor term of degree at least two, choose one
deviation axis and hold the other three exponents fixed.
The collision fixes one projected value \(b^e\bmod r\)
on the chosen axis. On that fibre let \(P,N\) be its
positive and negative deviation masses. If the product of
the external coefficients has positive sign, the adverse
inner contribution is at most \(u_\tau P+v_\tau N\).
For negative external sign the bound is \(v_\tau P+u_\tau N\).
The signs are retained throughout this step.

The external product measure contains another deviation
axis, so its total mass is zero. Its positive and negative
parts have equal total masses, each half of the product
of the external variation masses. This uses the whole
external sum, with any impossible collision treated as zero.
For an arbitrary joint law the two signs would need
separate total masses. Applied here, the two separate
uniform inner caps can be averaged. A lower bound for the
tensor term then follows by multiplying their average by
the external variation mass and taking the negative.
Reversing the kernel sign interchanges the two cap values,
so the same number is an absolute bound if needed. There
is no balance assertion about a single projected fibre.

If the chosen axis has the stable positive law instead,
its projected fibre mass is at most \(1/\ell\) for its
period \(\ell\) at \(r\). The external product still
contains deviations. The directed kernel factor is then
\((u_\tau+v_\tau)/(2\ell)\).
When no stable axis is present one can also use
\((u_\tau+v_\tau)/2\) on the full signed product and absorb
the collision indicator in the kernel range. Each of these
choices is valid separately, so the least directed bound
can be taken for each divisor and term.

## 2. Exact ordered masses and corner maximization

Let \(h,p\) be this axis's head and period at \(M\).
For \(n\ge h\), write \(j=(n-h)\bmod p\), and let \(w=h+j\).
A head state has deviation \(1/n\). A stable state has
deviation \(({\bf1}_{e<h+j}-w/p)/n\).
On a specified \(r\)-fibre write \(H\) for its head count,
\(m\) for its complete stable count, and \(k(j)\) for the
number of those stable states among the first \(j\) in
cycle order. The positive and negative masses times \(np\)
are exactly
\[
  P^\#=Hp+k(j)(p-w)_+,\qquad
  N^\#=(m-k(j))w+k(j)(w-p)_+ .
\]
These expressions also handle a head projecting onto the
same residue as stable states. They add absolute
sign-specific masses in that case.

For each fibre, \(k(j)\) changes only immediately after
one of its listed stable exponents. On each resulting
interval of integer \(j\), the two numerators are affine
on either side of \(j=p-h\). To maximize \(uP^\#+vN^\#\)
or \(vP^\#+uN^\#\) over the entire period, check the
integer endpoints and include \(p-h\) if it is interior.
This yields the exact two directed maxima \(\alpha,\beta\)
over all possible fibres and ordered remainder lengths. It
does not require an \(r\)-by-\(p\) scan. The total number
of candidate corners is linear in the number of stable
states plus the number of reached fibres. The maximum
uses integer numerator arithmetic with a common
denominator for the two heights.

The average conditional coefficient after the earlier sign
balance is \((\alpha+\beta)/(2np)\).
Use \(n^{-1}\le c_b/B\) for \(c_3=5/3,\ c_5=5/2\), and the
pinned total variation envelope
\[
 \|\Delta\|_1\le G_b/B,\qquad
 G_b=2c_b(h+p/4).
\]
Here the norm is the sum of absolute masses on the original
head and cycle states. For each tensor subset \(I\) the
coefficient of \(B^{-|I|}\) is the minimum from all eligible
axis choices. For a deviation axis \(i\) it is at most
\(c_i(\alpha_i+\beta_i)/(2p_i)\prod_{j\in I\setminus\{i\}}G_j\).
For a stable axis it is at most
\((u_\tau+v_\tau)/(2\ell_i)\prod_{j\in I}G_j\).
Sum those per-term coefficients with the exact weights \(a_r\).

An ablation uses the same marked heights and the exact
corners, but prices the kernel by \(\max(u_\tau,v_\tau)\)
and the fibre by \(P^\#+N^\#\). It tests the effect of
preserving both directions apart from the effect of
conditioning and using typed heights. The positive direct
envelope is separate and supplies no lower bound here.

## 3. Signed restriction on the original cuts

For an eligible unequal pair write \(z=\max(s,t)\).
Its exact physical factor is
\[
 A=\frac{(U-z+1)_+-(L-z+1)_+}{W}.
\]
It includes the singleton at \(z=U\). With \(\kappa\)
the retained label mass of the raw rectangle,
the signed term on the eligible square is the raw term
minus its omitted part, all multiplied by \(\kappa^{-2}\).
The pinned negative normalization payment bounds the
adverse contribution of the normalization of the raw
term. Its positive deletion and availability payments
price the omitted terms. The two labels of shift 28 and
all other labels remain separate, with equal numerical
shifts treated by the old physical repeat term.
This is the existing directed restriction formula with
the original \(W,N\). Replacing the raw higher loss in
it decreases the comparison charge by exactly the
difference of the two allowances.

The actual finite comparator uses a lower bound on
\[
 (Z-V)-Z\max(0,1-r_*^2)
\]
with \(Z,V\) the normalized unweighted and weighted
second moments and \(r_*\) a directed lower bound for the
actual first ratio. The calculation preserves its old
\(Z\) upper bound and \(r_*\). Its only added room is the
signed raw-prefix saving. Independently, the direct
support calculation retains the previous positive prefix
reduction and its original normalization.

## 4. Native and limiting-scope controls

A signed factor with masses \((1,-1)\) and tested kernel
\((-2,0)\) gives \(-2\). Averaging two external signs
using heights \(2,0\) would underpay it when the
external law is positive. This is why the argument
requires another deviation axis, and why the old
linear charge is kept.

At \(r=7\) with the base-5 clock at \(M=840\) and
\(n=6\), the deviations at exponents 0 and 6 project
to residue 1 with opposite masses and different marks.
Their signed projected sum vanishes. Their actual signed
mixed contraction against the marked target 32 is
nonzero. The replay also compares the corner algorithm
against every ordered remainder at several native moduli
and checks both signs of the tensor terms on both
physical small cuts. It carries the original signed
endpoint checks, including the head mark of shift 6
and both distinct tags of shift 28.

The priced analytic range from the joint-pair theorem
starts at \(B=16384\). Inside its early \(q=14\) block,
the new comparison charge is a positive-coefficient
inverse-power sum. The other second charges decrease,
and the directed first-ratio bound increases while
remaining positive. Thus the signed comparison margin
increases. Direct support on the same block was
previously proved nondecreasing. For each cut once its
own \(B\) reaches 24977, the earlier pinned later floors
and strict comparison apply. The new certificate uses this full early block. Smaller bit
lengths lie outside the priced range of this certificate.


## 5. Directed comparison result

The old raw higher prefix is the largest finite signed
payment throughout \(16384\le B\le17668\). The replay
checks that its value at 17668 exceeds every other signed
payment at 16384, including the first-ratio penalty.
All of those other payments are nonincreasing in this block.
At \(B=16384\), the next largest individual payments are
the typed harmonic charge, at most \(8.100265\cdot10^{-6}\),
and negative normalization, at most \(6.117079\cdot10^{-6}\).
The first-ratio penalty is at most \(2.080859\cdot10^{-6}\).

| Higher raw signed prefix at \(B=16384\) | Directed interval |
|---|---:|
| Old projected allowance | \([0.000044674996925997,0.000044674996925998]\) |
| Exact fibres and typed absolute kernel height | \([0.000000225126928626,0.000000225126928627]\) |
| Separate signs and balanced external factor | \([0.000000150402613066,0.000000150402613067]\) |

The typed absolute bound already clears the joint margin.
The separate-sign reduction then saves about one third
of that smaller bound. Both use the actual mixed kernel.
The rounding of the two kernel heights is upward before
taking any finite maxima.

At \(B=16384\), the inherited comparison margin is in
\([-0.000012690241353022,-0.000012690241353021]\).
The new directed margin is in
\([0.000031834352959909,0.000031834352959910]\).
The direct support lower bound there is unchanged in
\([0.871549351650573942,0.871549351650573943]\).
The old comparison change between \(B=17667\) and \(17668\)
is reproduced before the new charge is applied.

Thus, for every real \(X\ge2^{16384}\), both original physical
cuts have support greater than 87.15493516% among their
class-8 integers and a strict improvement over the actual
finite unweighted quotient. The fixed 86.8% direct-support
target is therefore paid at the start of the priced block.
The independently pinned stronger floors from
\(2^{17668},2^{24977},2^{50772},2^{55669},2^{116355},2^{182299}\)
retain their original starts.
