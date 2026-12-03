# D13 primitive stock rectangles and exact owner content

This is an exact packet-recovery interface for the native
stock phases F=f34 at tau=3124 and G=f36 at tau=19486 from
#3469. It uses the same receiver 1694572635. All signed
roots, stock ownership and physical cuts retain their original
meaning. The single-loss test is conditional on the inherited
large-prime 11305 regime.

## The primitive plus rectangle

Set r=3124, g=3^22610, C0=13*3^16362*F and
S=g*F*G*N. On the original F anchor write
ks=t_*/(3^r G) and es=d_*/(3^19486 F). Thus ks*es=N.
For the candidate, take w=k on F and w=e on G, and set
delta=1 or 13, respectively. In the preceding notation
z=delta*w. The original quotient gives a unique rectangle

    w=a*c,    ks=b*c,    es=a*d0,    N/w=b*d0,    gcd(a,b)=1.

Indeed c=gcd(w,ks), a=w/c and b=ks/c. From w|N and
gcd(a,b)=1, a necessarily divides es. This fixes d0=es/a
by one exact division. Receipt variables a,b,c,d0 here are
rectangle integers, distinct from the original minus and
plus axes.

For epsilon,eta in {-1,+1}, define the primitive factors

    A_epsilon=delta*a+epsilon*b,
    B_eta=delta*G*c+eta*C0*d0.

These are the earlier low and high factors after removing
the compulsory stock content c and a*ks, respectively. Direct
substitution into the original signed Delta gives

    delta²*Delta = 3^6248 * A_- * A_+ * B_- * B_+.

This is an exact integer identity. It uses the literal
reciprocal quotient. On G the original T coordinate still
has its positive physical sign, with the two summands
exchanged before taking their difference.

## Exact signed cross-gcd identities

The anchor satisfies

    T_*/3^r = G*ks-C0*es,    V_*/3^r = G*ks+C0*es.

The rectangle gives the linear identity

    G*c*A_epsilon - a*B_eta = epsilon*G*ks-eta*C0*es.

Since gcd(A_epsilon,a)=1, no loss in valuation is possible in
taking its gcd with the left factor. Thus

    gcd(A_epsilon,B_eta) = gcd(A_epsilon,T_*/3^r)
        if epsilon=eta,
    gcd(A_epsilon,B_eta) = gcd(A_epsilon,V_*/3^r)
        if epsilon=-eta.

These are equalities for the entire integer contents, not
prime-by-prime predictions. In the native source the same
anchor's gcd(ks,es) is exactly 17. The low pair has gcd 2
and the high pair has gcd 2*delta*gcd(c,d0), with
gcd(c,d0)|17. The four cross contents, after stripping 2
and 17, are consequently pairwise coprime. Each is assigned
to its exact anchor owner. This refinement is independent
of a numerical capacity bound.

Let T_g and V_g be the original good stocks, and write
X=A_-*A_+. At the actual owner primes, the preceding
primitive reconstruction gives

    d_T = gcd(T_g,T') = gcd(T_g,X),
    d_V = gcd(V_g,V') = gcd(V_g,X).

For example, the original formula writes the signed
delta*T'/3^r as, up to the G sign, delta²*G*a*c-C0*b*d0.
Multiplying this by a gives G*c*X plus
b*(G*ks-C0*es). The multiplier and G*c are units over T_g,
and the latter anchor term is zero modulo T_g. The + case
works over V_g. These unit premises are checked exactly.
So a literal coefficient determines both retained T and V
and their omitted quotients without factoring the stocks.

## Mirror rectangle on the native minus coordinate

On an actual common original point the normalized R8 coordinate
q divides a0=52A/g. The anchor qs=(M_*+L_*)/g is positive,
a0/qs=M_*-L_*. Write

    q=u*C,    qs=v*C,    a0=u*v*C*D,    gcd(u,v)=1.

Take C>0, allow signed u and D, and reconstruct by exact
division. Define low slots A_epsilon=u+epsilon*v and high
slots B_eta=g*C+eta*D. Then

    4*Delta = -A_-*A_+*B_-*B_+,
    g*C*A_epsilon-u*B_eta = epsilon*g*qs-eta*a0/qs.

The same-sign owner is now 2L_* and the opposite-sign owner
is 2M_*. The exact gcd formula follows just as for z.
The literal anchor has gcd(qs,a0/qs)=4, so outside the
power of 2 the two low slots are coprime and the two high
slots are coprime. All four odd cross contents are pairwise
coprime. With the actual W units, the two owner readbacks
on this side are gcd(W2_g,u²-v²) and gcd(W4_g,u²-v²).
Each equals the gcd of its own stock with its actual hidden
root. For example, multiply g*C*u-v*D by u and subtract
g*C*(u²-v²); the remainder is v*(g*qs-a0/qs)=2v*L_*.
Use the positive sign for M_*. Keep the W stocks separate
until the z and q rectangles give the same exact Delta
at the literal original signed point.

## A factorization-free packet test and its limit

On a literal coefficient with exact Delta, take each W
stock separately. Its gcd against Delta with the stock
squared is forced to be a square for a literal integer
root:

    gcd(W_g²,Delta) = gcd(W_g,W')².

This equality follows by subtracting Delta from W_*².
Each W prime occupies a unique primitive z slot, because
the exact cross owners are T and V and the verified W units
also remove the only same-pair content. Thus one can test
each slot gcd against W_g² for squareness. If the tests
pass, the product's integer square root determines the
only possible retained W cofactor. The omitted quotient
is then fixed. Under the inherited single-loss hypothesis
each omitted quotient on W,T,V must be exactly one proved
simple prime. These are direct packet tests with no
factorization of an entire stock. Applying the dual test
on a native q uses the squared T and V stocks.

The square-content test tests local loads. Its sufficiency
fails on genuine positive physical stock axes, as the
following exact controls show.

| Branch | tau | a | b | v3(Delta) |
|---|---:|---:|---:|---:|
| F | 3124 | 56227703611393 | 36075741132577 | 6249 |
| G | 19486 | 149873 | 3767233 | 6249 |

Both positive controls have literal integer e,k,d,t,
e*k=N and k=N/e, positive T,V, and the original L and t
cuts on the signed real-root candidates. Both W profiles
have four unit square loads. Both literal original L,M
radicands nevertheless fail. The exact TV readback is
(1,1) in each control. In particular T_g loses its three
proved distinct small primes 101, 131, 139, so the full
single-loss gate rejects each even before W square roots.
The controls refute sufficiency of the W parity test
alone on real stock, rather than claiming a remaining
three-loss packet.

The replay also constructs an independent integer minus
axis with q=qs*2851/2053, using its exact original minus
quotient and both signed integer roots. Its real plus side
is inside the directed cut, while both plus radicands fail
the integer square test. Its actual W cross gcds verify
the reciprocal rectangle formula. This minus control and
the two plus controls are distinct and are never pooled.

## Replay

Use the immutable #3469 source and the five original inputs
in sources.json. The predecessor replay validates both
seven-row anchors, all original cuts, and the earlier
genuine stock quotient controls before the new checks.

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs /path/to/phase.py | cmp receipt.json -

The new checker tests only the displayed fixed controls.
It does not extend a denominator scan, change any previous
numerical cutoff, or add a remote write.
