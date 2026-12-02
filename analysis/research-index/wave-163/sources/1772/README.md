**原 \(C,T\) 仍为 UNKNOWN。** 没有找到字面弱证书 \(w\)。把弱证书改写成高斯平方根后，缺失的仍是 \(C\) 各素幂上的混合取向。我改走整数范数路线，得到一个完整的分母排除：对字面 \(k=bc\)，四次曲线
\[
X^4-Y^2=k^2
\]
没有满足 \(X=x/q,\ Y=z/q^2,\ C\mid z,\ \gcd(q,C)=1\) 且
\[
1\le q\le 70\,037\,931\,905\,165\,726\,810
\]
的有理点。这覆盖了全部整数提升。任意分母的有理提升和原模 \(C\) 弱证书仍未判定。

### 高斯平方根的精确归约

在 \((\mathbb Z/C)[i]\) 中取得 \((u+iv)^2=k\)，便能令 \(w=u+v\)。因为 \(2uv=0\) 且 \(u^2-v^2=k\) 是单位，在每个 \(p^e\parallel C\) 处恰有一个坐标为单位，另一个为零。因此 \(w^2\) 在该素幂处取 \(+k\) 或 \(-k\)，得到 \(w^4=k^2\)。反过来，对任何弱证书 \(w\)，用幂等元 \(e_\pm=(1\pm w^2/k)/2\) 就能取 \(u=we_+\)、\(v=we_-\)，恢复高斯平方根。两向都是直接的模运算。已知 \(a+ib\) 给出 \(N\) 的高斯取向，但这次没有从中得到上述幂等元。

### 有理提升的连分数排除

设有一个满足条件的提升。清分母得 \(x^4-z^2=k^2q^4\)。字面 \(k\) 不是平方，所以 \(z\ne0\)。令 \(d=x^2-|z|>0\)，则
\[
d(2|z|+d)=k^2q^4,\qquad
d\le \frac{k^2q^4}{2C},\qquad
d^2\equiv k^2q^4\pmod C .
\]
取 \(R=k^2\bmod C\)，写 \(d^2=q^4R-tC\)。若 \(k^4q^{12}<2C^3\)，则
\[
0<\frac RC-\frac{t}{q^4}
=\frac{d^2}{Cq^4}
<\frac1{2q^8}.
\]
将 \(t/q^4\) 约成 \(u/h\) 后，Legendre 判据保证它是 \(R/C\) 的连分数收敛分数。每个候选必须满足
\[
\Delta=hR-uC>0,\qquad
h\Delta\text{ 是整数平方},
\]
因为 \(\Delta/h=(d/q^2)^2\)。

字面最大容许 \(q\) 就是上面的分母上界。共有 179 个 \(h\le q_{\max}^4\) 的收敛分数，其中 90 个有 \(\Delta>0\)，没有一个使 \(h\Delta\) 成为平方。计算遍历的是收敛分数，不需要逐个枚举分母。

命中对照为 \(n=1785,\ k=239,\ X=169,\ Y=28560\)。它给出收敛项 \((u,h,\Delta)=(0,1,1)\)，并由 \(\gcd(169^2-239,1785)\) 提取饱和块 \(119\) 和 \(15\)，二者都为 \(3\bmod4\)。


## Reproduce

Run `python3 -I -B verify.py`. Exact literal arithmetic and unrelated saturated-factor positive control; depends on #1760 and #1768. The modular certificate and original C,T remain unknown.
