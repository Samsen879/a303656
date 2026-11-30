# Exact continued-fraction budget decision and a genuine Gaussian determinant barrier

**字面共享虚坐标四次图中的预算检验可以完整缩到连分数收敛分数。** 给定候选整数点的 \(B,T\)，只需检查 \(B/T\) 的收敛分数，分母至多 \(2^{204}\)。任何预算命中还必须有 \(T>2^{837}\)。另一方面，一族互素的真高斯因子证明，即使总有小误差 \(F\)，互补乘积与行列式条件也不足以保证命中联合预算。原 \(C\) 仍为 **UNKNOWN**。

### 字面图上的完整连分数判据

沿用 \(T=N\eta\)、\(\bar\eta Q=B\pm2i\)，选择较小的翻转部分，使 \(0<T\le B\)。对正整数 \(a,b\)，设
\[
F=N(bQ-a\eta),\qquad
TF=(bB-aT)^2+4b^2.
\]
上一轮排除了 \(F\le2^{400}\)、\(abF\le H=2^{407}\) 的全部整数点。本轮判定的是**给定 \(B,T\) 后，是否存在落入这个预算的比例**。约分只会减小两个预算量，因此可限于 \(\gcd(a,b)=1\)。

令 \(\rho=B/T\)。若 \(abF\le H\)，则
\[
\left|\rho-\frac ab\right|\le\sqrt{H/T}.
\]
当 \(B>8H\) 时，由 \(T\le B\) 得 \(a/b>\rho/2\)，从而
\[
b^2F<\frac{2HT}{B},\qquad 4b^2F<T.
\]
于是 \(|\rho-a/b|<1/(2b^2)\)。由 Legendre 的连分数判据，\(a/b\) 必为收敛分数。逐一核验分母不超过 \(\lfloor\sqrt{2HT/B}\rfloor\) 的收敛分数即可，运算次数是 \(O(\log T)\) 次欧几里得步。

对原数
\[
C=\frac{3^{540}+5^{270}+7986363-3^{113}-5^{200}}{441\cdot39929},
\quad u=2370,\quad M=C-u^2,
\]
原取向同余给出 \(|Y|\ge L\)，而
\[
B^2+4=\frac{(Y^2+(u-1)^2)(Y^2+(u+1)^2)}{M}\ge L^4/M.
\]
字面整数比较给出 \(B>2^{1245}\)。因此任一预算命中必须满足
\[
T>B/(2H)>2^{837},\qquad b\le2^{204}.
\]

### 小误差可以保证，联合预算不能

实际上，取 \(m=\lfloor\sqrt T\rfloor\)，Dirichlet 逼近给出 \(1\le b\le m\) 及 \(|bB/T-a|\le1/(m+1)\)，所以 \(F<5\)，即 \(F\le4\)。联合预算的难点是 \(abF\)。

取任意正的 \(6\) 的倍数 \(j\)，设 \(x=F_{j+1},y=F_j\)，这里 \(F_j\) 是 Fibonacci 数。令
\[
\eta=x+iy,\qquad Q=(3x+2y)+i(2x+y).
\]
Cassini 恒等式给出 \(\det(\eta,Q)=2\)。记 \(T=N\eta,\ V=NQ,\ B=\operatorname{Re}(\bar\eta Q)\)，则
\[
TV=B^2+4,\qquad T,V\ \text{均为奇数},\qquad \gcd(T,V)=1.
\]
确切地，令 \(B_0=B-2T\)，有 \(B_0^2=5T^2-4\)、\(V=9T+4B_0\)，所以 \(\gcd(T,B_0)=1\) 即推出互素。同时，\(b=y/2,\ a=x+y/2\) 给出 \(bQ-a\eta=-1\)，误差范数正好为 \(1\)。

然而，对**所有**正整数 \(a,b\)，都有 \(abF>T/14\)。令 \(c=a-2b\)，则
\[
F=T(c^2+5b^2)-2cbB_0.
\]
若 \(c\le0\)，立即有 \(F\ge5Tb^2\)。若 \(c>0\)，则 \(F>T(c-\sqrt5 b)^2\)。在 \(1\le c/b\le4\) 内，利用 \(|c^2-5b^2|\ge1\) 和 \((c+\sqrt5 b)^2<14cb\)，得到 \(abF\ge cbF>T/14\)。在该区间外，\(|c-\sqrt5 b|>b\)，界更强。

取 \(j=900\) 即超过字面 \(B\) 的必要高度门，且任何比例都超出 \(H=2^{407}\)。这族控制满足互补积、奇性、互素性和精确行列式。它未施加原图的 \(\pi\eta Q=\omega(r+iY)(s+\epsilon iY)\)。因此，若要从连分数走到全图排除，下一条必需的输入是**从这条原图乘积恒等式导出额外的收敛分数约束**。

### 标准库复验

实跑输出如下。小正控沿用上一轮的真实四次图点 \(Y=4,\ B=101,\ T=13\)。

```text
literal B > 2^1245; any budget hit T > 2^837, b <= 2^204
small hit (1, [(8, 1, 1)])
Fibonacci 1250 1252 203 []
```

Replay the literal bounds and positive/obstruction controls with `python3 -I -S -B verify.py`.
