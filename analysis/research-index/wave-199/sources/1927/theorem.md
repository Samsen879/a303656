I proved a third-order lower term at the Poisson scale on a fixed physical progression in each of the \(71\) and \(179\bmod216\) slices. All three remainders can be required to have **exactly \(v_7=2\)**, and the loss from truncating their remaining inert squares is explicit. The result counts actual Boolean triples of distinct native labels. It supplies the cubic term of the signed certificate on this progression, with the even and higher-order terms still open.

## A native progression with an explicit cubic lower bound

Use the two height rectangles of #1819, with \(L=\log X\) and \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\) for fixed \(A\). Restrict their exponents further by
\[
 \begin{array}{c|cc}
 &c& d\\ \hline
 \mathcal S&0\bmod1176&8\bmod10584\\
 \mathcal T&0\bmod1176&3536\bmod10584 .
 \end{array}
\]
These retain a fixed positive fraction of each rectangle. Both bases \(3,5\) have order \(294\bmod343\). The selected labels \(s=3^c+5^d\) therefore all equal \(292\bmod343\), while retaining their original \(216\)-phase. Let \(N\asymp L^2\) be their total number. [Native rectangles, #1819](https://github.com/Samsen879/a303656/pull/1819/files)

For either \(r=71,179\), take the literal target cell
\[
 C= I\cap\{n\equiv r\bmod216,\ n\equiv341\bmod343\}.
\]
For every selected \(s\), the quotient \(m_s=(n-s)/49\) is integral, a unit at \(2,3,7\), and \(1\bmod4\). Also \(m_s\equiv1\bmod7\), so \(v_7(n-s)=2\) exactly. The quotient lies in one residue class modulo \(1512=216\cdot7\) with endpoints \((x-s)/49,(x+Y-s)/49\). Fermat’s two-square criterion gives \(b_2(n-s)=b_2(m_s)\). On the companion cell \(n\equiv299\bmod343\), every selected label has \(v_7(n-s)=1\) and gives zero.

Let \(W\) be the selected Boolean count on \(C\). For \(H\ge1\), let \(W_H\) retain only true hits for which the inert square root of \(m_s\) is at most \(H\). Write \(K_{\rm LR}\) for the Landau–Ramanujan constant, and set
\[
 \lambda_0=\frac{64K_{\rm LR}}{21}\frac{N}{\sqrt L},
 \qquad
 G_H=\sum_{\substack{d\le H\\p\mid d\Rightarrow p\equiv3\bmod4,\ p\ne3,7}}d^{-2},
 \qquad G=G_\infty.
\]
Then for each fixed \(H\), uniformly over the physical endpoints,
\[
 \mathbb E_C W=\lambda_0(1+O(L^{-1})),\qquad
 \mathbb E_C W_H=\lambda_0\left(\frac{G_H}{G}+O_H(L^{-1})\right).
 \tag{1}
\]
The estimates remain valid after refining \(C\) by any fixed modulus supported on split primes, uniformly over all residues of that modulus.

For the constant in (1), in a unit class \(1\bmod4\) modulo \(1512\), the principal character and \(\chi_4\) give equal main terms. Removing the Euler factors at \(2,3,7\) and dividing by the class density gives
\[
 \frac{1512}{\varphi(1512)}\,2K_{\rm LR}
       (1-1/2)(1-1/9)(1-1/49)=\frac{64K_{\rm LR}}{21}.
\]
The twisted Euler products have singular factor \((L(z,\chi)L(z,\chi\chi_4))^{1/2}\), times a factor analytic near \(1\), so the other characters have no pole at \(1\). Use the fixed-modulus Selberg–Delange expansion to order greater than \(A+2\) and subtract the two quotient endpoints. This gives the stated relative \(O(L^{-1})\) error on the short window. For a split-prime refinement, divide out the fixed gcd of the quotient residue and the refinement modulus. Split prime powers preserve \(b_2\); the unit-class Euler factor \(1-1/p\) cancels the local change in class density. [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

For the truncation, a true hit \(m_s=d^2u\) has a unique inert square root \(d\), with \(u\) composed only of split primes. For a fixed \(d\), the endpoints are divided by \(d^2\) again, and multiplication by \(d^2\) is invertible in the quotient progression. This gives the weight \(d^{-2}\). Removing the unprescribed inert Euler factors divides the constant by \(G\). Summing \(d\le H\) proves the second formula in (1). In particular \(0\le G-G_H\le 1/H\) for integer \(H\ge1\).

The sequence \((w)_3=w(w-1)(w-2)\) is discretely convex on the nonnegative integers. Its linear interpolation is therefore convex, and for means at least two it lies above the cubic. Consequently, with \(\lambda_H=\mathbb E_C W_H\),
\[
 \mathbb E_C(W_H)_3\ \ge\ \lambda_H(\lambda_H-1)(\lambda_H-2).
 \tag{2}
\]
This counts **ordered distinct triples of actual hits**. For a specified triple and remaining inert roots \(d_1,d_2,d_3\), the physical CRT conditions are the cell congruences and \(n\equiv s_i\bmod49d_i^2\). They give one progression modulo
\[
 216\cdot343\cdot\operatorname{lcm}(d_1,d_2,d_3)^2
\]
exactly when \(49\gcd(d_i,d_j)^2\mid s_i-s_j\) for every pair. Otherwise there is no branch. Equation (2) bounds the aggregate of the compatible branches without replacing their hit counts by CRT densities.

For the signed certificate with reference \(\lambda_0\), (1)–(2) bound the adverse cubic correction from above by
\[
 -\frac{t^3}{6\lambda_0^3}
   \bigl(\mathbb E_C(W_H)_3-\lambda_0^3\bigr)
 \ \le\ \frac{t^3}{6}\left[1-\left(\frac{G_H}{G}\right)^3
                         +O_H(L^{-1})\right].
\]
With the full \(W\), the bracket is \(O(L^{-1})\). Thus the cubic term costs \(o(1)\) on these cells for \(t=o(L^{1/3})\) using the explicit reference. This is a lower bound for the aggregate cubic coefficient, with no pair or triple asymptotic assumed.

## What #1819 supplies across the two rectangles

There is a separate way to isolate a **mixed** cubic term if a physical cell has a true cross-pair lower bound. For its two counts \(U,V\), set \(M=\mathbb E_C UV\) and \(\lambda=\mathbb E_C(U+V)>0\). Then
\[
 \mathbb E_C\!\left[(U)_2V+U(V)_2\right]
 \ \ge\ \frac{4M^2}{\lambda}-2M.
\]
Indeed, apply Cauchy–Schwarz to \(UV\) using \(UV/(U+V)\le(U+V)/4\), defining the quotient as zero at \(U+V=0\). The left side is exactly \(\mathbb E_C[UV(U+V-2)]\). A lower bound \(M\gg L^3\) and \(\lambda\ll L^{3/2}\) therefore give a mixed cubic lower term of order \(L^{9/2}\).

The #1819 pair bound, if used on its stated full slice, yields that order there. It does **not** supply the needed \(M\) on the selected \(v_7=2\) progression above. Its \(\kappa\) hits forbid inert prime factors, so they vanish identically for these selected remainders. A localized mixed lower bound would need a true pair estimate for the square-divided quotients, or another argument. The cubic result above is for the combined selected count and does not claim a mixed coefficient on that progression. [Pair theorem and scope, #1819](https://github.com/Samsen879/a303656/pull/1819/files)

## Exact replay

The first block checks the shared phase and its even and odd cells. The second checks a separate literal three-label CRT branch in each slice with one exact \(7^2\) remainder and two \(7\)-units. These finite controls verify arithmetic identities. The all-three-\(7^2\) lower bound is the aggregate theorem above.

Run `python3 -I -B check.py`. Exact fixtures passed; the fixed-modulus asymptotic and aggregate estimate are independently unaudited. The three-actual-hit fixture has valuations (2,0,0), not (2,2,2). The (2,2,2) claim is aggregate only.
