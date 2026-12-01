# A sharp depth-six 7-adic support and a global trace-norm obstruction

**At 7, the rational and cubic branches are compatible with the full \(H_-\) ordinate condition.** The sharp universal requirement for integral monic degree-16 supports is \(v_7S(t)\ge6\). I constructed a full \(\mathbb Q_7\) support attaining 6, then combined it with the previously verified conditions at \(2,3,11\) and over \(\mathbb R\). A separate global trace norm excludes an entire infinite subfamily of that construction. **Literal \(C\) and global \(T\) remain UNKNOWN.**

### Sharp 7-adic requirement

Write \(z=X-t\), \(g(z)=G(t+z)\), and \(m=v_7S(t)\). The cubic factor of \(J\) has a root \(\rho\) of depth \(8/3\) with \(\rho^3/7^8\equiv1\) in its residue field. Thus \(\rho\) is square in the cubic field, while \(-F_0/7^{18}\equiv6\bmod7\) is nonsquare. The branch condition requires \(S(t+\rho)/S(t)\) to be nonsquare with even valuation in that field.

For \(m\le5\), only the constant and linear terms of \(S(t+\rho)\) can dominate. In the integer normalization their valuations are \(3m\) and \(8+3v_7S'(t)\). If the constant dominates, the ratio is a principal unit and fails. If the linear term dominates, the only cases with even valuation difference are
\[
(m,v_7S'(t))=(4,0),\quad (5,1).
\]
In both cases \(S(t+7^4w)/7^m\bmod7\) is linear with nonzero constant and linear coefficients. Hensel therefore gives a rational support root of depth 4. At that root,
\[
H_-(t+z)\sim -G(t)J'(0)z^2
\]
in square class. Its valuation is even and its unit is \(-2\cdot2\equiv3\bmod7\), a nonsquare. This contradiction excludes all \(m<6\), independently of the other coefficient residues.

### A full \(\mathbb Q_7\) support at depth 6

Use the following polynomial in \(z\):
\[
E(z)=z^2+7^3z+3\cdot7^6,\qquad S_7(t+z)=E(z)A(z),
\]
where \(A\) has ascending coefficients
```text
[2,0,3,4,4,0,0,0,5,4,3,4,3,3,1].
```

The two roots of \(E\) have depth 3 and lie in the unramified quadratic, since \(w^2+w+3\) is irreducible modulo 7. Their ordinate square class is again the constant nonsquare \(3\) times a square. In the quadratic residue extension that constant becomes square.

At the rational \(G\)-root of depth 2 and at the cubic \(J\)-root of depth \(8/3\), the class of \(E(z)/E(0)\) is \(z^2/3\), a nonsquare of even valuation. Both required branch classes are therefore attained. At the rational \(J\)-root of depth 8, the ratio is a principal unit and the branch multiplier is square. Away from \(z=0\bmod7\), the remaining five branch tests reduce to squareness of \(zA(z)/A(0)\). The three factors of \(A\bmod7\), of degrees \(3,5,6\), all pass the ordinate test. The replay checks these eight finite-field evaluations.

Every monic support congruent to \(S_7\) coefficientwise modulo \(7^7\) has the same exact passes. The near ordinate block is controlled by the reduction of \(S(t+7^3w)/7^6\), and the outer blocks by the squarefree reduction of \(A\). Each branch evaluation and \(S(t)\) has valuation at most 6, so the perturbation changes the ratios only by principal units. I also independently checked the CRT representative below by the resultant method. Its support degrees at 7 are \((2,3,5,6)\), and each appears twice after adjoining the ordinate square root. Each \(G\)- and \(J\)-branch degree likewise doubles in multiplicity.

### A global trace norm and matched controls

Let \(B\) be the rational point at infinity of the monic odd-degree model, and let
\[
u=-F_0/(X-t),\qquad \operatorname{div}(u)=I_++I_--2B.
\]
Here \(I_+\) and \(I_-\) are conjugate over \(\mathbb Q(i)\). If a rational support divisor \(D\) of degree \(r\) represents a **trace class** \(E+\bar E\) after subtracting \(rB\), then
\[
\frac{F_0^r}{S(t)}=u(D)\ \in\
N_{\mathbb Q(i)/\mathbb Q}\bigl(\mathbb Q(i)^\times\bigr).
\]
To see this, move the representative \(E\) away from \(B,I_\pm\) and use a rational function with divisor \(D-rB-E-\bar E\). Tame-symbol reciprocity with \(u\) changes the evaluation by a norm from the conjugate pair \(I_\pm\) and a rational square from \(B\). In the monic odd model the parameter \(u^{16}/Y\) gives regularized value \(u(B)=1\). The evaluation on \(E+\bar E\) is itself a norm. In degree 16, this proves the necessary global condition **\(S(t)\) is a Gaussian norm**. The implication applies to actual rational trace classes, including those produced by the original construction.

Use \(M=528\cdot7^7=434830704\), and let \(W\) be the monic coefficientwise CRT representative of the previous \(U\bmod528\) and \(S_7\bmod7^7\), with lower coefficients in \([0,M)\). Then:

- **Global negative family.** Every \(W+71312235456+361ML\), for sufficiently large nonnegative integers \(L\), passes at \(2,3,7,11\) and over \(\mathbb R\). Its value at \(t\) is \(19\bmod361\), so it cannot be a rational trace support.
- **Matched norm-positive family.** Put \(a=346712289+ML\) and \(b=114473506\). Every \(W+a^2+b^2-W(t)\), for sufficiently large \(L\), passes at the same places and has \(S(t)=a^2+b^2\). This certifies the scalar norm condition only.

Both real assertions follow because adding a sufficiently large positive constant makes a monic even-degree polynomial positive on the real line. The unique real branch lies below \(t\), where its target is then positive. The scalar obstruction concerns the support value \(S(t)\). In degree 16 the factor \(F_0^{16}\) is already a square, so this test makes no inference about the literal \(C\).


### Independent exact replay

Run `python3 -I -B verify.py` with SymPy for the finite field factorizations, literal angular data, necessary depth cases and coefficient CRT checks. The simultaneous 2,3,11 compatibility refers to the explicitly supplied (U\bmod528) from the accompanying inherited H₋ local analysis; neither that nor the matched Gaussian norm control proves global trace membership. The genuine 7-adic support itself uses the explicit quadratic and three outer factors proved above and needs no such prior compatibility. No claim about the literal 832-bit C.
