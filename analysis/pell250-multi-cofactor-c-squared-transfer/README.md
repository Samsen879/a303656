# Combine and split exact norm certificates across Pell-250 cofactors

Uses #925 and the fixed protected Pell family. The replay checks the small composition, a literal positive/negative pair, and the e=73 boundary. It does not by itself replay all 47 gates or add a new positive shift.

**The \(C^2\) certificates for Pell-250 shifts \(+2,+10,+26\) share one coefficient and can be combined or split exactly.** A certificate for a product of shifted cofactors is equivalent to certificates for every cofactor in that product. The protected \(+26\) witness therefore supplies its own certificate, but cannot replace the missing \(+2\) or \(+10\) certificate. At the actual protected index \(k=58\), \(+26\) has a positive witness and \(+2\) has an exact odd inert valuation, so a joint certificate is impossible there.

### Exact transfer

Write the original exponent as \(m=R+Mk\), the half-Pell point as \(Y_h+w\sqrt{250}=\beta^m\), and \(Z=2Y_hw\). Use the shared coefficient and its protected \(+1\) witness
\[
A=t+1=U^2+V^2,\qquad
U=20000w^4+280w^2,\quad V=10000w^4-360w^2-1.
\]
For \(s\in\{1,3,5\}\) let \(n_s=(A+s^2)/2\), the odd cofactor of the \(+2,+10,+26\) shift respectively. These cofactors are pairwise coprime. Their differences are \(4,8,12\), and \(t\equiv0\bmod12\) rules out a shared factor of \(3\). Also \(s\) is a unit modulo \(n_s\), and \(s^2\equiv-A\bmod n_s\).

For the product \(L\) of any subset of these cofactors, CRT supplies a root \(\rho^2\equiv-A\bmod L\) from the corresponding \(s\)'s. Lift it by one Newton step to \(r^2\equiv-A\bmod L^2\).

* **Combine.** Recover or take an integer Gaussian witness for each cofactor and multiply them to obtain \(u+iv\) of norm \(L\). Write
  \[
  X+irZ=(U+iV)(u+iv)/r\pmod{L^2}.
  \]
  Its norm is \(-L\bmod L^2\), so \(X^2-AZ^2\equiv-L\bmod L^2\).
* **Split.** Apply the #925 recovery to a certificate modulo \(L^2\) to obtain an integer Gaussian witness \(\gamma\) of norm \(L\). For each \(n_s\mid L\), \(\gcd_{\mathbb Z[i]}(\gamma,n_s)\) has norm \(n_s\). At a split prime it retains both orientations with their original exponents. At an inert prime it retains the Gaussian exponent \(v_p(n_s)/2\). Coprimality keeps every other prime out of the gcd.

Both directions use Euclid and modular arithmetic without factoring the cofactors. The \(+26\) branch is explicitly positive throughout the protected family:
\[
n_5=(15Z^2+2)^2+(5Z^2+3)^2.
\]
At \(k=58\), however,
\[
t+2\equiv12579\cdot14207\pmod{14207^2},
\qquad 14207\equiv3\bmod4.
\]
Thus any product certificate containing \(n_1\) fails at that index, even with the genuine \(n_5\) witness. The independently replayed original boundary gate at e=73 is \(2t+73\equiv4017\cdot4259\bmod4259^2\). No new positive shift is claimed.

### Inline replay

The small \(t=0\) example checks combination and recovery. It is outside the protected progression. The \(k=58\) check uses the literal protected exponent and never expands the large powers.

