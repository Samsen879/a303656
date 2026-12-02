# Third independent square class on the original H91 controlling fibre

Extends #2590/#2586. The exact probability bounds are conditional only within the original selected D fibre and do not give a rational ordinate answer.

**The original quartic supplies a third independent square class at the same controlling prime.** On the original $D$ fibre, conditional on the old five Jacobi gates, the surviving $K$-pair test together with this new necessary condition leaves **between $11.9602\%$ and $13.0398\%$**. Among addresses that already pass the $K$ pair, it retains **between $47.69\%$ and $52.33\%$**. This uses a joint character count at $q=3476550929$.

### The third square class

At $q$, the original quartic factors exactly as
$
F(X,Y)=XG(X,Y),\qquad
G=895811639(X+109752059Y)(X+1175999015Y)(X+1361832011Y).
$
With $\eta^2=250\bmod q$, write $U+\eta V=W^5$ and $U-\eta V=W^{-5}$. The pair $(U,V)$ is the original $(a,b)$ divided by $31^{100}$. Since $U=zh(z)$, where $h(z)=16z^4-20z^2+5$, a square value of the original $F$ requires
$
\chi_q(G(U,V))=\chi_q(z)\chi_q(h(z)).
$
None of the four roots of $F(X,1)$ occurs on the actual coset. For each root $v$, the replay checks that $(v+\eta)/(v-\eta)$ fails the power test for membership in the image of $W\mapsto W^{10}$.

The functions $z,h,G(U,V)$ have disjoint simple finite zero sets of sizes $2,8,30$ on the geometric $W$-line. After the pullback $W=W_0Y^{16}$, every nonempty product still has an odd zero. Hence the three square classes are independent, and their joint square-root cover has degree eight and genus $1273$. Its only boundary fibres are unramified. They contribute $16$ rational points for the $+++$ twist and zero otherwise. The resulting frequency of any prescribed triple differs from $1/8$ by less than
$
\frac{2546\cdot58963+14}{8(q-1)}
=\frac{37529953}{6953101856}.
$
[Weil’s finite-field point-count bound](https://doi.org/10.1090/S0002-9904-1949-09219-4)

To obtain the stated conditional bounds, freeze the old $AB$ state and the complementary $K$ state using the already certified annihilators, both coprime to the $q$ clock. Each such cell still sees the full $q$ coset. The complementary $K$ signs prescribe the first two signs, and their product prescribes the cubic sign. Averaging the uniform triple bound over the old-gate cells gives the result. It does not require exact independence of the three sign frequencies.

### Controls on the same progression

Let $S$ be the least common multiple of the certified $AB$ and residual annihilators. On $t=t_0+DSj$, the addresses $j=0,4,10$ all pass the old five gates, the $K$ pair, and the original $41$ and $3803$ square gates. Their original $F\bmod q$ values are:

| $j$ | $F\bmod q$ | Unit sign |
|---:|---:|:---:|
| 0 | 1188898098 | $+$ |
| 4 | 3459656375 | $-$ |
| 10 | 2281359990 | $+$ |

The $j=0$ point still has the two earlier $a\pm b$ obstructions. The isolated rational $w_1$ question remains open. 

Replay: `python3 -I -B check.py`. This verifies the actual cubic factorization, the independence through disjoint simple divisors, the native no-zero coset condition and the three actual pass/fail controls. The Hasse bound supplies the directed interval stated above.
