**At the literal index \(b=0\), the unknown part of \(W\) contains a prime of odd valuation in a specified oriented quadratic class.** This follows from an exact reciprocity identity using only the already removed blocks. It gives information at \(b=0\), where \(69911\nmid W\). The class admits Gaussian split primes, so the raw \(+2\) norm status at \(b=0\) remains open.

### The oriented reciprocity identity

Keep the certified progression \(k=K+Lb\), and write
\[
N=t+2=DW,\qquad D=2(73\cdot1319)^2 C,\qquad
a=\frac{Y^2+44}{5}.
\]
The Pell equation gives \(5DW=a^2-71\). Here \(a\) is odd, \(\gcd(a,5D)=1\), \(71\nmid W\), and \(W\equiv1\bmod4\). In particular, \(\gcd(a,W)=1\).

Every prime \(q\mid W\) splits in \(\mathbb Q(\sqrt{71})\). Give it the orientation \(\sqrt{71}\mapsto-a\bmod q\), and define its oriented sign as \(\left(\frac{-a}{q}\right)\). Jacobi reciprocity gives
\[
\begin{aligned}
\prod_{q\mid W}\left(\frac{-a}{q}\right)^{v_q(W)}
&=\left(\frac{-a}{W}\right)
=\left(\frac{W}{a}\right)\\
&=\left(\frac{-71}{a}\right)\left(\frac{5D}{a}\right)
=\left(\frac{a}{71}\right)\left(\frac{2}{a}\right)
  \left(\frac{a}{5}\right)\prod_{p\mid C}\left(\frac{a}{p}\right)
=-1.
\end{aligned}
\]
The third equality uses \(5DW\equiv-71\bmod a\). The last evaluation is periodic on the entire certified progression. The replay gives
\[
a\bmod(8,5,71,7342297,4909,140015737)
=(1,4,9,7044554,1562,63073538).
\]
Thus **an odd number of primes in the squarefree kernel of \(W\)** have oriented sign \(-1\), including at \(b=0\). None is a previously removed prime.

This also refines the companion relation. Track the three signs
\[
\left(\frac{-1}{q}\right),\qquad
\left(\frac{-a}{q}\right),\qquad
\left(\frac{q}{4259}\right)
\]
over the odd-valuation prime support. Their products for \(W\) are \((+,-,-)\), with the last sign coming from the unchanged \(e=73\) gate. On both previously found odd-\(69911\) phases, \(69911\) has profile \((-,-,+)\). After removing its full power, the unknown complement therefore has profile \((-,+,-)\). In particular, the complement contains an odd number of odd-valuation inert primes and an odd number of odd-valuation primes in the negative \(4259\)-character class. These two requirements need not be supplied by the same prime.

**Exact limit of this test.** Two already removed split primes on the literal orbit, \(4909\) and \(7342297\), have profiles \((+,-,+)\) and \((+,+,-)\). Together they reproduce \((+,-,-)\) using only split primes. They are controls for the character test, not proposed factors of \(W\). The three aggregate signs alone therefore cannot force an inert companion at \(b=0\).

### Standalone replay


Run `python -I -S check.py`. The aggregate signs force extra odd prime support in the stated oriented class but do not discriminate Gaussian norm at the literal index: actual split controls realize the full sign pattern. No new prime search is needed for the identity.
