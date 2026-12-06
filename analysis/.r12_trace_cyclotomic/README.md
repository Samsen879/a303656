# Split Pell trace resultants by exact relative cyclotomic order

**Exact cyclotomic orders separate genuine lifts from square divisibility of the trace resultant.** At the existing inert prime $p=14699$, the new induced order $d=525$ gives $v_p(R_{525,-58})=2$, but neither oriented root equality lifts modulo $p^2$. The two units contributing to the resultant have exact relative orders $3$ and $525$, each with valuation one.

### Exact-order theorem

Write $\Psi_d(U+U^{-1})=U^d+U^{-d}$, $x_\pm=-178\pm20\sqrt{41}$, and $c\in\{-58,-298\}$. Define
$
R_{d,c}=\left|\operatorname N_{\mathbb Q(\sqrt{41})/\mathbb Q}
   \bigl(\Psi_d(x_+)-\Psi_d(c)\bigr)\right|.
$
For $X=U+U^{-1}$ and $Y=V+V^{-1}$, put
$
F_h(X,Y)=U^{-\varphi(h)}\Phi_h(U/V)\Phi_h(UV).
$
This integer Laurent polynomial is invariant under both $U\mapsto U^{-1}$ and $V\mapsto V^{-1}$. For $h=1$ the two reciprocal signs cancel. Grouping the Laurent terms under the two inversions shows $F_h\in\mathbb Z[X,Y]$, since $U^j+U^{-j}$ is an integer polynomial in $X$, and likewise for $V$. Factoring $((U/V)^d-1)((UV)^d-1)$ now gives
$
\Psi_d(X)-\Psi_d(Y)=\prod_{h\mid d}F_h(X,Y).
$
In particular, with $C_{h,c}=|\operatorname N(F_h(x_+,c))|$,
$
R_{d,c}=\prod_{h\mid d}C_{h,c},
\qquad
C_{d,c}=\frac{R_{d,c}}{\prod_{h\mid d,\ h<d}C_{h,c}}.
$
All factors here are nonzero. The four real traces are below $-2$, and unequal traces give positive real relative units $U/V,UV$ different from 1.

Let $p>5$ with $p\notin\{7,37,41,911\}$. The two $x$ branches are distinct modulo $p$ and all trace discriminants are units. Indeed the norms of $x_+-2,x_++2$ are $16000,14576$, and the two values of $c^2-4$ are $3360,88800$. Choose the two $U_\pm$ and $V$ in an unramified $p$-adic extension, with traces $x_\pm,c$. For each of the four relative units
$
z\in\{U_+/V,U_+V,U_-/V,U_-V\},
$
let $\ell_z=\operatorname{ord}(\bar z)$ and $e_z=v_p(z^{\ell_z}-1)$. Its contribution to $v_p(C_{h,c})$ is
$
\begin{cases}
e_z & h=\ell_z,\\
1 & h=\ell_z p^j,\quad j\ge1,\\
0 & \text{otherwise}.
\end{cases}
$
To see this, binomial expansion gives $v_p(z^d-1)=0$ if $\ell_z\nmid d$, and $e_z+v_p(d/\ell_z)$ otherwise. Summing the displayed contributions over $h\mid d$ recovers that valuation. Divisor recursion makes the contributions unique, and the norm takes the sum over both $x$ branches. Reciprocal choices permute or invert the relative units, preserving the data.

Thus for a **specified orientation** and $p\nmid d$, equality modulo $p^2$ holds exactly when $\ell_z\mid d$ and $e_z\ge2$. Enlarging $d$ by a prime-to-$p$ multiplier can activate more orientations, but it cannot deepen an already active one. If a single trace branch has common powered trace different from $\pm2\bmod p$, at most one of its two orientations contributes. On that branch, trace agreement modulo $p^2$ then certifies an oriented lift.

### Native order-525 control

In the norm-one torus at $p=14699$, take the roots of traces $9522$ and $-58\bmod p$ with coordinates $U=(4761,7126)$, $V=(14670,6964)$ in the basis $1,\sqrt{250}$. Both lie in the image of 128th powers. The exact orders of $U/V$ and $UV$ are $525$ and $3$. Both have first valuation one. The other offset-8 trace has relative orders $4900$ and $2940$ against $-58$.

Consequently the only cyclotomic factors with positive valuation among the divisors of 525 are $C_{3,-58}$ and $C_{525,-58}$, each with valuation one. The powered roots coincide at $1\bmod p$; the unique lifts of the chosen roots on their original trace branches give
$
U^{525}=(1,62382556),\qquad V^{525}=(1,94073600)
\pmod{216060601}.
$
The two second coordinates are neither equal nor opposite modulo $p^2$. This is a square-divisibility false positive for a tame order $525\mid14700$, with the same native torus and trace polynomials.

The frozen step at this prime has order **7**, and the literal $k=205$ residuals for offsets 8 and 9 are units here. The calculation leaves both at $k=205$ unresolved. I replayed the baseline nine identities and 47 negative blocks, including $v_{4259}(2t(k)+73)=1$ for every frozen index.


Run `python3 -B replay.py`. The order-525 false positive is in the native local torus, not a claim of that order on the actual frozen orbit.
