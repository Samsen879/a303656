The single Gaussian ideal extracted from the native square terms and the two signed anchors has **norm \(1\)** on literal \(C\). I also proved that the checked norm and unit conditions leave its split support freely selectable. They therefore supply no lower bound on the extracted norm. **Literal \(C\) remains UNKNOWN.**

### The extraction and its required norm

Put \(\alpha=3^{270}+i5^{135}\). The original numerator has the two exact forms
\[
\begin{aligned}
441\cdot39929\,C
 &=N(\alpha)-(3^{113}+5^{200}-7986363)\\
 &=3^{113}(3^{427}-1)
 +(5^{135}-5^{100})(5^{135}+5^{100})+7986363.
\end{aligned}
\]
In particular \(N(\alpha)\) is a unit modulo \(C\). From the actual signed anchors, form \(q_+=(a+bi)/(4+4i)\) and \(q_-=(x+iy)/746\) modulo \(C\). Their norms are \(4881\) and \(-4881\). [Signed anchor source](https://github.com/Samsen879/a303656/pull/2275)

In \((\mathbb Z/C)[i]\) put
\[
\eta=q_-/q_+,\qquad \rho=\eta\bar\alpha/\alpha=r+si,\qquad
\gamma=\alpha+\eta\bar\alpha.
\]
Then \(N(\rho)=-1\) and \(N(\gamma)\equiv2rN(\alpha)\pmod C\). The one selected ideal is \(I=(C,\gamma)\subset\mathbb Z[i]\). Its exact norm is
\[
N(I)=\gcd(C,r).
\]
At an inert prime, \(1+\rho\) is a unit because \(N(\rho)=-1\). At a split prime, the two components of \(\rho\) have the form \((u,-u^{-1})\). The components \(1+u\) and \(1-u^{-1}\) of \(1+\rho\) cannot both vanish modulo an odd prime. Thus only one Gaussian orientation contributes, and its truncated depth is exactly the depth of the rational gcd.

Saturating \(I\) gives a primitive Gaussian generator \(g\) of norm
\[
S=\gcd\!\left(C,N(I)^{\operatorname{bitlength}(C)}\right).
\]
Decoding by a rational integer scale succeeds exactly when \(C/S=H^2\), in which case the output is \(Hg\). Thus the required norm is **\(C/H^2\)**. A primitive output, or a scale supported only on the verified \(C\)-coprime primes in the supplied data, requires the full **832-bit norm \(C\)**. Also, since \(C\equiv1\bmod4\) and \(S\) is entirely split, both \(S\) and \(C/S\) are \(1\bmod4\). This split extraction alone cannot give a unitary \(3\bmod4\) divisor of literal \(C\).

Both the scalar gcd and the Gaussian Euclidean check give \(N(I)=S=1\) on the actual coordinates.

### Why the checked conditions cannot force a hit

Keep the native \(\alpha\) fixed. At every \(p\mid C\), its two coordinates, \(N(\alpha)\), and the difference of the coordinate squares are units. Also \(p\ge17\). With these hypotheses, the recorded modular norm and unit conditions on the signed anchors permit **every** split support, at arbitrary depths and in either Gaussian orientation.

At a split \(p^e\Vert C\), choose \(\rho=(u,-u^{-1})\) in the split algebra. Taking \(u\) near \(+1\) or \(-1\) gives any specified depth in the chosen orientation. At a hit, \(\rho\bmod p\) is purely imaginary. Hence \(\eta=\rho\alpha/\bar\alpha\) still has two nonzero coordinates, by the verified conditions on \(\alpha\). To omit \(p\), avoid \(u=\pm1\) and the two coordinate axes for \(\eta\). These exclude at most six points from a norm fiber of size \(p-1\).

For each resulting \(\eta\), choose \(q_+\) of norm \(4881\). Its norm fiber has \(p-1\) or \(p+1\) points. Excluding the axes and diagonals of \(q_+\), and the preimages of the axes of \(q_-=\eta q_+\), excludes at most twelve points. This preserves the coordinate-unit tests for both signs and their anchor numerators. Lift through prime powers and combine by CRT. At inert primes the extraction is always empty. The separate nonsquare checks at \(3\) and \(1627\) concern moduli coprime to \(C\).

This is freedom in the **modular conditions**, with the original numerator data held fixed. The actual integral anchors fix one particular choice, whose extraction was evaluated above.


### Independent replay

`python3 -B verify.py` verifies the full 832-bit arithmetic, literal norm-one gcd and independent repeated-power decode control. The exact norm identity and the freedom theorem apply to the stipulated modular data; they do not classify all possible integral anchors or settle C.
