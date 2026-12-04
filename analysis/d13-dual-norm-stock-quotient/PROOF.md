# D13 simultaneous norms and the directed stock quotient

This certificate uses the complete receiver \(U\) with tag 1694572635,
frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`, and
[#3570 at 10735c66c4be74b6ab104a4b3ae01f8bc9554864](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
The four exact public inputs and their byte pins are in `sources.json`.

## Original domain

Write \(m=22610,\ j=3^{22609},\ g=3j,\ B=3^{92378},\
D=B/g=3^{69768}\), \(A=(B-g)/2,\ S=(B+g)/2,\ F=f_{34},\ G=f_{36}\),
and \(N=S/(gFG)\). We retain these two slots.

| Slot | Phase | \((v_3(a),v_3(b))\) | Plus stock | \(\sigma\) |
|---|---:|---|---|---:|
| \(F\) | \(\tau=0\) | \((22609,1)\) | \(d=gFe,\ t=Gk,\ k\equiv1\bmod96\) | \(+1\) |
| \(G\) | \(\tau=m\) | \((1,22609)\) | \(d=Ge,\ t=gFk\) | \(-1\) |

The axes and stocks are positive ordinary integers, with
\(ab=A,\ dt=S,\ ek=N\). The original quantities are
\(L=b-13a,\ M=b+13a,\ T=t-13d,\ V=t+13d\).
We retain both original closed cuts \(L_0\le L\le L_1<0\) and
\(t_0\le t\le t_1\), \(T>0\), the lower circle and both exact
square differences, and the original Gaussian inverse in
\(\mathbf Z[i]\). The complete fixed \(U\) retains the ordinary
height, both heads, 49 exact valuations, and 42 inert conditions.

## The second norm imposes two known stock moduli

Keep the first simultaneous norm from the Gaussian transfer, and
normalize both ordinates:
\[
R=\frac{b^2+t^2-169(a^2+d^2)}{26},\qquad
W=\frac{at+bd}{j},\qquad w=\frac{at-bd}{j}.
\]
At an original point \(0<w<W\), since \(T>0\) and \(L<0\). We have
\[
R^2+j^2W^2=\mathcal M:=U^2-g^2,\qquad
R^2+j^2w^2=U^2-B^2,\qquad
W^2-w^2=9(D^2-1).
\]
Write the normalized axes as \((a',b',d',t')=(a/j,b,d/j,t)\) on \(F\)
and \((a,b/j,d,t/j)\) on \(G\), and set
\(P=a'^2+d'^2,\ Q=b'^2+t'^2\). Then \(PQ=W^2+9\).
The literal energy gives
\[
\begin{array}{c|cc}
  &P&Q\\ \hline
F &(U-R)/(13j^2)&13(U+R)\\
G &(U-R)/13&13(U+R)/j^2 .
\end{array}
\]
Consequently \(R\equiv\sigma U\bmod j^2\).
Since the normalized axes retain exactly the common 3-content,
\(P,Q\) are odd coprime 3-units. For coprimality away from 3 use
\(a'^2(b'^2+t'^2)-t'^2(a'^2+d'^2)=-9D\).

Let \(A'=A/j,\ S'=S/j,\ u=(W+w)/2=a't'\), and
\(v=(W-w)/2=b'd'\). The two exact identities are
\[
DW-w=\frac{2}{3}b't'P,\qquad
DW+w=\frac{2}{3}a'd'Q.
\]
For example, \(DW-w=(D-1)u+(D+1)v=2(A'u+S'v)/3\).
The original \(F,G\) stock placements now force the following congruences.

| Slot | First congruence | Second congruence |
|---|---|---|
| \(F\) | \(w\equiv DW\bmod 2GP\) | \(w\equiv-DW\bmod 2FQ\) |
| \(G\) | \(w\equiv DW\bmod 2FP\) | \(w\equiv-DW\bmod 2GQ\) |

For example on \(F\), \(d'=3Fe,\ t'=Gk,\ 3\mid b'\).
On \(G\), \(d'=Ge,\ t'=3Fk,\ 3\mid a'\).
These identities use the actual stock factors as moduli without
factoring them. They also imply the useful owner checks
\(\gcd(P,F)=\gcd(Q,G)=1\) on \(F\) and
\(\gcd(P,G)=\gcd(Q,F)=1\) on \(G\). A prime in the relevant owner
would otherwise divide both terms in that norm, even though its
minus axis is a unit at that prime because \(\gcd(A,S)=g\).

In the complete original positive \(R\) intervals, \(Q>13U\) on \(F\)
and \(P>U/26\) on \(G\). Also \(W<U/j\). Thus \(w\) is forced
by the least nonnegative residue of \(-DW\bmod 2FQ\) on \(F\)
or \(DW\bmod 2FP\) on \(G\). It must lie strictly between 0 and \(W\)
and satisfy the other displayed congruence. These two tests imply
the second square in the original positive domain. Indeed
\(w^2\equiv D^2W^2\equiv W^2-9(D^2-1)\pmod{PQ}\), and both
sides lie in \([0,W^2)\), shorter than \(PQ=W^2+9\). The replay
checks the second square explicitly as well.

For a surviving residue, the original normalized axes, if present,
are recovered without Gaussian division by
\[
 (a',b',d',t')=
 \bigl(\gcd(A',u),\ \gcd(A',v),\ \gcd(S',v),\ \gcd(S',u)\bigr).
\]
For example \(\gcd(A',v)=b'\gcd(a',d')=b'\).
Each normalized coordinate pair is coprime, by \(\gcd(A,S)=g\)
and the specified phase. The inverse rescaling and exact
\(F,G\) divisions then test \(ek=N\) and all original gates.

As a real control, the source point at \(\tau=3124\) has
\(d'=cFe,\ t'=Gk\), with normalization \(s=3^{3124}\) and \(c=g/s\)
in place of \(j,3\). Both identities above hold with \(2/c\)
in place of \(2/3\). The replay recovers its exact positive \(w\)
and all four normalized axes, and verifies literal \(ek=N\).
The reversed residue modulo \(2FQ\) exceeds \(W\) at that same
actual source point. The source has the correct fixed \(U\) and
lies outside the target zero-phase bridge.

## Uniform quotient inversion and native gaps

For either slot let \(L_{\rm big}=Q\) on \(F\) and \(P\) on \(G\).
The forced quotient is
\[
q=
 \begin{cases}
   (DW+w)/Q=2F\,ea' &F,\\
   (DW-w)/P=2F\,kb' &G .
 \end{cases}
\]
The two complementary integers \(q/(2F)\) and the other quotient
divided by \(2G\) multiply to \((A/g)N\).
Set \(f(R)=D\sqrt{\mathcal M-R^2}/(jL_{\rm big})\). Thus
\[
q\in 2F\mathbf Z,\qquad
0<q-f(R)<26/j\quad(F),\qquad
0<f(R)-q<26/j\quad(G).
\]
The direction also gives \(v_3(qL_{\rm big}-W)=2\). In fact
\(v_3(u),v_3(v)=(0,2)\) on \(F\) and \((2,0)\) on \(G\).
It follows that \(v_3(w-\sigma W)=2\), and \(27\mid D\).

Write \(r=R/U,\ s=\mathcal M/U^2\).
The actual entire closed \(R\) boxes satisfy
\(1/5<r<1/3,\ s>9/10,\ B/U>7/10\).
The function \(f\) decreases on \(F\) and increases on \(G\).
For \(F\) the magnitude of its derivative is
\[
\frac{D}{13jU}\frac{s+r}{\sqrt{s-r^2}(1+r)^2}.
\]
For \(G\) it is
\[
\frac{13D}{jU}\frac{s-r}{\sqrt{s-r^2}(1-r)^2}.
\]
Both are greater than \(1/(120j^2)\) on the original boxes.
Since \(26/j<1/120\), **a fixed \(q\) admits at most one \(R\) in
the original congruence class modulo \(j^2\)**. It can be extracted
by monotone exact square comparisons around \(f(R)=q\), or by
squaring the latter and solving a single quadratic before taking
the adjacent integer in the phase progression. The inequality and
the full residue and stock tests still apply to that integer.

For an exact exclusion, consider the refined native progression
\(R\equiv\sigma(U-j^2)\pmod{3j^2}\). This fixes the unit square
digit of both normalized radicands at 3. Take the midpoint of the
inclusive progression-index interval inside each reconstructed
original \(R\) box. Use index radii \(\lfloor F/4\rfloor\) on \(F\)
and \(\lfloor F/16\rfloor\) on \(G\). At the midpoint take the
two consecutive multiples \(q_0,q_1\) of \(2F\) around \(f\).
At **both actual endpoints**, the replay checks the exact squared
comparisons
\[
q_0+1\le f(R)<q_1-1.
\]
Monotonicity extends these two checks across the whole closed
interval. Its forced \(q\) would lie strictly between consecutive
multiples of \(2F\), which excludes every original point projecting
into that interval.

The two excluded intervals contain respectively more than
\(2^{7302}\) and \(2^{7300}\) integer phase addresses.
The receipt gives exact endpoint and count fingerprints.
Each interval also contains a nonempty subprogression
\(R\equiv2\bmod4,\ R\equiv U+13\bmod169\).
For this subprogression the two normalized radicands are
\(4\bmod32,\ 1\bmod3,\ 4\bmod13\). Both are actual local squares
at 2, 3, and 13. At 3 their signs can be chosen to have
\(v_3(w-\sigma W)=2\), because their squared difference has
valuation 2. These are phase and local-square controls, independent
of any claim that the first norm has an ordinary square at
one of the excluded addresses. The two gaps and the uniform
inversion lemma leave the rest of each zero-phase slot open.

## Offline replay

Materialize the four public pinned inputs in `sources.json` and run

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json | cmp - receipt.json

This uses only the Python standard library and no factor or
candidate enumeration.
