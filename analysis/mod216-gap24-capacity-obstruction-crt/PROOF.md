# A uniform capacity obstruction in the original gap-24 windows

For fixed \(C>0\), put \(H=CX^{2/3}\). The target is the Boolean count
\[
\sum_{\substack{Z<m\le Z+H\\ m\equiv\alpha\ (216)}} b(m)b(m+24),
\qquad X/3\le Z\le X,\quad \alpha\in\{73,181\},
\]
where \(b(u)\) indicates representability as a sum of two integer squares.
The quantifiers below cover every such real \(Z\) and each phase separately, once \(X\) is sufficiently large. Fix \(v=X^\beta\) with \(0<\beta<1/87\) and any permitted smoothing width \(X^\eta\le B\le H\) from the original endpoint construction.

**Result.** The sum of adverse parts of the retained, endpoint-subtracted real Fourier pairs at \(d=1,5\) and \(h=108d,216d\), summed separately by primitive row and divisor, is at least \(cH\) for an absolute \(c>0\). Thus a nonnegative capacity cover charging these entries separately cannot give an \(O(H/\log v)\) charge, even with exact source and target marks and the original endpoint weights. On these same frequencies an exact CRT contraction is available if the divisors are summed with their signs first. The bound concerns the adverse-part sum. The size or sign of the actual signed remainder and the critical Boolean lower bound remain open here.

## Row and endpoint conventions

Use the original determinant-six chart
\[
N=\begin{pmatrix}gs&gt\\c&b\end{pmatrix},\qquad
\gcd(s,t)=1,\quad n=6/g,\quad sb-tc=n,
\]
where \(g=1\) or \(3\), \(s\) is odd and \(t,c,b\) are even. Write \(A=s^2+t^2\), \(r=sc+tb\). Translating the bottom row by \(k(s,t)\) sends \(r/A=x_0\) to \(x_0+k\). The represented integer is
\[
m(k)=g^2 A+(c+ks)^2+(b+kt)^2-12
=a_0+A(x_0+k)^2,\quad a_0=g^2 A+n^2/A-12 .
\]
The two literal representations of \(m(k)\) and \(m(k)+24\) are
\[
(gs-b-kt)^2+(gt+c+ks)^2,\qquad
(gs+b+kt)^2+(gt-c-ks)^2.
\]
Write \(R_{d,\alpha}\subset\mathbf Z/(108d)\) for the gate \(m(k)\equiv\alpha\bmod216,\ d\mid m(k)(m(k)+24)\). For every squarefree split-prime divisor \(d\), this period works because \(m(k+q)-m(k)=2q(r+Ak)+q^2 A\) is divisible by \(216d\) when \(q=108d\), and this translation preserves parity.

Both endpoints are closed disks in the row variable, with radii \(F_Y=\sqrt{(Y-a_0)/A}\) for \(Y=Z,Z+H\) whenever \(Y>a_0\). Subtracting the lower disk implements \(Z<m\le Z+H\) exactly. Use #2353's widths \(\lambda_Y=\sqrt{A/B}(1+\sqrt{(Y-a_0)/B})\). Its Fourier multiplier equals one on \([-4\lambda_Y,4\lambda_Y]\). To see the plateau, the transform of \(2D_{16\lambda}-D_{8\lambda}\), where \(D_L(u)=L\operatorname{sinc}^2(Lu)\), is one on \([-8\lambda,8\lambda]\). Multiplying by \(\operatorname{sinc}^8(\lambda u)\) convolves with a probability density supported in \([-4\lambda,4\lambda]\).

