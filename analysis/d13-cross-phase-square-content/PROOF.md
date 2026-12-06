# A square-content veto for varying original plus axes

Use \(B=3^{92378}\), \(g=3^{22610}\), \(A=(B-g)/2\), \(S=(B+g)/2\),
and the complete fixed receiver \(U\). The prescribed plus stock is
\[
d=3^{22610-\tau}J_0e,\quad t=3^\tau(FG/J_0)k,\quad
J_0\in\{F,G\},\quad ek=N=S/(gFG),\quad dt=S.
\]
The quantities in the veto refer to \(U\), even when an actual
plus transfer has a different own receiver.

## Exact factorization-free criterion

Write \(K=26U,\ C=13A,\ W=K-169d^2-t^2\) and
\(\Delta=W^2-4C^2\). Every strict signed completion satisfies \(W>2C\).
Its squared coordinates \(b^2,(13a)^2\) are the roots of
\(x^2-Wx+C^2\).

Suppose \(W>2C\) and \(\Delta\) is an integer square. The two roots are
positive integers: \(W,\sqrt{\Delta}\) have the same parity by the
formula for \(\Delta\) modulo 4. For any positive integer roots \(x,y\)
with \(xy=C^2\),
\[
                     \gcd(x,y)=\gcd(W,C).
\]
To see this prime by prime, unequal valuations of \(x,y\) make the
valuation of \(x+y\) equal to the smaller, while the valuation of \(C\)
is their average. For equal valuations the average is their common
value and bounds the valuation of \(x+y\) from below. Dividing each
root by this gcd leaves coprime positive integers whose product is a
square, so they are both squares. Therefore the two roots themselves
are squares **if and only if** the single integer \(\gcd(W,C)\) is a
square. One can test this gcd before attempting the discriminant.

The original \(v_{13}(A)=1\) and \(13\nmid S\), so
\(W\equiv-t^2\pmod {13}\) is a unit. Of the two roots, the 13-unit root
must be \(b^2\). The other has valuation 4 and gives \((13a)^2\).
This is the only physical order: the original Gaussian condition
\(3(b-13a)+2(t-13d)\equiv0\pmod {13}\) forbids \(13\mid b\).
With square roots found, \(ab=A\) follows with positive axes. The
prescribed signs, both endpoint cuts, the full Gaussian numerators
modulo 26, the required stock label with \(ek=N\), and the original
receiver gates still belong to the acceptance test. This characterizes
the square hurdle for any supplied literal plus divisor. The proof
does not require factoring large stocks or selecting minus directions.

## Moving the veto upstream to plus address classes

Let \(D_0\mid C\) be a known stock divisor with
\(\gcd(D_0,C/D_0)=1\). The square condition then requires
\(\gcd(W,D_0)\) to be a square. The full-power hypothesis matters:
the actual positive has \(\gcd(W,C)=4\), and using the unsaturated
modulus 2 would wrongly reject it.

If also \(\gcd(D_0,S)=1\), multiplication by the unit \(t^2\) gives
\[
\gcd(W,D_0)=\gcd(t^4-Kt^2+(13S)^2,D_0).
\]
This is an exact factorization-free veto on whole \(t\bmod D_0\)
classes. It applies to both original stock labels and all phases
because it depends on the final literal \(t\) address. A nonunit
projection at 3 is not used. The full gcd criterion on exact \(W\)
retains all powers at 3.

At the actual receiver with tag 337744603, \(109\parallel C\).
Modulo 109 the quartic is
\((t^2-36)(t^2-80)\), so exactly the classes
\(6,25,84,103\pmod {109}\) are vetoed by this stock divisor.
This excludes every exact original allocation in these four classes,
even if its real cuts and other local tests pass. It is a scoped
exclusion of the residue classes for this receiver.

## Signed phase restriction and simultaneous changes

