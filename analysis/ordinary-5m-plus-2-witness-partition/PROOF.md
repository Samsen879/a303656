# A complete witness partition for the ordinary inputs \(5^m+2\)

Fix \(m\ge1\) with \(m\equiv1\pmod6\) and let \(N_m=5^m+2\). This note partitions all literal A303656 witness labels at \(N_m\). The two outer \(5\)-exponent columns close exactly. An all-depth \(3\)-adic rule covers part of the interior and gives a short description of every even-exponent label it leaves. An exact square test completes the count. The only input from the sequence is its public definition. [Official OEIS source](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq)

A witness is \((a,b,c,d)\) with \(0\le a\le b\), \(c,d\ge0\), and
\[
a^2+b^2+3^c+5^d=N_m.
\]
Use the residual \(r_{c,d}=N_m-3^c-5^d\). It is odd, so every feasible exponent pair has \(r_{c,d}>0\). The power bound gives \(0\le d\le m\), with the exact restriction \(3^c<N_m-5^d\). Thus the exponent pairs used below are the original labels and every feasible pair is present.

## Outer columns and the parity veto

Since \(N_m\equiv3\pmod4\), odd \(c\) gives \(r_{c,d}\equiv3\pmod4\) for every \(d\), which is impossible for two squares. Even \(c\) gives \(r_{c,d}\equiv1\pmod4\).

For \(d=m\) the only feasible \(c\) is zero, and the residual is \(1\). The unique witness in this column is \((0,1,0,m)\).

For \(c\ge2\) even, put \(U=5^m+2-3^c\). The congruence \(m\equiv1\pmod6\) gives \(U\equiv7\pmod9\), since \(5\) has order six modulo \(9\). At \(d=0\), \(r_{c,0}\equiv6\pmod9\), so \(v_3(r_{c,0})=1\). If \(3\) divides a sum of two integer squares it divides both square coordinates, so this valuation is impossible. The same reasoning vetoes \(c\ge2\) even at \(d=m-1\), since \(m-1\equiv0\pmod6\).

Thus \(d=0\) has exactly the witnesses with \(c=0\) and \(a^2+b^2=5^m\). In \(\mathbb Z[i]\), the elements \(2+i\) and \(2-i\) are two nonassociate primes of norm \(5\). The Gaussian integers are Euclidean for the norm, by rounding the two coordinates of the quotient. Hence each \(a+ib\) of norm \(5^m\) is a unit times
\[
(2+i)^k(2-i)^{m-k},\qquad 0\le k\le m.
\]
Unit multiplication and conjugation give the sign and order symmetries of the square pair. The unique ordered nonnegative representative is obtained by taking absolute coordinates and sorting them. Conjugation pairs \(k\) with \(m-k\), with no fixed \(k\) since \(m\) is odd. There are exactly \((m+1)/2\) distinct canonical pairs in this column.

The two closed columns therefore give exactly \((m+3)/2\) witnesses. For \(m>1\) there is an additional explicit distinct witness in the interior column \(d=m-1\):
\[
(a,b,c,d)=\big(1,\,2\cdot5^{(m-1)/2},\,0,\,m-1\big).
\]
Indeed \(r_{0,m-1}=4\cdot5^{m-1}+1\). This gives the lower bound \((m+5)/2\) for \(m>1\). The identity supplies one pair at this shift. Any other square pairs at the same shift are included in the interior terminal calculation.

## The exact all-depth \(3\)-adic partition

If \(c=0\), then \(5^m+1\equiv0\pmod3\) since \(m\) is odd, so \(r_{0,d}\) is a unit at \(3\). If \(c\ge2\) is even and \(d\) is odd, then \(r_{c,d}\equiv1-(-1)\equiv2\pmod3\), again a unit. It remains to partition \(c\ge2\) even and \(d=2t\) even.

In this row
\[
r=U-25^t>0,\qquad U=5^m+2-3^c\equiv7\pmod9.
\]
For every \(h\ge1\) there is a unique label \(s_h\bmod3^{h-1}\) with
\[
25^{s_h}\equiv U\pmod{3^h},\qquad
3^h\mid r\ \Longleftrightarrow\ t\equiv s_h\pmod{3^{h-1}}.
\]
To prove this, start with \(s_1=0\) modulo \(1\). The binomial expansion gives \(25^{3^{h-1}}\equiv1+8\cdot3^h\pmod{3^{h+1}}\), since \(25=1+8\cdot3\). Thus each step splits a class into three and its lifted labels are
\[
s_{h+1}=s_h+\delta\,3^{h-1},\qquad
\delta\equiv 2\,\frac{U-25^{s_h}}{3^h}\pmod 3,\quad 0\le\delta<3.
\]
The denominator is exact by induction and the coefficient \(8\) is a unit modulo \(3\). The same powers give order \(3^{h-1}\) modulo \(3^h\), so the lift describes the entire set of integers in each class. In particular \(s_2=1\bmod3\), making \(d\equiv2\bmod6\) necessary.

As \(r>0\), its valuation is finite. The even-\(d\) pair survives the \(3\)-adic cover exactly when there is a \(j\ge1\) with
\[
t\equiv s_{2j}\pmod{3^{2j-1}},\qquad
t\not\equiv s_{2j+1}\pmod{3^{2j}}.
\]
That is the exact set with \(v_3(r)=2j\). In that case every square pair has \(3^j\mid a,b\): reduce modulo \(3\) and divide both coordinates by \(3\) repeatedly. This is a bijection with square pairs for \(r/3^{2j}\), followed by multiplying both coordinates by \(3^j\).

### Exact finite row counts

