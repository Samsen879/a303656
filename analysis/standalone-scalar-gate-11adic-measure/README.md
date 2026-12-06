# Exact 11-adic measure and finite lift counts for a standalone scalar gate

Only **\(t=3,6,8\)** give solutions over \(\mathbb F_{11}\). The fiber at \(t=3\) is singular. All solutions at \(t=6,8\) are simple.

| \(t\bmod 11\) | Solutions \((u,y)\) |
|---|---|
| \(3\) | \(\pm(2,4)\) |
| \(6\) | \(\pm(2,7),\ \pm(4,5)\) |
| \(8\) | \(\pm(1,0),\ \pm(4,6)\) |
| All other residues | None |

Here \(\pm\) changes both signs together. If \(u=0\), the equations require \(t=0\) and \(y^2=2\), which is impossible modulo 11. To obtain the table, set \(a=u^2\). Among the square residues \(a\), only \(1,4,5\) make \(2(1-a)\) a square. For their respective choices of \(u,y\), evaluate \(t=-3a-5uy\).

### Simple lifts

The Jacobian determinant on a solution is
\[
20u^2-12uy-10y^2\equiv u^2+9t+2\pmod{11}.
\]
It vanishes at both points of the \(t=3\) fiber and is a unit at every point of the \(t=6,8\) fibers. Thus, for **every fixed \(t\in\mathbb Z_{11}\) reducing to \(6\) or \(8\)**, each of the four residue solutions lifts uniquely to a simultaneous solution in \(\mathbb Z_{11}^2\). At each step, adding \(11^n\) times a vector to a solution modulo \(11^n\) changes the next digit by the Jacobian times that vector. The unit determinant gives a unique correction to both equations.

### Complete singular lift criterion

Let \(t\equiv3\pmod{11}\) and put \(D(t)=25-6t-2t^2\). Since \(u\) is a unit, eliminate \(y\) and complete the square:
\[
59a^2+(6t-50)a+t^2=0
\quad\Longleftrightarrow\quad
(59a-25+3t)^2=25D(t),\qquad a=u^2.
\]
Every square root of \(D(t)\) yields \(a=(25-3t+5\sqrt{D(t)})/59\equiv4\pmod{11}\). This \(a\) has a unique square root in each of the two residue classes \(u\equiv\pm2\). Then \(y=-(t+3a)/(5u)\) recovers the corresponding singular residue point.

Thus the number of \(\mathbb Z_{11}\) lifts **from each** of \((2,4)\) and \((-2,-4)\) is:

| Condition on \(D(t)\) | Lifts per point |
|---|---:|
| \(D(t)=0\) | 1 |
| \(D(t)\ne0\), even valuation, square unit part modulo 11 | 2 |
| Otherwise | 0 |

The square criterion follows by removing the even power of 11 and applying simple Hensel lifting to the unit part. The only discriminant-zero residues are \(t=3,5\). At \(t=5\) the repeated value is \(a=8\), a nonsquare, so that residue has no solutions to lift.

For exact controls, \(t=3\) gives \(D=-11\), and \(t=36\) gives \(D=-23\cdot11^2\). Neither lifts. In contrast, \(t=157\) gives \(D=-415\cdot11^2\) with unit part \(3\bmod11\), so each singular residue point has two lifts.

For a **uniform target \(t\in\mathbb Z_{11}\)**, the exact probability that the two equations have a simultaneous \(\mathbb Z_{11}\) solution is
\[
\boxed{\frac{49}{264}=\frac2{11}+\frac1{264}}.
\]
The first term comes from the two simple target classes. The second comes from the singular class. A target **sampled from the conic** has a different distribution, given below.

### Haar measure and its pushforward

Set \(p=11\). Choose \(\lambda\in\mathbb Z_p^\times\) with \(\lambda^2=-1/2\), which exists because \(-1/2\equiv5\bmod 11\) is a nonzero square. The conic \(u^2+y^2/2=1\) is identified with \(\mathbb Z_p^\times\) by \(x=u+\lambda y\). Its inverse is
\[
u=\frac{x+x^{-1}}2,\qquad y=\frac{x-x^{-1}}{2\lambda}.
\]
Use normalized multiplicative Haar measure on \(x\). Each of the ten conic residue branches has mass \(1/10\), and each conic point modulo \(p^k\) has mass \(1/(10p^{k-1})\).

