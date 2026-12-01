The Pell unit’s **fifth-power structure** gives a prime-coset exclusion that survives a change of anchor. It rules out the known ordinary row \(64523831\) on the entire Pell orbit. The same exact row certifies that the two reciprocal branches have independent fifth-power characters in a fixed number field.

### Prime-coset test

Let \(T_r\) be the norm-one group of order \(r-\chi\), with \(\chi=(250/r)\). Write the frozen phase set as \(C\langle G\rangle\), where \(C=\gamma^{2(E+Sb)}\), \(G=\gamma^{2SB}\), and \(D=\operatorname{ord}(G)\). Put \(c=(r-\chi)/D\). For \(q\mid c\) and \(h=(r-\chi)/q\), a torus root \(\alpha\) passes the projection precisely when
\[
\alpha^h=C^h.
\]
Taking \(q=c\) tests membership in the full frozen coset.

For fixed \(q\), this is a fixed-field Frobenius condition. Adjoin \(\mu_q\) and the \(q\)-th roots of \(\gamma\) and all four roots of \(F\) to the Pell field and the splitting field of \(F\). At a good prime, if \(\theta^q=\alpha\), the twisted character \(\sigma(\theta)/\theta^\chi\) is independent of the choice of \(\theta\), since \(r\equiv\chi\pmod q\). Its reduction is \(\alpha^h\). The analogous character of \(\gamma\), raised to \(2(E+Sb)\), supplies the target. This works for either Pell character once the period has been certified.

When \(q\) is odd and both reciprocal pairs lie in \(T_r\), one can test both branches together. For representatives \(\alpha,\beta\), write \(\operatorname{tr}(x)=(x+x^{-1})/2\) and set
\[
s=\operatorname{tr}((\alpha\beta)^h),\qquad
t=\operatorname{tr}((\alpha/\beta)^h),\qquad
z=\operatorname{tr}(C^{2h}).
\]
Some orientation passes exactly when
\[
z^2-2stz+s^2+t^2-1=0.
\]
The two roots of this equation in \(z\) are the traces of \(\alpha^{2h}\) and \(\beta^{2h}\). Trace equality determines a value up to inversion, and squaring is injective on \(\mu_q\). The two starting pair traces are the roots of \(X^2-24642X+7041\), so \(s,t\) can also be computed by trace powering in a quadratic algebra. On the known prime \(20278919\), this test excludes the entire subchart \(j\equiv0\pmod{457}\) and passes \(j\equiv97\pmod{457}\), which contains the exact valuation-one hit at \(j=53566\).

### Fifth-power exclusion and exact branch count

The identity
\[
\gamma=(19+6\sqrt{10})^5
\]
forces every \(\gamma^{2n}\) to be a fifth power in the norm-one group. At the known ordinary row \(r=64523831\), the only reciprocal pair in the split Pell group consists of \(36521107,15576775\). Their \((r-1)/5\)-th powers are \(43965463,49143264\), both different from one. Thus **no integer exponent anywhere on the Pell orbit can hit this row**.

Here is what this control proves about both branches. Let \(L_0\) split \(F\), and put \(M=L_0(\sqrt{10},\zeta_5,i)\). At the control prime the residue degree in \(M\) is two: one reciprocal pair splits, the other has degree two, and the Pell field and \(\zeta_5\) split. The nontrivial fifth-power character remains nontrivial in \(\mathbb F_{r^2}\), since raising it to \(r+1\equiv2\pmod5\) preserves nontriviality. One root is therefore not a fifth power in \(M\), and conjugation gives the same for the other branch. The independent inverse-pair flips show that if \(\alpha^a\beta^b\) were a fifth power in \(M\), then \(5\mid a,b\). Hence adjoining their fifth roots gives degree \(25\).

For each \(\chi=\pm1\), consider good rational primes with \(r\equiv3\pmod4\), \(5\mid r-\chi\), the specified Pell character, and both reciprocal pairs in the norm-one group. This is a nonempty fixed Frobenius class in \(M\). The split case fixes both pairs; the nonsplit case inverts both. Compatibility follows from the quadratic classes \(-11,3795,10,5\) of \(L_0(\sqrt{10},\zeta_5)\), whose span omits \(-1\). Of the 25 lifts, exactly nine have at least one trivial fifth character. Thus **\(16/25\) of the primes in each stated class are excluded on the whole Pell orbit**. Adjoining the square-coordinate tests preserves the fifth-power rank, since their extension degree is a power of two. This is a fixed-field prime density, with no assumed transfer to the sparse order progression. [Chebotarev density theorem, equation (1.1)](https://arxiv.org/pdf/2508.09480#page=1)


### Independent replay and scope

Run `python3 -B verify.py` for the ordinary row and split test. The quadratic classes in the reciprocal splitting field can be checked from the pair-discriminant product `(88^2+4400)*(90^2+4400)=151800000`, whose square-free part is 3795. The explicit prime has a single reciprocal-pair flip; conjugating by the pair swap gives the opposite flip. The conditional density assertion does not extrapolate to changing order filters.