For fixed \(c\ge2\) even, the feasible \(t\)'s form a prefix \(0\le t<L\). With canonical labels \(0\le s_h<3^{h-1}\), set
\[
C_h=\max\!\left(0,1+\left\lfloor\frac{L-1-s_h}{3^{h-1}}\right\rfloor\right).
\]
The exact number surviving the \(3\)-adic cover is \(\sum_{j\ge1}(C_{2j}-C_{2j+1})\). One can stop this calculation after the first \(k\) pairs of terms with \(9^k\ge L\). All later terms concern the at most one label \(t<L\) in the class \(s_{2k+1}\bmod9^k\). If it exists, check its actual valuation exactly.

This also gives a finite error bound. Each \(C_h\) differs from \(L/3^{h-1}\) by less than one. The first \(k\) pairs of uniform terms sum to \(L(1-9^{-k})/4\). The omitted uniform mass is at most \(1/4\), and the omitted exact mass is at most one. The surviving number therefore differs from \(L/4\) by at most \(2k+1\). This is a count of candidate exponent labels in one finite row.

## Exactly what remains after the cover

Beyond the two solved outer columns, every feasible label still available for a witness satisfies \(1\le d<m\) and lies in exactly one of the following classes.

| Remaining class | Exact extra condition already imposed |
|---|---|
| \(c=0\) | \(v_3(r_{0,d})=0\) automatically |
| \(c\ge2\) even and \(d\) odd | \(v_3(r_{c,d})=0\) automatically |
| \(c\ge2\) even and \(d=2t\) | The even-valuation residue difference above, with forced scaling of the square coordinates |

Every feasible pair outside this list and outside the two solved shifts is vetoed by one of the two elementary obstructions. The list makes no general assertion that a surviving shift contributes a square pair. The unresolved arithmetic after this preliminary cover is the two-square condition on the indicated positive residual. An odd valuation at any other prime \(p\equiv3\pmod4\), necessarily \(p\ge7\), is precisely a further norm obstruction.

There are two ways to finish exactly at any specified member of the family. First, for the indicated residual \(R\), enumerate \(0\le u\le\lfloor\sqrt{R/2}\rfloor\). Keep \((u,v)\) exactly when \(v=\lfloor\sqrt{R-u^2}\rfloor\) satisfies \(v^2=R-u^2\). For the last class take \(R=r/3^{2j}\) and restore \((a,b)=(3^ju,3^jv)\). For the first two classes take \(R=r\) unchanged. This procedure produces every witness with the original labels and no repetitions.

Second, for a positive odd residual \(r\), write \(e_p=v_p(r)\). Its exact number of canonical square pairs is zero if one \(p\equiv3\pmod4\) has odd \(e_p\). Otherwise the number is
\[
C(r)=\frac{\displaystyle\prod_{p\equiv1\pmod4}(e_p+1)+\mathbf1_{r\text{ is a square}}}{2}.
\]
For completeness, an odd prime \(p\equiv3\pmod4\) is Gaussian prime because \(-1\) is a nonsquare modulo \(p\) and a nontrivial factorization of \(p\) would require a Gaussian factor of norm \(p\). For \(p\equiv1\pmod4\), pairing inverse residues modulo \(p\) gives \((p-1)!\equiv-1\pmod p\), and pairing both halves gives \(((p-1)/2)!^2\equiv-1\pmod p\). Thus \(p\) divides \((x+i)(x-i)\) for some \(x\), yet neither factor is divisible by \(p\) in \(\mathbb Z[i]\). Unique factorization gives two conjugate factors of norm \(p\). If those conjugates were associates, a coordinate would be zero or both coordinates would have equal absolute value. Their norm would be a square or twice a square, which an odd prime cannot be. An inert factor must occur equally in the number and its conjugate, whereas each pair of split factors permits \(e_p+1\) choices. Units remove the signs and rotations. Conjugation complements all these choices at once and fixes exactly one pattern if \(r\) is square and none otherwise. This yields the formula, including \(r=1\).

Summing \(C(r_{c,d})\) over the three surviving interior classes and adding \((m+3)/2\) is therefore a complete formula for the ordinary sequence term at \(N_m\). The preliminary cover identifies exactly which exponent labels can evade it. The terminal test adjudicates every one of them for a specified input. No claim here depends on a closed formula for the remaining interior factorizations as \(m\) varies.

## Exact finite controls

1. \(m=13\), \((c,d)=(2,8)\) has \(r=1220312493=27\cdot45196759\), with the second factor a unit at \(3\). This pair satisfies \(d\equiv2\pmod6\) and is rejected at valuation three.
2. \(m=7\), \((c,d)=(2,2)\) has \(r=78093=9(46^2+81^2)\). The actual canonical witness is \((138,243,2,2)\).
3. \(m=7\), \((c,d)=(2,1)\) survives the preliminary cover with \(r=78113=7\cdot11159\) and \(v_7(r)=1\). The terminal condition rejects this pair.
4. The direct four-label enumeration, partition enumeration, and exact Gaussian counts agree on \(2,23,72\) witnesses at \(m=1,7,13\), respectively. The verifier checks equality of the full witness sets for the first two methods and every selected finite \(3\)-adic row count.

The proof concerns the narrowly specified inputs \(5^m+2\), \(m\equiv1\pmod6\), in the ordinary sequence. It supplies their positive witness lower bound and an exact finite calculation of every term in the family. The congruence cover and its residual classes retain that same scope.

## Local replay

From the extracted directory run

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS

The optional command `python3 -B verify.py --m 7` runs the exact count on a specified exponent in the proved family. This implementation uses trial factorization for that count and makes no runtime claim for very large exponents.
