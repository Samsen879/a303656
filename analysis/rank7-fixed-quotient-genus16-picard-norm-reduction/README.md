# Reduce the fixed quotient's rational-function norm to a genus-16 divisor class

**同一个固定 \(J\) 的全局问题，已精确归约为一个亏格 16 曲线上的除子类检验，加上原 \(C\) 的两平方条件。** 另一个可核验的结果是：对这个 \(J\)，把 \(X\) 代入任意有理数所能发现的障碍，只来自 \(C\) 的惰性素因子。已知的额外素数 863 不产生障碍。**字面 \(C\) 仍为 UNKNOWN。**

### 有理函数解的充要条件

写 \(d=X-t\)、\(F=JG\)，取光滑射影曲线
\[
\mathcal H:\quad y^2=-dF.
\]
对固定 \(J\)，脚本在模 11 验得右侧为平方自由的 34 次多项式，故 \(\mathcal H\) 的亏格为 16。设 \(K=\mathbb Q(i)\)，\(\sigma\) 为复共轭，\(B\) 是 \(d=0\) 的分歧点。因 \(J\) 首项是有理平方，\(\mathcal H_K\) 的两个无穷远点 \(I_+,I_-\) 被 \(\sigma\) 交换。令 \(T=[B-I_+]\)。则
\[
\boxed{
P^2+Q^2+dD^2=F\text{ 在 }\mathbb Q(X)\text{ 中可解}
\iff
\begin{cases}
C\text{ 是两整数平方和},\\
T\in(1-\sigma)\operatorname{Pic}^0(\mathcal H_K).
\end{cases}}
\]

**证明。** 考虑四元型 \(q=\langle1,1,d,-F\rangle\)，判别式为 \(\delta=-dF\)。\(q\) 在基域上各向同性，当且仅当它在判别式扩域中各向同性。为证反向，若各向同性向量写成 \(v+w\sqrt\delta\)，则 \(v,w\) 正交，且 \(q(v)=-\delta q(w)\)。若基域上的 \(q\) 各向异性，这两向量给出一个判别式类为 \(-\delta\) 的非退化二元子型，其正交补的行列式类为 \(-1\)，必各向同性，矛盾。

在判别式扩域 \(\mathbb Q(\mathcal H)\) 上，四元型化为 \(\langle1,1,d,d\rangle\)，故条件等价于 \(-d\) 是从 \(K(\mathcal H)\) 下来的范数。基域上的三元型 \(\langle1,1,d\rangle\) 在排序 \(X>t\) 下正定，因此四元型的各向同性确实给出所需的表示。

又有
\[
\operatorname{div}(-d)=2B-I_+-I_-.
\]
范数见证的除子必为 \(B-I_++(1-\sigma)E\)。反之，任何与其共轭相加为零的整除子都可写成 \((1-\sigma)E\)，并可减去 \(B\) 的倍数以令 \(E\) 为零次。因此恰在所述 Picard 条件下，可以先得到 \(w\bar w=c(-d)\)。在 \(B\) 处用 \(y\) 作参数，读得
\[
c=F(t)\,\mathrm N_{K/\mathbb Q}\big((w/y)(B)\big).
\]
故可消去常数 \(c\)，当且仅当 \(F(t)\) 是有理高斯范数。已知 \(J(t)\) 和 \(441\cdot39929\) 都有整数高斯范数证书，所以这又恰等价于 \(C\) 是两平方和。

这里 \(T\) 是反不变类。由 Mordell–Weil 有限生成性，检验可落在有限商
\[
\operatorname{Pic}^0(\mathcal H_K)^-/(1-\sigma)\operatorname{Pic}^0(\mathcal H_K),
\]
因为分母群包含反不变子群的两倍。我没有计算该商的生成元，也没有判定 \(T\) 的类。

### 所有有理标量代入的精确范围

对于**这个固定 \(J\)**，每个 \(x\in\mathbb Q\) 都有有理标量表示，当且仅当每个惰性 \(p\mid C\) 同时满足
\[
v_p(C)\equiv0\pmod2,\qquad
\left(\frac{J(t)G'(t)}p\right)=1.
\]
必要性分别来自 \(x=t\) 和第一深度 \(x=t+p\)。充分性可逐位置核验：

- 实数、2、3、7 使用同一 \(J\) 的已有证书。分裂奇素数处 \(-1\) 是平方，三元型各向同性。
- 对其它惰性素数，\(\gcd(U_0,V_0)=2\cdot21^8\)，所以在 \(v_p(x-t)>0\) 时 \(J(x)\) 是单位。若 \(p\nmid G(t)\)，目标是单位范数。若 \(p\mid G(t)\)，它是 \(C\) 的因子，且 \(G'(t)\) 是单位。令 \(e=v_p(C)\)。深度小于 \(e\) 时，奇深度恰由上面的二次字符控制；深度等于 \(e\) 时，因 \(e\) 为偶数，三元型各向同性；深度大于 \(e\) 时，目标具有偶赋值。
- 非正深度中，偶深度仍由各向同性处理。负奇深度一般由 \(JG\) 的平方首项控制。唯一额外惰性首项素数来自 \(\gcd(U_3,V_3)=4\cdot863\)。在 863 处，深度 \(-1\) 由 \(d(W^2+Z^2)\) 主导，使目标具有偶赋值；深度至多 \(-3\) 的奇数处由平方首项重新主导。脚本核验了这两支所需的单位条件。

于是 Hasse–Minkowski 给出各有理标量纤维的结论。它仍留下上述 Picard 类这一项有理函数条件。 [全局域二次型定理](https://doi.org/10.1007/978-3-030-56694-4_14)

**正反控。** 取 \(F_+=49+d(1+d)^2\)，有 \(P=7,Q=0,D=1+d\)，对应范数元是 \((y+i d(1+d))/7\)。取 \(F_-=49+5d+d^3\)，仍有 \(F_-(0)=49\)，且首项和半轴正性都通过，但 \(d=7\) 处的目标赋值为 1，单位余数为 5，故无解。对这两个平方自由的四次分歧模型，常数条件相同，除子类条件分别通过和失败。

### 标准库复验

Run `python3 -I -B verify.py`.

实跑通过。原数的两个未决项是 \(C\) 的两平方证书，以及固定 \(J\) 对应的亏格 16 除子类关系。

The fixed branch point B is rational and supplies a divisor of degree one, so degree-zero Picard points over K may be used as actual rational divisor classes in the criterion.
