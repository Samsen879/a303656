# Wave 3 L1: explicit same-coset bounds

**PROVED, local only.** Let \(M\) be an odd prime, \(M\mid p-1\) for a prime \(p\), \(H=\mu_M\), and \(u,z\in\mathbb F_p^\times\). Write \(w=z/u\), \(e=(p-1)/M\), \(I=1_{w\in H}\). For the ordered count \(N=\#\{(a,b)\in(uH)^2:a+b=z\}\),
\[
 2N+2I\le M+1,\qquad e\ge4\ \Longrightarrow\ 5N\le2M+4-4I .
\]
For inert \(p\), admissible indices beyond two are at least six. This report does not claim novelty.

## Proof

Scale by \(u^{-1}\). Each first coordinate of a solution in \(H^2\) is a double root of \(T^{M+1}+(w-T)^{M+1}-w\). The polynomial has degree \(M+1\) and leading coefficient 2. For \(I=1\), the excluded coordinates \(0,w\) give two distinct extra roots. This proves the first inequality.

For the second use \(T=a/z\) in the original coordinates. Let \(c=w^M\), \(G=\gcd(T^M-c^{-1},(1-T)^M-c^{-1})\), \(U=T^{-M}\), \(V=(1-T)^{-M}\) and \(Q=[T(1-T)]^{2M}\). Then \(G\) is split, squarefree, of degree \(N\), and coprime to \(T(1-T)\). Multiplying the following bases of formal quadratics through \((c,c)\) by \(Q\) clears denominators. Let \(D\) be the Wronskian of the five polynomials from the left basis; the right basis gives the same determinant up to a nonzero scalar.

| Left basis \(f\) | \(\operatorname{ord}_0 Qf\) | Right basis \(g\) | \(\deg Qg\) |
|---|---:|---|---:|
| \(U^2-c^2\) | 0 | \(U-c\) | \(4M\) |
| \(U-c\) | \(M\) | \(U-V\) | \(3M\) |
| \(U(V-1)-c(c-1)\) | \(M+1\) | \(U+V-2UV/c\) | \(3M-1\) |
| \(V-c\) | \(2M+I\) | \(U^2-UV\) | \(2M\) |
| \((V-c)(V-1)\) | \(2M+I+1\) | \(U^2-V^2\) | \(2M-1\) |

Both lists are bases by expansion in \(U-c,V-c,U^2-c^2,UV-c^2,V^2-c^2\); their determinants are \(-1,2/c\), respectively. At zero use \(V=1+MT+O(T^2)\); at infinity use \(V=-T^{-M}(1+M/T+O(T^{-2}))\). The five coefficients at the indicated degrees on the right are \(-c,2,-M,2,-2M\). In a Wronskian with derivative orders 0 through 4, the coefficient at the extremal exponent \(\sum_jd_j-10\) is the product of the five corresponding coefficients times the Vandermonde in the five orders or degrees \(d_j\): the falling factorials are monic in their arguments. Each list has distinct entries in \([0,4M]\), and \(4M<p\). Thus \(\deg D=14M-12\) and \(\operatorname{ord}_0D=6M-8+2I\); symmetry gives the same order at 1. Each column polynomial is divisible by \(G\). By the product rule the derivative rows of \(G\) times five polynomials are obtained by a triangular transform with \(G\) on its diagonal; hence \(G^5\mid D\). Cancelling the two boundary factors gives \(5\deg G\le2M+4-4I\).

If \(e=2\), \(c^2=1\). The polynomial identity
\[
 T^pQ(U^2-c^2)+(1-T)^pQ(V^2-c^2)=0
\]
gives a nontrivial dependence in every derivative row. This uses \(p=2M+1\) and derivatives of \(p\)-th powers vanishing. Thus the determinant is identically zero exactly at index two. At index two the subgroup is the nonzero squares, \(p\equiv3\bmod4\), and with quadratic character \(\chi\) one has \(N=(M-\chi(w))/2\). Indeed expand the two square indicators on \(T\ne0,w\). The two linear character sums each equal \(-\chi(w)\), and \(\sum_T\chi(T(w-T))=1\) by completing the square and \(\chi(-1)=-1\). This gives the stated count. For \(M\ge5\) the index-\(\ge4\) bound is strictly below \((M+1)/2\), so equality holds exactly at index two and nonsquare \(w\). For \(M=3\), unequal pairs sum to the negative of the remaining subgroup element, giving two ordered pairs on \(-H\); equal pairs give one on \(2H\). These cosets are disjoint since \((-2)^3-1=-9\ne0\) in the admissible fields.

## Literature and boundary

The first bound follows from [Mattarei, Theorem 12](https://arxiv.org/pdf/math/0511417#page=8) with both coefficients \(1/w\); the uncorrected half bound also follows from [Betsumiya et al., Theorem 1.1(i)](https://arxiv.org/pdf/1109.6539). For the stronger bound, [Mattarei's equation (1), restating García–Voloch](https://arxiv.org/pdf/math/0511339#page=1), at \(s=2\) assumes \(2\le e-3\) and \(2e\le p\). For \(X^e+Y^e=wZ^e\), the projective point count is \(e^2N+2eI\), with no point at infinity since \(-1\notin H\). Substituting gives the identical bound in that published range. [Arakelian–Borges, equation (1.4) and Theorem 2.8](https://arxiv.org/pdf/1502.05953) give the conic route at index four in this prime-field setting. Direct inspection of the 1988 Corollary 1 was unavailable; the self-contained proof does not depend on it.

## FINITE COMPUTATION: adverse controls

```python
examples = {
    (5,11,1,2): [(1,1),(4,9),(9,4)],
    (7,43,22,1): [(2,42),(22,22),(42,2)],
    (3,19,1,8): [(1,7),(7,1)],
}
for (M,p,u,z), want in examples.items():
    A = {u*t % p for t in range(1,p) if pow(t,M,p) == 1}
    assert sorted((x,(z-x)%p) for x in A if (z-x)%p in A) == want
```

The first instance rejects extending the stronger inequality to index two. The second rejects replacing (I=1_{zin uH}) by (1_{zin H}). The third attains both estimates at index six. An independent root enumeration over 648,616 normalized nonzero targets at primes (p<2300) with (ege4) also matched these inequalities and the (M=3) equality classification; this finite corroboration is not the proof.

**UNRESOLVED:** [frozen global ACP](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L224-L232). An individual trace bound does not select one shared avoiding pair across all primes and lower fibres. This closes L1 only. It ended early after report and card, with about 31 minutes of recorded within-round wall time through the report, not 90 minutes of verified net research.
