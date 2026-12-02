# Critical-disk depth and ordinary-height uniqueness

Depends on [#900](https://github.com/Samsen879/a303656/pull/900) for the two critical disks and on the exact native normalization used there. `python3 -I -S -B verify.py` independently checks the small exact certificates. The fixed-height uniqueness is per absolute slope, not global existence, exclusion, or uniqueness.

**Both native critical disks force exact pole depth \(m=2\).** Every other positive depth is excluded in both disks, for all six cofactors. At depth two, neither disk is empty under the six literal marks and full quotient cancellation alone. Each disk and cofactor has an exact integer construction at unrestricted height. At ordinary height, a stronger joint restriction holds: **for a fixed \(|s|\), at most one marked target survives across both signs and all six cofactors.**

### Exact depth and ordinary-height uniqueness

The two simple \(5\)-adic zeros of the quadratic coefficient \(c_2(s)\) reduce to \(82,43\bmod125\). Both satisfy
\[
1+s^2\equiv100\pmod{125}.
\]
Thus every slope in either critical disk has \(v_5(1+s^2)=2\). The exact pole cancellation requires \(m=v_5(1+s^2)\), so this excludes every other positive depth. The conclusion already holds for the disks modulo \(125\).

For a fixed slope magnitude \(u=|s|\), write \(s=\sigma u\), take \(p=rg>0\), and set \(A=1+u^2\), \(B=A/5^m\), \(c=(T-A)/2\). The full cancellation condition is
\[
F(k)\equiv4r\sigma c u B^{-1}5^{\nu-m}\pmod g,
\qquad
F(k)=\delta+Tk+A k(k-1).
\]
Its derivative is a unit modulo \(5\). All twelve signed cofactor choices have the same \(k\bmod 5^{\nu-m}\). Two distinct lifts are therefore separated by at least \(g/5^m\). The ordinary bound \(|k|<16R^2/T\) places both in an interval shorter than \(g/25\) when \(m=2\). Hence simultaneous ordinary solutions must have the **same** \(k\) and the same signed cofactor \(r\sigma\bmod25\).

The only repeated signed cofactor classes are \((46,+),(104,-)\) and their simultaneous negatives. The original zero mark at \(103\) resolves both collisions. It requires \(q=p\) and \(X+k=0\bmod103\), which give the slope sets
\[
\mathcal S_{46}=\{27,76\},\qquad
\mathcal S_{104}=\{2,4,99,101\}.
\]
They are disjoint after reflection. Thus neither repeated class can give two marked solutions at the same \(|s|\).

The same argument gives uniqueness for any \(m\ge2\) with \(5^m\le (T/g)/156800\). This ensures \(32R^2/T<g/5^m\). For \(m\ge3\) the twelve signed cofactors are already distinct modulo \(125\).

### Exact limit of the local obstruction

For each cofactor, the replay supplies a simultaneous non-\(5\) cell \((s,k)\) satisfying all six native reads and any extra divisor of \(r\). To construct an integer target in either critical disk, join its slope residue with the desired critical center modulo the disk modulus by CRT. This fixes \(s\) and gives \(m=2\). Next lift the full cancellation congruence above to obtain \(k\bmod g\), and join it with the **same** non-\(5\) cell for \(k\).

The resulting \(F\) gives the actual \(q=F/p\), with \(q/2=E/25\), \(5\nmid E\), and \(BE\equiv2cs\bmod25\). Thus all three normalized norms are integral. The depth-two Gaussian rotation gives integer coordinates, and scaling restores the original labels. Adding any common period to \(k\) preserves these conditions and gives unbounded targets. This proves physical nonemptiness at unrestricted height for both disks and every cofactor. It leaves ordinary-height existence in either disk open.