For an integer Fourier frequency \(\xi\) inside both plateaus, the progression formula at \(q=108d,\ h=q\xi\) pairs the real \(\pm h\) contribution into
\[
T_{s,t,d,\xi}
=2\,\rho_v(d)y(d)\frac{|R_{d,\alpha}|}{108d}
     \cos(2\pi\xi x_0)\,\Delta_\xi,\qquad
\Delta_\xi=2\int_{F_Z}^{F_{Z+H}}\cos(2\pi\xi u)\,du.
\tag{1}
\]
Here all residue phases \(e(ha/q)\) equal one. This is for a single original matrix row in the matrix-count normalization. The positive constant relating that count to the signed two-square representation sum has no effect on the order obstruction. The original Brun polynomial has \(\rho_v(1)y(1)=1\) and \(\rho_v(5)y(5)=-2/3\) for \(v\ge5\). Its constant and singleton monomials come from the product of the even truncations. The odd corrections all have degree at least 13. [Original Brun polynomial](https://github.com/Samsen879/a303656/pull/2276)

## Both phases have many rows with both actual gates

Use \(g=1\) and restrict both \(s/\sqrt Z,t/\sqrt Z\) to \([706/1000,707/1000]\). For each phase choose the respective seed \((s_*,t_*,c_*,b_*)\)
\[
73:(3,2,654,438),\qquad 181:(11,8,2,2).
\]
In both cases \(s_*b_*-t_*c_*=6\), \(m(0)\equiv\alpha\bmod216\) and \(m(0)\equiv1\bmod5\). Restrict \(s,t\) to the seed's classes modulo \(1080\). For every such primitive pair, the coprimality of \(s,t\) supplies integers \(u,w\) with
\[
su-tw=\frac{6-sb_*+tc_*}{1080}.
\]
Then \(b=b_*+1080u,c=c_*+1080w\) give the exact determinant and keep all parity and joint gate conditions. Both \(R_{1,\alpha}\) and \(R_{5,\alpha}\) are nonempty. These are residues of original rows. The existence of a residue is independent of whether that particular row hits a physical integer of the chosen window.

For a uniform lower count one can require \(s/\sqrt Z\in[7065/10000,7070/10000]\) and \(t/\sqrt Z\in[7060/10000,7064/10000]\). Their rectangle has area \(\omega Z\) with \(\omega=(5/10000)(4/10000)\). The seed pair is jointly primitive modulo \(1080\) in both cases. In the Möbius formula for coprimality, only \(k\) coprime to \(1080\) can divide both coordinates. Each coordinate count is its interval length divided by \(1080k\), with absolute error at most one. Multiplication and summation for \(k\le\sqrt Z\), and extension of the absolutely convergent main sum, give
\[
\frac{\omega Z}{1080^2}\prod_{p\nmid1080}(1-p^{-2})+
O(\sqrt Z\log(2Z)).
\]
The product is at least \(1/4\) by \(1-\sum_{j\ge2}j^{-2}\ge1/4\). This proves at least \(\omega Z/(8\cdot1080^2)\) primitive rows for all sufficiently large real \(Z\), with no required distribution of their row origins \(x_0\).

## The adverse charge survives both exact endpoints

On the whole box one has \(0.996872Z\le A\le0.999698Z\). Uniformly for the original starts, eventually \(H/Z\le1/1000\) and \(Z\ge12000\). Since \(a_0=A+36/A-12\), these rational bounds imply
\[
0<F_Z<F_{Z+H}<1/12 .
\]
For example \(F_{Z+H}^2\le(1.001-0.996872+0.001)/0.996872<1/144\). Also \(\lambda_Y\ge\sqrt{A/B}\ge\sqrt{A/H}\), so \(\xi=1,2\) are in both flat bands. On this radius interval their integrands have cosine at least \(1/2\). Thus for both frequencies
\[
\Delta_\xi\ge F_{Z+H}-F_Z=\frac{H}{A(F_{Z+H}+F_Z)}\ge6H/Z.
\]
For every real \(x_0\), either \(|\cos(2\pi x_0)|\ge1/2\) or \(\cos(4\pi x_0)\le-1/2\). For a frequency so chosen, use \(d=5\) if its cosine is positive and \(d=1\) if it is negative. The retained term is adverse in either case. Formula (1), \(|R_{d,\alpha}|\ge1\), and \(108d\le540\) give \(-T_{s,t,d,\xi}\ge H/(135Z)\). Summing over the counted primitive rows proves the assertion, with \(c=\omega/(8\cdot1080^2\cdot135)\), in either native phase.

The capacity implication follows directly. If actual entries of a signed sum are charged separately, their adverse masses are the entries of a nonnegative matrix. A valid upper bound obtained from row and column capacities must be at least its actual mass, regardless of how finely the sources and targets are marked. The lower bound uses two actual divisors with the exact endpoints. Its frequencies are all even \(h\). The construction applies separately to the two phases and imposes no lower bound on the phase difference.

## Exact signed contraction at integer frequencies

At any integer \(\xi\), the common Fourier factor in (1), or the corresponding endpoint-multiplied factor outside the plateau, is divisor-independent. There is an exact replacement for the separate divisor charges. Let \(r_p(A)\) be the number of \(k\bmod p\) such that \(p\mid m(k)(m(k)+24)\), for a split prime \(p\) dividing an allowed \(d\). CRT at \(108d\) gives
\[
\frac{|R_{d,\alpha}|}{108d}
=\frac{|R_{1,\alpha}|}{108}\prod_{p\mid d}\frac{r_p(A)}p .
\]
This keeps the joint phase gate as a row quantity. The root counts are independent of the choice of origin \(x_0\) and are exactly
\[
r_p(A)=
\begin{cases}
2 & p\mid A,\\
4-\mathbf1_{gA=n\ (p)}-\mathbf1_{gA=-n\ (p)} & p\nmid A .
\end{cases}
\]
When \(p\mid A\), \(r^2+n^2=A(c^2+b^2)\) implies \(r\ne0\bmod p\) and each target solves a distinct linear equation. Otherwise the discriminants divided by four for \(m=0,-24\) are \(-(gA-n)^2,-(gA+n)^2\). Since \(-1\) is a square and \(p\nmid24\), these equations have disjoint roots and the formula follows.

Summing with the original \(\rho_v(d)y(d)\) first evaluates the same Brun polynomial with variables \(y(p)r_p(A)/p\). Even the partial sum over \(1,5\) differs from independently charging their adverse parts. On the two constructed residue families its exact multiplicative factors relative to \(d=1\) alone are \(7/15\) and \(11/15\), respectively. Here \(r_5=4,2\) in the exact phase order \(73,181\). Any analysis of the signed aggregate can use this contraction. The obstruction leaves open estimates that exploit cancellation across divisors, primitive rows or frequencies, as well as differently regrouped nonnegative constructions that first prove a signed contraction.

The same contraction applies at all shared reduced rational frequencies. Write \(\xi=a/b\) in lowest terms, \(e=b/\gcd(b,108)\), and
\[
G_{d,\alpha}(\xi)=\frac1{108d}\sum_{k\in R_{d,\alpha}}\exp(2\pi i \xi k)
\qquad (b\mid108d).
\]
Exactly the divisors with \(e\mid d\) carry this frequency. In a nonempty block \(e\) is squarefree and split. Writing \(d=ef\), the character depends only on \(k\bmod108e\), and CRT gives
\[
G_{ef,\alpha}(\xi)=G_{e,\alpha}(\xi)\prod_{p\mid f}\frac{r_p(A)}p ,
\qquad
\sum_{d:\,e\mid d}\rho_v(d)y(d)G_{d,\alpha}(\xi)
=G_{e,\alpha}(\xi)y(e)
  \sum_{\substack{f\text{ squarefree split}\\(e,f)=1}}
  \rho_v(ef)\prod_{p\mid f}\frac{y(p)r_p(A)}p .
\]
The endpoint multiplier and \(\exp(2\pi i\xi x_0)\) are common to that sum. Thus the optional divisor part can be contracted without discarding any sign, even when the frequency does see the active divisor \(e\). Its marked character \(G_{e,\alpha}(\xi)\) remains. At the integer modes of the obstruction, \(e=1\) and this character is the base gate density. This identity gives no bound for cancellation of the remaining characters over primitive rows or active conductors.

The endpoint-cutoff comparison already available for the combined signed sum is \(O(B/\log v)\) on these same original windows. It is \(o(H/\log v)\) for \(B=H/\log\log X\). That comparison controls replacing the two sharp endpoints, and the two modes here survive the replacement identically. Reaching the critical Boolean order still needs a directed estimate for the retained signed aggregate at a scale compatible with the main term. [Exact endpoint cutoff and its scope](https://github.com/Samsen879/a303656/pull/2353)
