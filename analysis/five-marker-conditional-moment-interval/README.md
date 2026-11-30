# Certify five-row conditional convex refund with rectangular collision moments

This extends the conditioning framework in [#1185](https://github.com/Samsen879/a303656/pull/1185) and partitions in [#1186](https://github.com/Samsen879/a303656/pull/1186). It is not an aggregate-density improvement.

**五个原生长行可以同时条件化，并用有限碰撞和给出严格的误差区间。** 对种子 `566731091`，每行只分两桶，共 32 个联合桶，就能将完整五行凸扣量夹在
\[
\frac{1417258926}{10^{15}}
\;\le\;E\psi(R)\;\le\;
\frac{3062106442}{10^{15}}.
\]
计算保留同一批活指数地址，只枚举桶和地址碰撞。五行共有 `642014289883` 个逐点目标组合，复验无需遍历它们。这个区间针对原种子的有限五行证书，未重跑选择器或更新整数例外上界。 [原五行证书](https://github.com/Samsen879/a303656/pull/367) · [原凸扣量接口](https://github.com/Samsen879/a303656/pull/1174)

### 任意矩形分支的误差证书

固定种子及其原胜出相位。设活指数地址 \(\lambda\) 的概率权为 \(w_\lambda\)，五个实际读取为 \(a_i(\lambda)\)，令 \(d=\prod_i(1-1/p_i)\)。原归一化存活量是
\[
R(t)=d^{-1}\sum_\lambda w_\lambda
       \prod_i\mathbf1_{t_i\ne a_i(\lambda)} .
\]
考虑一个矩形叶 \(C=\prod_i C_i\)。它可以来自固定分桶，也可以来自依赖已揭示桶的自适应树，只要每个叶仍是矩形。条件于该叶，**目标**在各 \(C_i\) 上独立均匀，所有行仍读取同一个 \(\lambda\)。

写 \(s_i=|C_i|\)、\(I_i(a)=\mathbf1_{a\in C_i}\)。一阶矩直接用因子 \((s_i-I_i(a))/s_i\)。二阶矩的双地址因子分子有精确分解
\[
s_i-I_i(a)-I_i(a')+I_i(a)\mathbf1_{a=a'}
=\underbrace{s_i-1-I_i(a)}_{\text{左地址}}
 +\underbrace{1-I_i(a')}_{\text{右地址}}
 +\underbrace{I_i(a)\mathbf1_{a=a'}}_{\text{同读数}}.
\]
展开后至多 \(3^r\) 项。每项只需按「同读数」那些行的读取值分组，再把各组的左、右权重和相乘。用哈希分组时，每叶需 \(O(r3^r N)\) 次算术与分组操作，\(N\) 是活地址数。模数连乘只用于整数归一化。单点桶可先删去与其目标命中的地址，保留原权和归一化，再展开其余行。对于 \(s_i\ge2\) 的行，上式三项均非负。

设由此得到 \(\mu_C=E(R\mid C)\)、\(v_C=\operatorname{Var}(R\mid C)\)。可用以下叶内上界，其中 \(\pi_i\) 是同一活地址权下的边际读取概率：
\[
U_C=d^{-1}\left(1-\max_i\min_{y\in C_i}\pi_i(y)\right).
\]
完整凸扣量在叶上的精确误差满足
\[
0\le E(\psi(R)\mid C)-\psi(\mu_C)\le c_C v_C,\qquad
c_C=\frac{\psi(U_C)-\psi(\mu_C)-\psi'(\mu_C)(U_C-\mu_C)}
            {(U_C-\mu_C)^2}.
\]
若 \(U_C=\mu_C\)，则 \(v_C=0\)，误差取零。证明来自积分 Taylor 公式。原 \(\psi\) 的二阶导在 \(b\) 以下为零，在 \(b\) 以上为 \(2/(\ell b^2)-2/z^3\)，因此其二阶余商随右端点单调。对叶内任意 \(R\le U_C\)，在 \(\mu_C\) 展开的余商至多是上式 \(c_C\)。这也给出一个精确停门：**凡 \(U_C\le b\) 的叶，完整扣量为零，可以停止细分。**

对所有叶按实际桶大小的乘积作**精确权重**求和即可。这个证书允许五行一起处理，也允许只展开选定分支。它依赖当前有限活地址及桶内事实，没有使用统一收敛尾。

### 原生结果与对照

在固定相位 \((0,5)\) 下，按每行实际边际命中数排序并作近半二分。原生提升共有 9,387 个活地址。复验得到：

| 量 | 定向整数读数 |
|---|---:|
| 完整五行方差 \(\times10^{12}\)，向下 | 75217915 |
| 32 桶投影方差 \(\times10^{12}\)，向下 | 51574917 |
| 32 桶凸扣量 \(\times10^{15}\)，向下 | 1417258926 |
| 用全局曲率得到的未揭示扣量上界 \(\times10^{15}\)，向上 | 4240589375 |
| 用逐叶余商得到的未揭示扣量上界 \(\times10^{15}\)，向上 | **1644847515** |
| 完整凸扣量上界 \(\times10^{15}\)，向上 | **3062106442** |

逐叶证书比同一分桶的全局曲率误差界小约 **61%**。另外在一个真实 \(2^5\) 子矩形上，用逐目标直接枚举复核了两个条件矩，完全相等。全局方差和逐叶二阶矩也按 tower 作了精确交叉核对。

### 可运行复验

`OPENBLAS_NUM_THREADS=1 python3 -B five_rows.py`。NumPy 只用于整数分组。证书使用有理数，并在每个计算叶上核对 `int64` 累加上限。

The entire [exact replay](five_rows.py) handles the physical address support, 32 rectangular leaves, integer overflow guard, and independent direct tiny check.

实跑输出：

```text
75217915 51574917 1417258926 4240589375 1644847515 3062106442
tiny 990385509501 66131527
```

严格范围是**全部五行的有限共同条件化**。该方法仍按叶分别认证，成本随实际选用的叶数增加。没有据此推断完整惯性尾、真实 Boolean 正交余项或新的全局上界。
