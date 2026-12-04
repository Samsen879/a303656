# Gaussian transfer at the two D13 zero-phase slots

The receiver is the complete integer \(U\) of tag 1694572635. The frozen
main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The published upstream
receipt is #3570 at `10735c66c4be74b6ab104a4b3ae01f8bc9554864`.
`sources.json` pins exact blobs and byte hashes for every replay input.

## Original domain

Put \(m=22610\), \(h=m-1\), \(j=3^h\), \(g=3^m\), \(B=3^{92378}\),
\(A=(B-g)/2\), \(S=(B+g)/2\), \(F=f_{34}\), \(G=f_{36}\), and
\(N=S/(gFG)\). The scope consists of these two slots.

| Label | \(\tau\) | \((v_3(a),v_3(b))\) | Actual plus allocation | \(\sigma\) |
|---|---:|---:|---|---:|
| \(F\) | \(0\) | \((m-1,1)\) | \(d=gFe,\ t=Gk,\ k\equiv1\bmod96\) | \(+1\) |
| \(G\) | \(m\) | \((1,m-1)\) | \(d=Ge,\ t=gFk\) | \(-1\) |

All six axes and stocks \(a,b,d,t,e,k\) are positive ordinary integers
with \(ab=A,\ dt=S,\ ek=N\). The physical coordinates are
\(L=b-13a,\ M=b+13a,\ T=t-13d,\ V=t+13d\), with \(T,V>0\).
The original closed cuts are \(L_0\le L\le L_1<0\) and
\(t_0\le t\le t_1\). We retain
\(L^2+T^2=26(U-B)\), \(M^2-L^2=52A\), \(V^2-T^2=52S\), and integrality
of \((3L+2T)/26,(3T-2L)/26\). The fixed receiver carries the original
ordinary height, both heads, 49 valuations, and 42 inert checks.

## Complete two-base Gaussian transfer

Define
\[
 R=(b^2+t^2-169(a^2+d^2))/26,\qquad H=at+bd,\qquad Z=R+iH.
\]
The original Gaussian inverse gives \(t\equiv 5b\pmod{13}\).
The numerator of \(R\) is even because \(a,b\) are even and
\(d,t\) are odd. Indeed \(S\equiv1\pmod4\) gives \(T\equiv0\pmod4\),
and \(26(U-B)\equiv4\pmod{16}\) gives \(L\) even. The congruence
\(t\equiv5b\pmod{13}\) supplies the remaining divisor of 26. Since \(T>0\) and \(L<0\), \(0<at-bd<H\).
The expansion of the original squares gives the signed pair
\[
 R^2+H^2=\mathcal M:=U^2-g^2,\qquad R^2+(at-bd)^2=U^2-B^2.
\]
Indeed \(26U=169(a^2+d^2)+b^2+t^2\) and
\((a^2+d^2)(b^2+t^2)=(ab-dt)^2+H^2=(ab+dt)^2+(at-bd)^2\).

The anchor \(Z_0\) is reconstructed from literal source axes. We have
\(v_2(U-g)=1,\ v_2(U+g)=2\), hence \(v_2(\mathcal M)=3\). Every \(Z\)
of this norm is \((1+i)^3C\), where \(\operatorname{Norm}(C)=n=\mathcal M/8\).
Write \(C_0=Z_0/(1+i)^3\). For a fixed base \(C_*\) and any such \(C\),
take \(E=\gcd_{\mathbf Z[i]}(C_*,C)\), \(D=C_*/E\), \(K=C/E\).
Then \(D,K\) are coprime with equal norm, so \(D\mid\bar K\) and
\(K=u\bar D\) for a unit \(u\). Consequently
\[
 C=u(C_*/D)\bar D,\qquad D\mid C_*,
 \qquad \gcd_{\mathbf Z[i]}(D,\bar D)=1 .
\]
Conversely any such \(D\) gives a representation and recovers the same
division \(C_*/E\) up to a unit. The target is primitive exactly when
\(E\) is primitive and \(\gcd_{\mathbf Z[i]}(E,D)=1\), by taking the
four pairwise gcds in \(\gcd(E\bar D,\bar E D)\). Here primitive means
coprime rational coordinates for the odd norm \(n\).

