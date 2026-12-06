# Prove a strict negative shared-prime part of native κ–b₂ covariance

The native actual mixed covariance has a strictly negative component coming from shared inert primes in the true b₂ square content. Computes the joint collision union without independent phases and gives positive coefficients in all four named cells. The remaining genuine complementary term can offset it; no claim about full sign or global rate. Root exact fixture checked.

A main-order part of the **actual mixed \(\kappa\)–\(b_2\) covariance** has an exact negative sign. It comes from true two-square hits whose inert square part uses a prime dividing the difference of the two native labels. The two hits are then incompatible at the same integer target. All shared primes can be included at once, with their overlaps counted exactly.

### Signed contribution on the full native pair rectangle

Use the [original native rectangles](https://github.com/Samsen879/a303656/pull/1819), with labels \(s,t\) and their original multiplicities. Fix either physical cell \(r=71,179\bmod216\), or its \(n\equiv0\bmod7\) refinement. Write \(M\) for the cell modulus, \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/(\log X)^A\), \(T=|I\cap C|\), and \(L=\log X\). All labels are open in these four cells.

For \(h=t-s\), define the genuine Boolean contribution
\[
 R_h(m)=b_2(m)\,
 \mathbf1_{\{\exists p\equiv3(4),\ p\nmid M,\ p\mid h,\ p^2\mid m\}} .
\]
Here \(\kappa\) forbids every inert prime, whereas \(b_2\) allows positive even inert valuations. For every physical target in the window,
\[
                 \kappa(n-s)R_h(n-t)=0.
 \tag{1}
\]
Indeed, a prime witnessing \(R_h(n-t)=1\) also divides \(n-s\). This is an identity of the true indicators, including when several primes witness the same hit.

Let \(b_M^{(\kappa)}\) and \(b_M^{(2)}\) be the normalized open first-moment constants. Then the aggregate of the actual per-pair centered covariances satisfies
\[
 \frac{L}{N_1N_2}\sum_{s,t}
 \operatorname{Cov}_{I,C}\!\left(\kappa(n-s),R_{t-s}(n-t)\right)
 =-b_M^{(\kappa)}b_M^{(2)}\,\sigma_M+
       O_M\!\left(\frac{\log L}{L}\right),
 \tag{2}
\]
uniformly for the stated windows. The coefficient is the absolutely convergent series
\[
 \sigma_M=
 \sum_{\substack{e>1\ \mathrm{squarefree}\\
                  p\mid e\Rightarrow p\equiv3(4),\,p\nmid M}}
 \frac{-\mu(e)}{e^2}\,\rho(e),
\]
where \(\rho(e)\) is the native collision proportion \(s\equiv t\bmod e\) using the complete **shared** exponent periods. Truncation by \(e\le Z\) costs at most \(1/\lfloor Z\rfloor\).

There are explicit positive lower bounds on this coefficient:

- On the base cells, the union of the \(7\) and \(19\) terms gives
  \[
  \sigma_{216}\ge
       \frac1{3\cdot49}+\frac1{9\cdot361}-\frac1{9\cdot49\cdot361}.
  \]
  Here \(\rho(7)=1/3\), \(\rho(19)=1/9\), and \(\rho(133)=1/9\). The collision at \(19\) already forces the collision at \(7\), so multiplying the marginal probabilities would give the wrong deduction.
- On the \(n\equiv0\bmod7\) refinements, \(11\) gives \(\sigma_{1512}\ge13/15125\).

**Proof of the main term.** Each true \(b_2(m)\) hit has a unique inert square root \(u\) such that \(\kappa(m/u^2)=1\). In \(R_h\), retain exactly the square roots with \((u,h)>1\). For \(u\le L^4\) and \((u,M)=1\), division by \(u^2\) takes the actual window to \(((x-t)/u^2,(x+Y-t)/u^2]\) in the unit progression \((r-t)u^{-2}\bmod M\). Its residue is \(1\bmod4\). Fixed-modulus Selberg–Delange at the two endpoints gives the normalized mean \(b_M^{(\kappa)}/u^2\) with relative \(O_M(\log L/L)\) and an arbitrarily small logarithmic endpoint error by taking enough terms. The omitted actual count for \(u>L^4\) is \(O(Y/L^4+\sqrt X)\), by counting square multiples directly. These bounds are uniform in the restriction \((u,h)>1\). Summing the \(u^{-2}\) weights gives
\[
 \sqrt L\,\mathbb E_{I,C}R_h(n-t)
 = b_M^{(2)}
   \left(1-\prod_{\substack{p\equiv3(4)\\p\nmid M,\ p\mid h}}(1-p^{-2})\right)
   +O_M(\log L/L).
\]
The Euler product here counts the union of eligible square roots; it imposes no independence on the labels. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

Equation (1) makes the centered term exactly the negative product of the two actual means. Expand the finite Euler product and average over native pairs. At conductor \(e\), each of the four index periods is at most \(e\); replacing its finite histogram by the complete one costs \(O(e/L)\) in pair proportion. Sum this error with weight \(e^{-2}\) up to \(L\), then bound the remaining series absolutely. This proves (2).

Consequently, if the **full** mixed covariance is to vanish, the complementary true term with \(b_2(n-t)-R_h(n-t)\) must supply \(+b_M^{(\kappa)}b_M^{(2)}\sigma_M\) at the normalized scale. That complementary term remains unresolved. The negative contribution in (2) is explained by congruence support, so it does not establish a sign after full local projection or change the exception bound.

### Exact replay

This JavaScript checks the dependent collisions and constructs both genuine Boolean outcomes on the same large native label pair and literal physical windows. The constructed cofactor is a primitive sum of squares, so no inert prime divides it. The factor \(7^2\) therefore changes the \(\kappa\) verdict while preserving the true \(b_2\) verdict.

Run `node check.js` in this directory.
