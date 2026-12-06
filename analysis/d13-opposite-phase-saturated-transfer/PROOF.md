# Saturated reciprocal transfer across the original D13 plus labels

Fix the complete receiver \(U\) and the original constants
\(B=3^{92378}\), \(g=3^{22610}\), \(A=(B-g)/2\), \(S=(B+g)/2\).
Let \(K=26U\), \(C=13A\), \(M_0=C/g\), and
\(W(d,t)=K-169d^2-t^2\). The literal plus axes satisfy \(dt=S\).
The authentic stock has \(\gcd(M_0,S)=1\), including the factor 13.
Hence every actual \(t\) and \(d\) is a unit on each modulus used below.

A completion has squared minus coordinates \(b^2,(13a)^2\), with
sum \(W\) and product \(C^2\). Their gcd is \(\gcd(W,C)\):
at an unequal pair of valuations the sum has the smaller valuation,
and at an equal pair the valuation of \(C\) gives the common value.
For actual squared coordinates this gcd must be square. In particular
if \(p\parallel C\), the class \(W=0\pmod p\) is impossible.
At an odd such \(p\), when \(W\) is a unit, it must be a square for the
two original tests \(W\pm2C\). If it is a square unit, both of those
are square units at all \(p\)-adic depths by simple-root lifting.
This last statement concerns the two local square tests alone.

## Joint saturation and a common-depth bound

Let two literal pairs be related by
\(t'=(r/s)d,\ d'=(s/r)t\), where \(r,s\) are units modulo \(M_0\).
No assumption about prime factorization of \(M_0\) is required.
Put \(J=r^2-169s^2\). Direct substitution gives the exact identity
\[
r^2(W'-W)=J(t^2-t'^2).
\]
In particular the two sides have identical content at every complete
stock modulus dividing \(J\). The **largest unitary divisor** \(I\) of
\(M_0\) which divides \(J\) can be found by the following gcd algorithm.

1. Set \(H=M_0/\gcd(M_0,J)\).
2. Replace \(H\) by \(\gcd(M_0,H^2)\) until it is unchanged.
3. Return \(I=M_0/H\).