Allow the two bases \(C_0,\bar C_0\). At a split rational prime whose
total exponent is \(s\) and whose same-side exponents in \(C_0,C\) are
\(a,b\), the two possible transfer exponents sum to
\(|a-b|+|s-a-b|\le s\). Inert exponents are fixed. It follows that the
two transfer norms have product at most \(n\), so one is at most
\(\lfloor\sqrt n\rfloor\). This argument needs no computed factorization.

## Phase lattice, original endpoints and the constant 438

The physical slots satisfy \(v_3(H)=h\) and
\(R\equiv\sigma U\pmod{j^2}\). The two terms \(at,bd\) have different
valuations, with minimum \(h\). For \(F\) use
\(U-R=13(a^2+d^2)\), and for \(G\) use \(U+R=(b^2+t^2)/13\). In particular \(Z\equiv\sigma U\pmod j\).

Let \(Z_*=(1+i)^3C_*\), \(uZ_*=r+is\), and \(D=x+iy\).
The congruence \(uZ_*\bar D\equiv\sigma UD\pmod j\) is
\[
 (r-\sigma U)x+sy\equiv0,\qquad sx-(r+\sigma U)y\equiv0\pmod j.
\]
The determinant is \(g^2\equiv0\pmod j\), and at least one of
\(r+\sigma U,r-\sigma U\) is a unit. Thus this is a single linear
congruence for \(y\) in terms of \(x\), or for \(x\) in terms of \(y\).
Generate on that lattice inside \(\operatorname{Norm}(D)\le
\lfloor\sqrt n\rfloor\); test exact Gaussian divisibility and primitivity
of the *transfer* \(D\). The fractional expression
\(uZ_*\bar D^2/\operatorname{Norm}(D)\) also allows the directed \(R,H\)
inequalities to be tested before exact division.

To reconstruct the closed \(R\) intervals use the increasing or
decreasing radical inverses at the original \(L\) endpoints. In slot
\(F\), the squared small norm is
\(Y=(a/j)^2+(d/j)^2\), using the decreasing inverses
\((\sqrt{L^2+52A}-L)/(26j)\) and \(S/(jt)\).
Then \(R=U-13j^2Y\). In slot \(G\) use
\(Y=(b/j)^2+(t/j)^2\), the increasing inverses
\((\sqrt{L^2+52A}+L)/(2j)\) and \(t/j\), and
\(R=j^2Y/13-U\). Both component intervals and the final \(R\) intervals
use inclusive ceil and floor. The replay compares all four exact
\(R\) endpoint fingerprints and all four \(Y\) endpoint fingerprints
against #3570. It reconstructs both original \(L,t\) endpoint pairs.

For each resulting interval \([\ell,r]\) we check
\(0<\ell<r<\sqrt{\mathcal M}\). Define
\[
 Q=(r-\ell)^2+
   \bigl(\lfloor\sqrt{\mathcal M-\ell^2}\rfloor+1
          -\lfloor\sqrt{\mathcal M-r^2}\rfloor\bigr)^2.
\]
This bounds the squared distance of two representatives on the upper
arc. The replay checks \(438Q\le2\mathcal M<439Q\) separately for
both original slots. Two distinct same-label representatives are
congruent modulo \(j\). For their relative transfer \(D\) we have
\(D-u\bar D\equiv0\pmod j\), with \(D-u\bar D\ne0\). Its squared norm
is at least \(4j^2\) for \(u=\pm1\), and at least \(2j^2\) for \(u=\pm i\).
By the exact chord identity
\[
 |Z_2-Z_1|^2=\mathcal M\,\operatorname{Norm}(D-u\bar D)/
                           \operatorname{Norm}(D)
\]
we obtain \(\operatorname{Norm}(D)\ge438\,3^{45218}\).

For either label a surviving \(R,H\) is submitted to the exact
#3570 lifting with \(H/j>0\). After recovering the axes, check
the original labels, \(ab=A,\ dt=S,\ ek=N\), the two square
differences, the lower circle, the Gaussian inverse and both original
cuts. The Gaussian representation and lattice tests are preliminary
gates. The method does not assert a surviving zero-phase integer.

## Native 48 classes and the primitive boundary

