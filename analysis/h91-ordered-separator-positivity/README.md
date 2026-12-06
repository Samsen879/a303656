# Ordered CRT separator-load criterion and actual lopsided nonneighbor counterexample

A **maximum conditional load below one at every step of a CRT variable ordering** guarantees positive survival. The criterion applies both to hard forbidden cylinders and to the fractional pass weights obtained by integrating valuation tails. On the frozen \(37/37^2\) component, it gives the certified density lower bound
\[
\frac{18047683578252156283}{18291965764363699008}>0.98664.
\]
The same native component shows why disjoint obstruction cylinders cannot be treated as nonneighbors in a lopsided Lovász local lemma argument. [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Ordered separator-load criterion

Let \(x_1,\ldots,x_n\) be the independent, uniform prime-power CRT variables of a finite panel, after integrating its independent valuation tails. Let \(f_i\in[0,1]\) be its passing factors. Assign each factor to the **last** variable in its scope, in a chosen ordering. For the factors \(I_j\) assigned to \(x_j\), define
\[
\lambda_j=\max_{x_{<j}}\ \mathbb E_{x_j}
                 \sum_{i\in I_j}\bigl(1-f_i(x_{<j},x_j)\bigr).
\]
If every \(\lambda_j<1\), then
\[
\boxed{\displaystyle \mathbb E\prod_i f_i\ \ge\ \prod_j(1-\lambda_j)>0.}
\]

Indeed, \(1-\prod_{i\in I_j}f_i\le\sum_{i\in I_j}(1-f_i)\). Integrate from the last variable to the first. At each step, factors assigned earlier are constant in the variable being integrated, and the conditional average of the current product is at least \(1-\lambda_j\). The criterion needs no independence assumption among factors sharing a variable.

For hard forbidden cylinders, it is also constructive. Once the earlier variables are fixed, mark the forbidden slices in \(x_j\) and choose any uncovered residue. A cylinder fixing \(d\) digits of a prime-power variable of base \(\ell\) contributes \(\ell^{-d}\) to the load if its earlier conditions match. When those conditions are prefixes on one separator, the maximum can be computed by adding the slice weights in a sparse trie and finding its largest inherited sum. Maximizing over several interacting earlier variables can still be expensive.

## Native shared-depth test

Use variable order \(k\bmod37^2,\ k\bmod149,\ k\bmod191\). The three actual periods are \(37\cdot149,\ 37^2,\ 37\cdot191\), for primes \(11027,30119,42403\) respectively. In order of the variables, the exact maximum loads are
\[
\lambda_1=\frac{2\cdot30119}{1369\cdot30120},\qquad
\lambda_2=\frac{11027}{149\cdot11028},\qquad
\lambda_3=\frac{42403}{191\cdot42404}.
\]
The first factor has two depth-two prefixes. Each other factor has two root addresses with **different** first digits modulo \(37\), so at most one of its private slices is active for any fixed separator value. The factor loss on an active root address for prime \(p\) is \(p/(p+1)\). These facts give the three maxima and the bound above.

The stronger test that avoids every determinant-root address also succeeds. Its loads are \(2/1369,1/149,1/191\), so the construction gives explicit congruence classes passing the three tests without valuation lifting.

**Where the LLL shortcut fails.** The actual odd-valuation events \(B_{11027}\) and \(B_{30119}\) are disjoint. Their first separator digits are \(\{19,32\}\) and \(\{17,34\}\). Both have positive density, and consequently
\[
\Pr(B_{11027}\mid \overline{B_{30119}})
=\frac{\Pr(B_{11027})}{1-\Pr(B_{30119})}
>\Pr(B_{11027}).
\]
This violates the nonneighbor condition required by a lopsided LLL argument that drops the edge because the events are disjoint. The ordinary LLL with a valid dependency graph is unaffected. As a sharp abstract control, the \(\ell^a\) singleton cylinders modulo \(\ell^a\) each have density \(\ell^{-a}\) and are pairwise disjoint, yet cover the whole space. Their load is exactly one.

## Replay

I replayed the three frozen orbits, nonzero carries, separator loads, and conditional inequality. Run from the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run `python3 -I -B verify.py` from this directory.
