**An infinite unequal-norm additive family is excluded on literal \(C\).** For two specific literal anchors \(z,u\), no integer combination
\[
(z+\sqrt C)+t(u+\sqrt C)
\]
has negative square norm when every prime divisor of \(1+t\) belongs to \(\{2,3,5\}\). The proof uses exact valuations at \(2,3\), followed by a nontrivial congruence at \(53\) and four short periodic checks. A positive control satisfies the same valuation hypotheses and produces actual two-square coordinates. **Literal \(C\) remains UNKNOWN.**

### The valuation restrictions

Write \(V=1+t\), \(\delta=z-u\), and \(M=C-u^2\). The square required for a negative-square norm is
\[
B^2=F(V)=C V^2-(uV+\delta)^2
       =M V^2-2u\delta V-\delta^2.
\]
The case \(V=0\) has positive norm, since \(\delta\ne0\).

Take the literal \(z=2370\) ternary witness as the starting vertex. For \(z\), use the third coordinate after the normals \((1,-1,1),(1,1,1)\), in that order. For \(u\), use the third coordinate after \((1,-1,-1),(1,-1,1)\). Both paths are integral. The exact input data are
\[
z\equiv u\equiv6\bmod12,\qquad
v_2(\delta)=v_3(\delta)=2,\qquad v_{53}(M)=v_{53}(\delta)=1.
\]

- **At \(2\)**, more generally put \(e=v_2(\delta)\ge2\) and assume \(u\equiv2\bmod4\), \(C\equiv1\bmod8\). If \(v_2(V)\le e-2\), then \(F(V)/V^2\equiv5\bmod8\). If \(v_2(V)>e\), then \(F(V)/\delta^2\equiv3\) or \(7\bmod8\). Neither is a square, so \(v_2(V)\in\{e-1,e\}\).
- **At \(3\)**, put \(f=v_3(\delta)\ge1\), with \(u\equiv0\bmod3\) and \(C\equiv2\bmod3\). If \(v_3(V)<f\), then \(F(V)/V^2\equiv2\bmod3\). If \(v_3(V)>f\), then \(F(V)/\delta^2\equiv-1\bmod3\). Thus \(v_3(V)=f\).
- **At \(53\)**, \(V\) is a unit in the stated family. Dividing \(F\) by \(53\) and reducing gives
  \[
  F(V)/53\equiv V\bigl((M/53)V-2u(\delta/53)\bigr)\pmod{53}.
  \]
  Unless the parenthesis vanishes, \(v_{53}(F)=1\), excluding a square. The literal residues \((u,\delta/53,M/53)\equiv(34,11,23)\bmod53\) therefore force \(V\equiv21\bmod53\).

The first two restrictions give \(V=b5^k\) with \(b\in\{-18,18,-36,36\}\) and \(k\ge0\). Since \(5\) has order \(52\) modulo \(53\), the third restriction puts \(k\) into one class modulo \(52\) for each \(b\). Write \(k=k_0+52j\). The final checks exclude every \(j\):

| \(b\) | \(k_0\) | Necessary square-residue conditions |
|---:|---:|---|
| \(-18\) | 6 | Mod \(31\) requires \(j\equiv1,2\bmod3\); mod \(157\) requires \(j\equiv0\bmod3\) |
| \(18\) | 32 | Mod \(7\) requires \(j\equiv0\bmod3\); mod \(157\) requires \(j\equiv1\bmod3\) |
| \(-36\) | 27 | Mod \(7\) requires \(j\equiv1\bmod3\); mod \(31\) requires \(j\equiv0\bmod3\) |
| \(36\) | 1 | Mod \(256\) excludes all 16 classes of \(j\) |

This covers arbitrarily large exponents of \(5\). The prime \(53\) belongs to the anchor data and is coprime to \(C\); its odd valuation here is an obstruction to the **candidate square \(F(V)\)**, not an odd inert valuation of the target.

### Positive control with the same valuation hypotheses

Take \(D=28667153,\ z=1914,\ u=6\). These are genuine anchors:
\[
D-z^2=1309^2+4826^2,\qquad D-u^2=694^2+5309^2.
\]
They have the same four input valuations as the literal pair. The \(53\)-condition now permits \(V=18\), and \(t=17\) gives
\[
(1914+\sqrt D)+17(6+\sqrt D)=2016+18\sqrt D,\qquad
N(2016+18\sqrt D)=-96354^2.
\]
The denominator is coprime to \(D\). The recovered root of \(-1\) is \(18684793\bmod D\), and the actual primitive coordinates are \((112,5353)\).

### Standalone replay

Run `python3 -I -S -B verify.py`.

The replay excluded all four branches and printed `positive 28667153 18 2016 96354 18684793`. Other prime support for \(1+t\), other anchor pairs, and the ordinary two-square verdict for \(C\) remain open.