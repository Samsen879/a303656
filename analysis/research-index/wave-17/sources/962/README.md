# A balanced primitive factor criterion for the native orientation exceptions

Uses #959. The exact exclusion applies to square-pair relations for the specified actual endpoint-norm family, not to existence of early norms or the general conjecture. No factorization of the huge early differences is claimed.

A primitive divisor test sharpens both #959 exception lists. It forces a **balanced, coprime factor pair** with a prescribed difference class, and it gives a cheap veto at a supplied shell without expanding the early remainders. The veto excludes **both** square pairs on an explicit family of at least \(2^{\lfloor C/4\rfloor}\) marked ordinary-height targets with a true endpoint norm. This family includes the native control \(\mu=762367325\), which passed #959’s character test for the first pair.

### Primitive divisor test

Use the original notation
\[
R_0=D\mu,\qquad R_i=R_0+\delta_i,\qquad
\delta_i=(H-h_i)/G,\qquad 0<R_0\le H/G.
\]
The six marks on \(R_0\) are \((16,2,0,73,0,0)\) modulo \((64,27,103,127,131,151)\).

If \(R_0R_i\) is square, put \(A=\gcd(R_0,\delta_i)\). The two coprime quotients \(R_0/A\) and \(R_i/A\) must be squares. Write them as \(t^2,s^2\), respectively. Setting \(u=s-t\), \(v=s+t\) gives
\[
\delta_i=Auv,\qquad R_0=A\left(\frac{v-u}{2}\right)^2.
\]
The native valuations give the following additional requirements.

| Pair | \(v_2(A)\) | \(L_i\) | Required difference |
|---|---:|---:|---|
| \(R_0,R_1\) | \(2\) | \(2Q\) | \(v-u\equiv2L_i\pmod{4L_i}\) |
| \(R_0,R_2\) | \(0\) | \(4Q\) | \(v-u\equiv2L_i\pmod{4L_i}\) |

Indeed, the \(2\)-valuations of the three remainders are \(4,2,0\). At every \(q\mid Q\), the early remainders are units, so \(q\nmid A\) and \(q\mid t\). Thus \(t/L_i\) is odd. In both cases \(s\) is odd and \(t\) even. Since \(\gcd(s,t)=1\), this makes \(u,v\) odd and coprime. Consequently each complete prime power of \(F=\delta_i/A\) goes to **one** of \(u,v\). In particular the whole \(3^3\) and \(127\) in \(F\) for pair 1, and the whole \(3^2\) for pair 2, each go to one factor. The six marks make \(A\) a unit at \(3\) and \(127\).

For a proposed \(A\), put \(T_A=\lfloor\sqrt{H/(GA)}\rfloor\). The exact real bounds on the smaller divisor are
\[
\sqrt{F+T_A^2}-T_A\ \le u\le\ \sqrt{F+L_i^2}-L_i.
\]
They follow from \(u=\sqrt{F+t^2}-t\), which decreases with \(t\). Both early shifts satisfy \(h_i<H/100\), so \(t^2/F\le H/(H-h_i)<100/99\). In particular,
\[
\frac25\sqrt F<u<\sqrt F.
\]
There is also a small residue menu: \(u^2\equiv F\pmod q\) at each \(q\mid Q\), since \(u\equiv v\pmod q\). That gives at most eight classes modulo \(Q\) for a fixed \(A\). At \(27\) and \(127\), the marked values of \(At^2\) and \(As^2\) each give at most two unit roots, hence at most four classes for \(u=s-t\) at each modulus.

The interface is exact if the factors are supplied: require \(Auv=\delta_i\), the coprimality and parity above, then check the reconstructed \(R_0\) against the marks and height. The identity reconstructs a square pair. For that pair to give actual Gaussian norms, \(A\) must itself be a sum of two squares, which then supplies coordinates for both via multiplication by \(t,s\). This test narrows the lists without enumerating them.

### Native exclusion that the character test misses

At a supplied shell it suffices to compute \(\delta_i\bmod R_0\) and \(A=\gcd(R_0,\delta_i\bmod R_0)\). A nonsquare \(R_0/A\) vetoes that pair without taking a square root of the early remainder. More generally, if \(v_p(R_0)\) is odd and \(p\nmid\delta_i\), the pair is impossible.

Take
\[
b_j=27611+93953000248056j,\qquad \mu_j=2^2+b_j^2.
\]
The step is a multiple of \(13716,8,Q,41^2\), so every \(\mu_j\) preserves the source marks, the \(\mu\equiv5\bmod8\) phase, and all three characters required by #959 for pair 1. However,
\[
\mu_j\equiv205\pmod{41^2},\qquad
(\delta_1,\delta_2)\equiv(8,40)\pmod{41}.
\]
Thus \(v_{41}(R_0)=1\) and both early remainders are units at \(41\). Neither pair product is square.

Every \(0\le j<2^{\lfloor C/4\rfloor}\) is in the original ordinary window. In fact \(GD<2^{108}\) and \(b_j<2^{\lfloor C/4\rfloor+48}\), giving \(GD\mu_j<2^{C/2+205}<2^C<H\). The targets are strictly increasing and their endpoint norms have explicit coordinates. The early remainders’ normhood remains open on this family. No whole ordinary-height square-pair class has been eliminated.

### Standalone replay

The two small controls use the same actual labels \((206,2,14)\) and have three true norms in the ordinary window. At \(n=274\) the first square pair is genuine with \((A,u,v)=(68,1,3)\). At \(n=403\) both are absent.