The anchor is an original integer at \(\tau=3124\) for the same
complete \(U\). Its literal \(ek=N\), the two norms and the original
root signs are checked. It is outside the target bridge.
It has \(\gcd(\Re C_0,\Im C_0)=17\), with
\(v_{17}(n)=2\). The anchor therefore supplies a genuine representation
lost by a primitive-only restriction.

Also \(17\nmid AFG\) and \(v_{17}(S)=v_{17}(N)=2\).
If \(d,t\) both have positive 17-depth then \(H=at+bd\) is divisible
by 17 and so is \(R\), by the fixed norm. If just one does, both
\(a,b\) are 17-units and \(H\) is a 17-unit. Thus for every full
original point, 17 divides both \(R,H\) exactly when
\((v_{17}(e),v_{17}(k))=(1,1)\). The replay also gives all three
literal plus-stock allocations by moving the two 17 factors of
the anchor's \(e,k\), retaining \(ek=N\) and the two genuine
zero-phase plus decompositions. Write \(k=17^v k_0\), with \(17\nmid k_0\). Since
\(17^2\equiv1\pmod{96}\), the \(F\) stock head \(k\equiv1\pmod{96}\)
allows \(v=1\) alone when \(k_0\equiv17\), and allows \(v=0,2\)
when \(k_0\equiv1\). For the actual anchor's complementary stock,
the three \(k\) residues are \(17,1,17\). Thus its balanced,
nonprimitive 17 allocation is the sole \(F\)-headed choice in
this literal stock packet. These controls concern plus stock; the
fixed receiver and the target bridge still have to be checked
after pairing the original minus axis.

Keep the unknown Gaussian remainder of \(C_0\) fixed. Reallocate the
two factors of 17 and the four genuine single factors
\(2+5i,\,5-34i,\,353+912i,\,1237+1942i\).
The replay checks prime norms \(29,1181,956353,5301533\), exact
divisibility, and every representation of the resulting 48 unit
classes. The three 17 allocations have rational content \(1,17,1\),
each repeated 16 times. The distribution of the maximum ternary
coordinate depth is \(1:32,\ 2:11,\ 3:4,\ 3124:1\).
All 48 fail the necessary \(h=22609\) phase.

## Factorization-free bound on the number of candidates

The same transfer spacing gives a count for both original slots
combined. If two deep unit classes differ only on a rational prime
packet \(P\mid n\) with \(\gcd(P,n/P)=1\), their relative transfer norm is at most \(P\).
Whether the signs \(\sigma\) agree or differ, choose
\(\epsilon=\pm1\) so the two representatives are congruent after
multiplying the second by \(\epsilon\). Now
\(D-\epsilon u\bar D\) is nonzero and has squared norm at least
\(2j^2\). Also \(\operatorname{Norm}(D-\epsilon u\bar D)\le
4\operatorname{Norm}(D)\). Thus \(2P<j^2\) allows at most one
deep unit class per fixed complementary allocation. With \(H>0\)
and \(Z\) a nonzero real class modulo 3, at most one unit associate
in a deep class is a directed candidate. Its sign specifies the
slot, and the #3570 lift gives at most one original axis tuple.

The replay constructs \(P\) from all actual factors at primes below
\(2^{16}\), together with the four known marker primes. This uses a
small ordinary prime sieve and exact rational gcds against \(n\).
It verifies \(P\parallel n\), \(2P<j^2\), and that the complementary
integer \(n_{\rm rem}\) has no prime below \(2^{16}\). The anchor's
odd norm can only contain split primes, since an inert prime would
divide both of its reduced coordinates, whose gcd is 17. For a split
prime of exponent \(b\) in \(n_{\rm rem}\) there are \(b+1\)
complementary allocations, and \((b+1)^{16}\le p^b\).
The count of original Gaussian candidates across both slots is therefore
at most \(\lfloor n_{\rm rem}^{1/16}\rfloor < 2^{18297}\).
The receipt pins the integer root and the derived residual norm by
their exact hex SHA-256. This bound applies to the full two-slot
domain and leaves the unknown factor allocation problem open.

## Offline replay

Materialize the four public byte-pinned inputs listed in
`sources.json` and run from this package directory.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json | cmp - receipt.json

Only the Python standard library is used. The receipt contains every
class digest and the four exact original \(R\) endpoint fingerprints.
