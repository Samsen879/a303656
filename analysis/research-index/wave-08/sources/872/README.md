**A fixed rational expression in the Pell coordinates cannot supply the odd-core square root at infinitely many protected indices, even if the removed square divisor is allowed to vary.** The obstruction is a computable integer bound on the cores that any such expression can handle. For two explicit recipes, the original negative gates strengthen this to exclusion at every frozen index.

### A bound on the odd core from the norm algebra

Write \(N=t+2=2d^2w\), with \(w\) the odd core for a proposed form voucher. A fixed recipe \(r=A(Y,Z)/B(Y,Z)\), with denominator a unit modulo \(w\), would require \(A^2+B^2\equiv0\pmod w\). Since \(w\mid125N=Y^4+88Y^2+161\), evaluate the recipe in
\[
\mathcal A=\mathbb Z[1/250][Y,Z]/
 (Y^4+88Y^2+161,\ 250Z^2-Y^2+1).
\]
The rational algebra is a degree-eight field and does not contain \(i\). Indeed, put \(\alpha=-44+5\sqrt{71}\) in \(E=\mathbb Q(\sqrt{71})\). The field is \(E(\sqrt\alpha,\sqrt{(\alpha-1)/250})\). The two radicands have rational norms of square classes \(161\) and \(10\), respectively. These are independent, so no nontrivial product of the radicands can have square class \(-1\) in \(E\). The remaining possibility, that \(-1\) is a square in \(E\) itself, is excluded since \(E\) is real.

If \(B\) reduces to zero in this algebra, it cannot evaluate to a unit modulo \(w>1\). Otherwise \(A^2+B^2\ne0\) in the field. Take the determinant of multiplication by \(A^2+B^2\) in the eight-element basis \(Y^iZ^j\), \(0\le i<4,\ 0\le j<2\). Its numerator is a **fixed nonzero integer divisible by every admissible \(w\)**. To see divisibility, the adjugate identity writes the determinant as a multiple of \(A^2+B^2\) in the algebra. Then evaluate modulo \(w\), where the denominators \(2,5\) are units.

Even when \(d\) varies, each allowed \(w\) leaves the integral equation \(Y^4+88Y^2+161=250wd^2\). Its quartic is squarefree, so its smooth completion has genus one. Siegel’s theorem gives finitely many integral pairs for each fixed \(w\). This finiteness claim supplies no bound on the exceptional indices. [Siegel’s original integral-point theorem](https://link.springer.com/book/10.1007/978-88-7642-520-2)

### Exact controls on the frozen orbit

For \(r=Y\), direct elimination gives \(w\mid74\). The frozen residue \(Y\equiv1\bmod37\) leaves only \(w=1\). But the original \(t+41\) gate gives \(N/2\equiv122\bmod283\), a nonsquare, so \(N/2\ne d^2\).

For \(r=Y/35\), elimination gives \(w\mid1392986=2\cdot7\cdot29\cdot47\cdot73\). The root condition removes \(7,47\), and the frozen \(29\)-residue removes \(29\). Both possibilities \(w=1,73\) are square classes modulo \(283\), again contradicting \(N/2\equiv122\). Thus **neither recipe works for the full core at any protected index**, even with a freely chosen \(d\).

There is a matched partial success at the actual protected index \(k=23\). The recipe \(Y/35\) gives the root \(27\bmod73\), and \(v_{73}(N)=2\). The recipe itself fails modulo \(73^2\). Using the additional block information, Hensel lifting gives \(4553\bmod73^2\), and the exact identity
\[
4553+i=(55+48i)(47-41i)
\]
exhibits the Gaussian factor of norm \(73^2\). This recovers one block and leaves the remaining odd core unresolved.

The progression was unchanged. I reran the complete 47-negative verifier, and the replay checks the exact \(e=73\) residue at \(k=23\). No protected \(+2\) norm, GitHub writes, or additional workers were involved.


Run `python -I -S check.py`. The norm determinant bounds possible odd cores effectively for each fixed rational expression. The finiteness of the associated protected indices is separate and non-effective. The 73² Gaussian block is not a full representation.
