# Pay two degenerate lag-dual classes in the native Q4 stationary band

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is only the two degenerate stationary lag-dual classes on the specified good-prime/cofactor family. The generic stationary product and the critical Boolean theorem are not established. Run `python3 -I -B replay.py` to reproduce both original phase and sharp-endpoint controls.

**The two degenerate lag-dual classes in the stationary middle band are paid.** Completing the lag variable turns the native modular phase into a signed product of two Kloosterman sums. The classes $\ell\equiv0,k\bmod p$ contribute
$
O_{\varepsilon,C}\!\left(KX^{907/1000+\varepsilon}\right)
$
after summing the original Brun support. This holds pointwise for every $Z\in[X/3,X]$, separately for $73$ and $181\bmod216$, and permits $(B,L)>1$. The generic product on $\ell\not\equiv0,k\bmod p$ remains open. The true joint stationary slopes lie in this generic part.

### Exact signed transfer

Keep $K=X^{1/5}$, $R\asymp X^{-1/20}$, $H=CX^{2/3}$, $L=864d$, and $d\le X^{29/2000}$. Work with $a=pB$, $B\le X^{7/100}$, $|Lr|>X^{6/25}$, $|h|\asymp LK$, and the unpaid stationary angular modes $p\nmid k$. The normalization uses $L^{-1}\sum_h$ after the scalar $H/(XL\sqrt R)$ is extracted from each paired endpoint kernel.

On a literal gate $b=b_0+Lj$, let $t_j\bmod a$ be the bottom-row residue. With $\mu=(ae_0-4-b_0c_0)/L$, it is
$
t_j\equiv(\mu-jc_0)(b_0+Lj)^{-1}\pmod a.
$
Set $g_h(j)=e_a(ht_j)$ on primitive rows and zero otherwise, and write $A_h(u)=\sum_{j\bmod a}g_h(j)e_a(uj)$. Let $F_{h,k}(r)$ be the normalized angular coefficient of the actual paired endpoint product, multiplied by the hard cuts and the stationary selection. Any inherited lag multiplier of modulus at most one can be included in $F$.

With the normalized negative-sign Fourier transform in $r$, the exact transfer is
$
\sum_r F_{h,k}(r)\sum_j e_a(kj)g_h(j)\overline{g_h(j+r)}
=\sum_{\ell\bmod a}\widehat F_{h,k}(\ell)\,
 A_h(k-\ell)\overline{A_h(-\ell)}.
$
The substitution is $j'=j+r$. It leaves the endpoint and Brun weights inside the identity.

Write $\eta=(BL)^{-1}\bmod p$ and $n=4\eta h\bmod p$. The prime factor on the right is
$
e_p(-\eta kb_0)\,
S_p(\eta\ell,n)\,S_p(\eta(\ell-k),n),
\qquad
S_p(u,v)=\sum_{x\ne0}e_p(ux+vx^{-1}).
$
Indeed $t_j\equiv-4/(Lb)-c_0/L\bmod p$, and substituting $x\mapsto-x$ puts the two sums at the same second argument. The cofactor stays as the exact product $A_{h,B}(k-\ell)\overline{A_{h,B}(-\ell)}$, with its CRT multiplier. This requires no inversion of $L$ modulo $B$.

### Budget for the two classes

Here $p\nmid h$, so in either class $\ell\equiv0,k\bmod p$, one Kloosterman factor is exactly $-1$ and the other is $O(\sqrt p)$. For each class, $\ell\bmod B$ runs through every cofactor frequency. Parseval and Cauchy–Schwarz bound the sum of the absolute cofactor products by $B^2$. Thus the two classes together cost at most
$
\frac{O(\sqrt p\,B^2)}a\sum_{r,k}|F_{h,k}(r)|.
$
This use of Parseval removes a factor $B$ that would be lost by bounding the cofactor pointwise. [Weil, *On Some Exponential Sums*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

The stationary interval enlarged by $O(L/R)$ has angular coefficient mass $O(1+X^{7/80})$ per lag. This follows from its width $O(S+L/R)$ and the second-derivative bound
$(R/L)\min(1,(SR/L)^{-1/2})$, with $SR/L\ll K\sqrt R$. There are $O(aR/L)$ overlapping lags. Summing over $a$, the $O(4^{\omega(d)}d)$ literal gates, $h$, and the actual coefficients $\rho_v(d)y(d)$ gives the exponent
$
\frac34+\frac32\frac7{100}-\frac1{20}
+\frac7{80}+\frac{29}{2000}=\frac{907}{1000}.
$
The hard angular and $q$ endpoints are included in $F$. The original physical half atoms keep their separate assignments.

### Where the signed estimate stops

For endpoint parameters $t,t'\in[0,1]$, the true joint stationary equations in $j,r$ are
$
\ell=-h\,u_\tau'(s+\Delta,t'),\qquad
k-\ell=h\,u_\sigma'(s,t).
$
Both right-hand sides have size $\asymp LK/\sqrt R$ and are smaller than $p$. So the stationary contribution needs the generic two-Kloosterman product.

There is an exact complete mean. If $P(\ell)=S_p(\eta\ell,n)S_p(\eta(\ell-k),n)$, then
$
\sum_{\ell\bmod p}P(\ell)=-p.
$
At a nonzero additive dual frequency $v$, completing $\ell$ imposes $\eta(x+y)=v$ on the two Kloosterman variables. The remaining phase has the same two distinct simple poles, giving a complete bound $O(p^{3/2})$. Thus completing a short interval for $P/p$ still costs $O(\sqrt p\log p)$. Even on a favorable stationary interval of length $\asymp LK/\sqrt R$, fixing the cofactor class leaves length $U\asymp LK/(B\sqrt R)$. The ratio
$
\frac{\sqrt p}{U}\asymp \frac{X^{1/40}\sqrt B}{L}
$
is polynomially large throughout the supported range. The missing input is a bound for the generic product **with** $\widehat F_{h,k}(\ell)$ and the exact cofactor weights, or for their signed aggregate across the native gates. Complete means alone do not furnish that bound. [Bombieri, *On exponential sums in finite fields*](https://www.mathnet.ru/eng/mat462)

### Independent replay

The [standard-library verifier](/workspace/scratch/a303656_q4_stationary_transfer/check.py) passed. It finds the sharp interval edges by binary search, checks their excluded neighbors, verifies the four branch pairs with rational square-root bounds, and independently checks the complete product and its additive transforms. Its $d=65$ arithmetic control has $a=44005=677\cdot65$ and $L=864\cdot65$, so both cofactor primes are shared. SHA-256 is `f370a485a7bed150c0a704a249d84e67399f03296192497d929f94d0422e5552`.

This compact replay checks the finite sharp cuts and both physical window conventions without accessing the file. The lag overlap is exactly $[l,u-r]$.


Dependencies: #2409, #2415, #2430, #2439.
