**The literal first frozen index \(k=0\) is ruled out for \(+10\), independently of the affine-cover chart.** At that index,
\[
t+10\equiv169568\cdot302851\pmod{302851^2},
\]
where \(302851\) is prime and \(3\bmod4\). Thus \(v_{302851}(t+10)=1\), which rules out a two-square norm. I did not obtain a protected \(+2\) witness. For both offsets, the moving cover now has an exact genus-one formulation and a finite local criterion.

### The moving cover is a specific genus-one descent

For the actual Pell trace \(Y\), set
\[
S=Y^2+44,\qquad \delta=81-5h,\qquad P=S^2-25\delta=125(t+h).
\]
The moving affine cover is equivalent to a rational point with \(a\ne0\) on
\[
C_{h,Y}:\quad j^2=-a^4+4Sa^2-100\delta
              =4P-(a^2-2S)^2.
\]
The four roots are simple because \(\delta P\ne0\), so its smooth completion has genus one. The map
\[
(X,V)=(-a^2,aj)
\]
lands on \(E_{h,Y}:V^2=X(X^2+4SX+100\delta)\). Conversely, an \(E_{h,Y}(\mathbb Q)\) point with \(X\) a nonzero negative square recovers \(a\) and \(j=V/a\). This is the exact \(-1\) square-class condition in the \(2\)-isogeny descent. It leaves a rational-point problem at each specialization.

A rational point produces the Gaussian coordinates \((S-a^2/2,j/2)\) for \(P\). Dividing by \(10+5i\) and applying Gaussian denominator descent gives integer coordinates for \(t+h\).

### Exact finite local criterion on the frozen orbit

For \(h=2,10\), the only places that can obstruct this chart are **primes \(p\equiv3\bmod4\) dividing \(P\)**. At each such prime the necessary and sufficient test is
\[
v_p(P)\ \text{even},\qquad 2S\ \text{a square modulo }p.
\]

Indeed, \(p\ne\delta\) at any such divisor on this orbit. The equation \(j^2+(a^2-2S)^2=4P\) then forces even valuation and \(a^2\equiv2S\bmod p\). Conversely, if both tests pass, represent \(4P\) as a local Gaussian norm. Both coordinates have positive valuation, so one can use one coordinate as \(a^2-2S\) and lift the unit square \(2S\).

The real and dyadic places pass. At odd split primes, the points at infinity of the quartic are smooth and give local points with finite nonzero \(a\) nearby. The remaining potentially bad inert primes are \(71\) for \(+2\) and \(31\) for \(+10\). Here the frozen trace is \(1\bmod p\), and the replay gives nonzero square controls that lift. At every other inert prime outside \(P\), the quartic has good reduction and its genus-one reduction has a point by the Hasse bound. [Hasse’s original genus-one bound](https://geodesic.mathdoc.fr/item/JRAM_1936__175_149968/)

The second test is a genuine extra restriction. At the off-progression traces \(Y=20001\) for \(+2\) and \(Y=9601\) for \(+10\), the replay verifies actual two-square representations of \(P\) and exact valuation two at \(11\). Yet \(2S\) is a nonsquare modulo \(11\) in both cases, so the moving chart fails. Conversely, passing every local test would still leave the global genus-one problem.

Only the literal index \(k=0\) was used for witness discovery, with a bounded prime filter based on the quartic roots and the Pell relation. The original progression was unchanged, and I reran its complete 47-negative verifier. The replay below checks the exact \(e=73\) residue and the new controls. No GitHub writes were made.


Run `python -I -S check.py`. In the frozen family, the full 47-negative verifier is inherited from [#847](https://github.com/Samsen879/a303656/pull/847); this standalone check includes e=73. Good-reduction points at an inert prime cannot lie at infinity, and a smooth finite point allows nonzero a in its p-adic neighborhood. The chart-specific local criterion is separate from the unconditional raw +10 veto at k=0.