Write \(L=b-13a,\ T=t-13d\). At the fixed receiver and strict signs,
\(L^2+T^2=26(U-B)\) and both roots have magnitudes at most
\(W_0=\lfloor\sqrt{26(U-B)-1}\rfloor\).
For \(x=d/\sqrt{S/13}\) we have
\(T/\sqrt{13S}=x^{-1}-x\). The ordinary height gives \(U<10B/7\),
and \(S\ge B/2\) implies \(T^2/(13S)<12/7<9/4\).
Thus \(1/2<x<2\) and the sign of \(T\) selects one side of \(x=1\).
The exact integer bounds from that side have \(d_{\rm hi}<2d_{\rm lo}\).
For known 3-free \(J_0e\), the least exponent with
\(3^{22610-\tau}J_0e\ge d_{\rm lo}\) is obtained by binary search.
It is the only possible exponent on that signed sheet, and if it
misses the upper bound there is none. The real plus cut determines the
phase without using the minus axis.

There is a related simultaneous bound for two middle-phase completions
at the same \(U\) and on the same signed sheet. The minus axis has the
same width bound with \(a,A,L\) in place of \(d,S,T\):
\(A>9B/20\) gives \(L^2/(13A)<40/21<9/4\). Let \(r,s\) be the
3-free positive rational ratios of the new and old cores of \(a,d\),
respectively. The actual ratios are \(r3^i,s3^j\), both in
\((1/2,2)\). The middle-phase 3-head makes
\(v_3(a)\) either 0 or 22610 at each point, so
\(i\in\{0,22610,-22610\}\). Thus the minus interval permits at most
one \(i\). The plus interval permits at most two consecutive \(j\).
Dividing the two original orientation congruences \(t\equiv5b\)
at the two points shows \(s3^j\equiv r3^i\pmod {13}\).
All these ratios are units at 13, since both minus \(a\)'s have
exact valuation one there. As 3 has order 3 modulo 13, this leaves
at most one simultaneous shift pair for prescribed distinct core
ratios, or none. The bound permits arbitrary changes of both 3-free
cores. The square-content condition can still veto the unique
remaining projected shift.

## Literal controls and replay

The two inputs are pinned in sources.json. The original receiver
is the second #2339 anchor at 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24,
on frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
Its original phase is 1431, label F. The replay checks the 49 marked
cells, 42 inert cells, ordinary height, both heads, both signed
Gaussian norms, and the source square content 4.

All transfers in the table keep the literal \(ek=N\), fall within the
original fixed receiver's separate directed endpoint cuts, and admit
the inherited literal minus axes at their own ordinary-height \(U\).
At those own receivers they pass the Gaussian direction, both original
norms, both heads, and all 42 inert gates. At the fixed receiver the
veto applies to **every** possible minus completion. The compact plus
stock indices in the replay are zero-based.

| Phase | Own tag | \(t\bmod109\) | Exact \(\gcd(W,C)\) at fixed \(U\) | \(\Delta/109^2\bmod109\) |
| ---: | ---: | ---: | ---: | ---: |
| 1431 | 3392730843 | 6 | 436 | 76 |
| 1536 | 1745584219 | 103 | 436 | 66 |
| 1307 | 4254315355 | 103 | 436 | 46 |

The phase-1431 transfer is the earlier real-interval adverse, now
tested by the new invariant. The other two are distinct transfers.
At both new phases the last column is a nonzero square modulo 109.
Since the full discriminant then has valuation 2, it is a square in
\(\mathbf Q_{109}\). Nevertheless the two roots of the quadratic have
common valuation one, so it has no ordered pair of 109-adic squared
coordinates. These controls separate square-discriminant compatibility
at every 109-adic depth from the literal original square conditions.
All three transfers pass the rounded endpoint and relative
orientation tests; none gives a new fixed-receiver point.

The replay evaluates three named pairs of literal transfers and does
not reproduce the old direction search or reconstruct any minus axes
at those three projected candidates. No claim is made about the other
plus address classes.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json COMPACT_STOCK.txt | cmp - receipt.json
~~~