A prime appears in the initial \(H\) exactly when its full stock depth
does not divide \(J\). Each iteration doubles its capped valuation, so
the stable value contains each such prime to the full stock depth.
Consequently \(\gcd(W,I)=\gcd(W',I)\), retaining parity at every prime
in that complete substock. This is a uniform veto transfer on \(I\),
including composite moduli and arbitrary positive stock capacities.
It does not treat a partial valuation as a full owner.

For any modulus \(M_1\mid M_0\) there is also an exact common-content
readback
\[
\gcd(M_1,W,W')=\gcd(M_1,W,J(t^2-t'^2)).
\]
A factorization-free upper bound comes from
\[
\mathcal R=(rsK)^2-(r^2+169s^2)^2 S^2,\qquad
\gcd(M_1,W,W')\mid J\mathcal R.
\]
To see the second assertion, take \(p^n\) in the common gcd. If
\(n\le v_p(J)\) its depth is already paid by \(J\). Otherwise work
modulo \(p^{n-v_p(J)}\), where \(t^2=t'^2\).
Since \(s^2t^2t'^2=r^2S^2\) and \(W=0\) at this depth,
\(s^2t^4=r^2S^2\) and
\(s^2Kt^2=(r^2+169s^2)S^2\). Square the second equation and substitute
the first, then cancel the unit \(S^2\). This pays the remaining depth
in \(\mathcal R\). When \(J=0\), the direct identity already gives
\(W=W'\) and no divisions by \(J\) are needed.

## Exact phase and signed geometry for exchanged cores

The original plus labels are
\(d=3^{22610-\tau}F e,\ t=3^\tau G k\) and its opposite with
\(F,G\) interchanged, with \(ek=N=S/(gFG)\).
Consider the **entire family** in which the G mate has
\(e'=k,\ k'=e\). For \(j=\tau'-(22610-\tau)\) one then has
\(t'=3^j d,\ d'=3^{-j}t\). These must be ordinary positive
integers and pay both original endpoint cuts.

For either pair under the ordinary-height cut put
\(x=d/\sqrt{S/13}\). Since
\(T/\sqrt{13S}=x^{-1}-x\) and \(T^2/(13S)<12/7<9/4\),
we have \(1/2<x<2\). Positive \(T\) puts \(x<1\), and negative \(T\)
puts \(x>1\). The two cores obey \(3^j=13/(xx')\).
Thus both positive signs force \(3^j=27\), both negative signs force
\(3^j=9\), and mixed signs force \(3^j=9\).
For the last case use \(1/2<xx'<2\), so \(13/2<3^j<26\).
This is a necessary phase restriction for all cores in this family,
with no scan of \(\tau\). It does not assert that a particular projected
mate is physically in height.

At receiver tag 337744603 the full unitary transfer is
\(I=560=2^4\cdot5\cdot7\) for \(3^j=27\). For \(3^j=9\) the raw
gcd is 8 and the complete unitary transfer is 1. In particular,
company of a partial 2-depth is not an isometry on the entire stock.
At 109 both multipliers have \(J\) and \(\mathcal R\) units
(the resultant residues are respectively 52 for 9 and 3 for 27).
Thus a content veto at 109 cannot be copied to the mate as a zero
trace at 109. It is possible to read a **signed square** veto there.

## Paired CRT classes and their exact scope

For the stated fixed \(U\), the source F content veto is
\(t\bmod109\in\{6,25,84,103\}\). The source quartic factors as
\((t^2-36)(t^2-80)\) there. On the G side, compute the exact image
\(t'=\lambda S/t\) separately modulo 37 and 109, where
\(37\parallel C,\ 109\parallel C\) and \(t\) is a unit at both.
Apply the complete two-square condition above. Zero trace is a
saturated-content veto, and a nonsquare unit trace is a signed-square
veto. A square unit makes both signed radicands local squares.
The replay cross-checks the images by the quartic numerator and
by independent reciprocal trace evaluation.

Take all 36 unit source addresses modulo 37 and the four specified
source addresses modulo 109. The product has 144 classes. The counts
factor, so the product of the two small tables suffices.

| Allowed sign-relative multiplier | Live at 37 | Live at 109 | G side locally live | G side vetoed |
| --- | ---: | ---: | ---: | ---: |
| 9 | 16 | 2 | 32 | 112 |
| 27 | 16 | 4 | 64 | 80 |

Every G-vetoed cell excludes **both** possible roles in the paired
family at this fixed \(U\): the F side by the original saturated
109 gate, the G side by the new signed or saturated image gate.
The counts are classes, not actual factor allocations. At multiplier
9 the source residues \(6,103\) give \(W'=54\) at 109, a nonsquare
even though the G content there is a unit. At multiplier 27 the source
37-residues \(5,11,26,32\) give \(W'=0\) at 37. These tests are
performed on one and the same literal reciprocal transfer.

## Actual signed fixtures and replay

The immutable axes and compact stock are in sources.json.
The fixed receiver is the second #2339 anchor at
541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24, on frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. The replay checks its
49 original valuation cells, 42 inert gates, heads and signed norms.

All three paired plus fixtures use exact exchanged \(e,k\) and check
literal \(ek=N\). Both F and G axes are true stock with their own
positive ordinary-height integer points, original Gaussian
orientation, both signed norms, both heads, and all 42 inert gates.
Each side is also inside the fixed receiver's separate physical L
and T cuts. This follows by exact integer endpoint tests, not by
assigning their own energies to the fixed receiver. For the G
orientation the replay uses a named exact minus exchange. In the
table all vetoes and traces are at the fixed \(U\).

| F phase | G phase | G \(T\) sign | G own tag | Fixed-\(U\) outcome |
| ---: | ---: | ---: | ---: | --- |
| 1307 | 21305 | − | 3820206299 | \(W'=54\bmod109\), signed-square veto |
| 1536 | 21077 | + | 1211637147 | exact content \(148=4\cdot37\), saturated veto |
| 1431 | 21182 | + | 1784266331 | both local tables and full content pass, exact integer discriminant fails |

The third pair is an actual adverse to treating the accepted local
classes as a global square criterion. Its G side has \(W'=33\bmod37\)
and \(W'=9\bmod109\), both square units. Both exact signed radicands
are also square units at 5 and 7, its full content is 4, but the
complete integer discriminant is not a square. No new fixed-\(U\)
point is asserted. The theorem covers unchanged swapped cores and
the more general stated saturation identity, and it does not
enumerate unrestricted exchanged cores.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json COMPACT_STOCK.txt | cmp - receipt.json
~~~
