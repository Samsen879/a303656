**The all-four support remains open.** I found a persistent exponent class at period **120,960** for each of the two residual allocations. Each passes every square-residue test compatible with that period. I also computed the exact change in the maximal modulus when the period doubles. The resulting refinement removes both exhibited classes and reduces the test on each remaining class to a four-bit linear system. **Literal \(C\) remains UNKNOWN.**

### All assignments are included

Let \(p_i\) run through \(37,41,67362697,P\), where \(P\) is the large split prime, and put \(P_0=\prod p_i\). For a primitive bridge point write
\[
X=W-U=d_0A,\qquad Y=W+U=e_0B,\qquad
d_0e_0=3\cdot1627,\qquad AB=P_0 k.
\]
The factors \(X,Y\) are coprime, so the entire power \(p_i^{a_i+1}\) goes to one side. Exchanging \(X,Y\) reduces the residual allocations to \((d_0,e_0)=(1,4881),(3,1627)\).

Use the canonical coefficients \(d=37d_0,\ e=r/d\) and ratio
\[
t=\frac{P_0}{37^2}\frac AB.
\]
Modulo every modulus coprime to \(P_0\), the exact bridge equation implies
\[
F_d(t)=4nt-(dt-e)^2
 \equiv 4\left(\frac{P_0V}{37B}\right)^2.
\]
Every assignment of positive exponents maps into the signed residue image \(t=37^a41^{-b}67362697^{-c}P^{-f}\). Indeed, the actual powers enter \(A/B\) with signed exponents \(\pm(a_i+1)\), and the prefactor supplies only fixed shifts. This keeps both bridge norms and every split-prime assignment in scope. At the support primes themselves, the original square equation reduces to minus a nonzero square, which lifts because those primes split.

### Persistent classes and the next exact test

For \(M=120960\), set \(G_M=\gcd_i(p_i^M-1)\). The following are exact witnesses that \(F_d(t)=4v^2\bmod G_M\), with the required seed conditions at 2 and 7.

| \(d_0\) | Canonical \(d\) | Signed exponent residues \((a,b,c,f)\bmod M\) | Modulus rejecting every lift to \(2M\) |
|---:|---:|---|---:|
| 1 | 37 | \((75240,43587,36504,8064)\) | 26881 |
| 3 | 111 | \((12,76202,62053,83978)\) | 257 |

Every period-\(M\) test modulus divides \(G_M\). These witnesses therefore also prevent a cover at any period dividing \(M\) by the same method. They certify congruences, not bridge points.

The exact doubled-period modulus is
\[
\frac{G_{2M}}{G_M}
 =2\cdot257\cdot769\cdot23041\cdot26881\cdot241921.
\]
The dyadic component grows from 512 to 1024. At each of the five new odd primes, the four generators raised to \(M\) are signs. Thus the fresh exponent bits change \(t\) by just a sign. Testing \(F_d(t)\) and \(F_d(-t)\) gives either immediate rejection, a single linear equation over \(\mathbb F_2\), or no constraint. At 1024 the only extra multiplier is 513, and \(F_d(513t)\equiv F_d(t)\bmod1024\).

This gives a **finite exact next test for every period-\(M\) fibre** using at most eleven square-residue evaluations and a four-bit solve, with no enumeration of its sixteen children. For the two rows above, the indicated prime makes both signs nonsquare. To find the original witnesses I used a depth-first two-by-two mask join, with 12,291,788 and 13,198,736 left-pair tests respectively. A complete streamed run over the other fibres is still outstanding.



Run `python3 verify.py`. Earlier resolved three-prime sectors are in #2161 and #2162. No height enlargement or four-prime exhaustion was performed.
