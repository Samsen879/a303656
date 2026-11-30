# Exact mixed-radix gate for the unique possible native center slope

Depends on the central candidate cap in #920. The modular indistinguishability argument concerns a numerator-residue-only procedure on unrestricted translates, not an impossibility of special-purpose digit extraction for the actual power expression. The block at the literal scale remains unevaluated. Run `python3 -I -S -B verify.py`.

The central test reduces to **one 18-digit mixed-radix block of \(\lfloor\sqrt2\,3^K(3^U-1)\rfloor\)** and, in one boundary class, a signed carry comparison. I did not recover the native block. I proved that the residue of \(3^K(3^U-1)\) modulo the block modulus cannot substitute for the square-root block, even with the one-sided correction bound.

### Exact central gate

Put
\[
h=5^{C/2},\quad D=24P,\quad
N=3^K(3^U-1),\quad J=5^{U+W}-5^U,\quad
E=3^C-3^{K+U}-5^U.
\]
The center of the absolute-slope interval from #920 is
\[
x=\frac{T}{2\sqrt\delta}
  =\frac{N-J}{2\sqrt{G(h^2+E)}}.
\]
Its leading approximation is \(x_0=\sqrt2 N/(Dh)\). Both corrections have the same sign, and the native inequalities give
\[
0<D(x_0-x)
<2\big((9/10)^C+5^{-C/4}\big)
<2^{\,2-C/10}.
\]
Here \(E>0\), \(4(U+W)<C\), and \(2(9/10)^{10}<1\).

Let \(z=\operatorname{isqrt}(2N^2)\). For any desired modulus \(m\), read
\[
a=\left\lfloor\frac{z\bmod(Dmh)}h\right\rfloor,\qquad
(q,b)=\operatorname{divmod}(a,D).
\]
Then \(q\equiv\lfloor x_0\rfloor\bmod m\) exactly. If \(b\ne0\), the leading center is at least \(1/D\) above its floor, so \(\lfloor x\rfloor\equiv q\bmod m\). If \(b=0\), either keep \(q\) or decrement it by one. Writing \(q_0=\lfloor x_0\rfloor\), the exact decrement test is
\[
(N-J)^2<4G(h^2+E)q_0^2.
\]
It suffices to keep \(q\) without that comparison whenever \((z\bmod h)/h\ge2^{2-C/10}\).

For the **first native veto**, use \(m=250\). The even slopes in the two critical classes are \(82,168\bmod250\). Also \(x\notin\mathbb Z\), since \(T\) is a \(5\)-adic unit and \(5\mid\delta\). The integer candidates in \(|s-x|<12\) are therefore \(\lfloor x\rfloor+j\) for \(-11\le j\le12\). The necessary and sufficient test for this interval to meet either **reduced even critical class** is
\[
\boxed{\lfloor x\rfloor\bmod250\in[70,93]\cup[156,179].}
\]
The intervals supply exactly 48 residues. A passing residue gives one offset \(j\). The same block rule applies with a larger \(m\) to check that offset against the full critical disk and the slope projections of the literal physical cells. The actual \(k\)-lift, quotient, marks, and height remain separate requirements.

### Why ordinary numerator CRT does not give the block

At \(m=250\), let \(\Lambda=250Dh\). Replacing \(N\) by \(N+t\Lambda\) preserves both \(N\bmod\Lambda\) and \(2N^2\bmod\Lambda\). Yet the leading center divided by \(250\) advances by \(t\sqrt2\bmod1\). The first 32 points of that rotation have maximum circular gap less than \(1/20\), as verified by rational enclosures below. Thus among these translates the leading center enters both a strict pass region, such as \((75,89)\bmod250\), and a strict veto region, such as \((1,25)\bmod250\). The native-size correction is too small to alter either verdict.

These translates are an arithmetic indistinguishability argument for the proposed modular substitution. They are not alternate native powers. The missing datum for the actual \(N\) is the mixed-radix block of its **archimedean square root**, with the boundary comparison if required. This does not rule out a special-purpose extraction for that actual \(N\).

### One exact comparison

The checker uses actual \(3,5\) labels of the same form at a smaller scale. It deliberately lands in the boundary class \(b=0\). Exact squaring gives no decrement, floor residue \(157\bmod250\), and the sole interval candidate at offset \(+11\). This certifies interval membership only.

