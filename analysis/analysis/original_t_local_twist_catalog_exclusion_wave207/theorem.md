**No degree-seven twist supported on the certified prime set**
\[
\{2,3,5,7,13,17,43,173,2447,8761,39929\}
\]
**can realize an ordinate with the required Kummer words.** Exact prime tests leave only \(\delta=173\), and a separate all-depth \(2\)-adic argument excludes it. Primes outside this set remain open. **The original genus-16 \(T\) remains UNKNOWN.**

### Finite prime tests with an all-depth criterion

For a prime to have odd valuation in the sextic norm factor \(R_h\), it must share that valuation parity with another norm factor. A denominator phase cannot do this, since the other two homogeneous factors are units. For an integral phase, the rational residue classes to test are exactly the roots of
\[
\gcd\!\bigl(R(k),(w-k)M(k),k^p-k\bigr)\pmod p,\qquad w=t^7.
\]
This obtains the candidate residues by polynomial gcd, without scanning \(k\) or factoring the large resultant.

A unit phase with a unique linear local root admits a sharper test when \(J(X-t)\) and exactly one other factor have simple roots \(r_1,r_2\) in that disk. Suppose all the other local factors have square unit ordinates. Write
\[
H(x)=U(x)(x-r_1)(x-r_2),\qquad d=v_p(r_1-r_2),
\]
where \(U\) is a unit with constant residue across the disk. Then a square ordinate with **odd** valuation on the linear \(J\)-factor exists exactly when **\(d\) is odd or the residue of \(U\) is square**. For odd \(d\), move closer to one root at an odd depth and choose the unit sign. For even \(d\), both valuations must be odd and equal at a depth below \(d\), where the normalized product has the square class of \(U\). A pairwise resultant bounds \(d\) by the Bézout identity evaluated at one root, so the required root-lifting computation is finite. [Hensel lifting over local fields](https://math.mit.edu/classes/18.785/2025/LectureNotes9.pdf)

On the literal curve, \(173\) is a genuine positive control for this lemma. The separation is \(d=1\), the unit is nonsquare, and \(k=20902\) gives an actual local ordinate with odd \(v_{173}(R)\).

The new exclusions are:

| Prime | Common residue \(k\bmod p\) | Exact outcome |
|---:|---:|---|
| \(13\) | \(1,12\) | Both disks fail |
| \(17\) | \(2\) | A non-linear factor has a nonsquare unit ordinate |
| \(2447\) | \(1042\) | A cubic factor has a nonsquare unit ordinate |
| \(8761\) | \(3864\) | Both cubic factors have nonsquare unit ordinates |
| \(39929\) | \(8895\) | The linear abscissa \(873\) gives a nonsquare ordinate |

The exceptional disk \(k\equiv1\bmod13\) needs more than reduction modulo \(13\). Here \(v_{13}(A)=2\). Away from \(v_{13}(k-1)=2\), normalization by the dominant term of \(G\) leaves fixed nonsquare characters on two quadratic factors. At the tie only \((k-1)/13^2\equiv3,9\bmod13\) pass all three quadratic factors. Both give valuation two for \(G\) and valuation one for \(J(X-t)\) on the linear factor, so its ordinate has odd valuation.

### Closing the catalog

After the earlier exclusions at \(7,43\) and the new prime tests, the only remaining support in the stated set is \(\{2,3,5,173\}\). The required character tuple \((-,+,+,-)\) at \(11,29,37,7\) leaves only \(\delta=173\).

In fact, the joint norm can never be square when the sextic factor has odd square class \(5\bmod8\). For an even denominator, the other homogeneous factors satisfy \(L_hM_h\equiv-(a-b)^2\equiv7\bmod8\). For integral \(k\), \(M(k)\equiv1\bmod8\), so class \(5\) for \(R(k)\) would require \(w-k\) also to have class \(5\). Writing \(s=v_2(w-k)\), this forces \(s\) even and \(k\equiv w-5\cdot2^s\bmod 2^{s+3}\). The exact residues give odd \(v_2(R)\) for \(s=0,2\), and normalized units \(7,3\bmod8\) for \(s=4,s\ge6\), respectively. Hence \(\delta=173\equiv5\bmod8\) fails at every depth. This closes the catalog in the **joint binomial chart**, without asserting that its genus-two twists individually lack rational points.

### Compact inline replay

Save the earlier joint-isolation replay as `rank7_theta_binomial_joint.py`. It supplies the literal polynomials and the exact resultant used here.

Run `python3 -B twist_prime_catalog.py`. Root exact controls passed; independent analytic/local proof audit pending. The result concerns the specified support catalog and joint binomial chart, not individual twist points in general.