Push this measure forward by \(t=-3u^2-5uy\). For \(t\equiv6,8\bmod p\), there are four simple residue branches over each class. Each branch maps bijectively onto its target ball at every finite precision by simultaneous Hensel lifting. Consequently, the pushforward has constant density \(22/5\) on each of these two balls relative to normalized additive Haar measure \(dt\).

For the singular class \(t\equiv3\bmod p\), set
\[
D(t)=25-6t-2t^2,\qquad w=\frac{59u^2-25+3t}{5}.
\]
Elimination gives \(w^2=D(t)\). On either singular branch \(u\equiv\pm2\bmod p\), \(w\) parametrizes \(p\mathbb Z_p\) bijectively at every precision. Indeed, \(D\) maps \(3+p\mathbb Z_p\) bijectively onto \(p\mathbb Z_p\) with unit derivative. Given \(w\), solve \(D(t)=w^2\), recover \(u^2=(25-3t+5w)/59\equiv4\bmod p\), and take the unique square root in the specified residue class of \(u\). The second equation then determines \(y\). These bijections show that on each branch the conditional measure of \(w\) is uniform on \(p\mathbb Z_p\).

Let \(\tau\equiv3\bmod p\) be the unique root of \(D\) in that ball. For \(t\ne\tau\), the quotient \(D(t)/(t-\tau)\) is a square unit, since it reduces to \(D'(\tau)\equiv4\bmod p\). Thus **each singular branch has the same target image**: \(\tau\) together with the shells
\[
v_p(t-\tau)=2n,\qquad p^{-2n}(t-\tau)\text{ a square modulo }p,\qquad n\ge1.
\]
The exact pushforward density is:

| Target region | Density relative to \(dt\) |
|---|---:|
| \(t\equiv6\) or \(8\bmod 11\) | \(22/5\) |
| Singular image shell of valuation \(2n\), \(n\ge1\) | \(2\cdot11^{n+1}/5\) |
| Elsewhere, up to the singleton \(\tau\) | \(0\) |

There is no atom at \(\tau\). A singular shell has additive Haar measure \(5/11^{2n+1}\) and receives pushforward mass \(2/11^n\) from the two branches combined. Summing the shell measures gives **\(1/264\)** for their common image. Summing their pushforward masses gives **\(1/5\)**, the combined source mass of the two branches.

### Exact counts and pass probabilities at finite precision

Let \(N_k(t)\) count pairs \((u,y)\bmod p^k\) solving both equations for the given \(t\bmod p^k\). It is 4 in each simple class and 0 outside the three supported residue classes. In the singular class,
\[
N_k(t)=
\begin{cases}
2p^{\lfloor k/2\rfloor},&D(t)\equiv0\pmod{p^k},\\
4p^n,&v_p(D(t))=2n<k\ \text{and the unit part is square modulo }p,\\
0,&\text{otherwise}.
\end{cases}
\]
Indeed, \(w^2\equiv0\bmod p^k\) requires \(w\equiv0\bmod p^{\lceil k/2\rceil}\). In the nonzero case, removing \(p^{2n}\) leaves two simple unit roots, each with \(p^n\) free top digits. Each choice of \(w\) contributes one pair from each of the two singular branches. The pushforward mass of a target residue ball is exactly \(N_k(t)/(10p^{k-1})\), which also gives the density table above.

For **uniform \(t\bmod 11^k\)**, the probability of at least one solution is therefore
\[
\frac2{11}+\frac1{11^k}
+\sum_{n=1}^{\lfloor(k-1)/2\rfloor}\frac5{11^{2n+1}}.
\]
It starts at \(3/11\) and tends to \(49/264\). Conditional on \(t\equiv3\bmod11\), the infinite-precision pass probability is \(1/24\).

These are two different sampling laws. Uniform target sampling measures **existence**. Conic sampling weights a target residue by its **number of preimages** and always produces a passing target. Applying either probability to an A303656 chart requires identifying the chart’s target parameter and its induced distribution.

This concerns the perturbed scalar parameter t in the isolated system. It does not identify any new physical A303656 address or its parameter distribution. Replay with `python3 -I -S -B verify.py`; all t through four digits are enumerated using the split-conic parametrization.
