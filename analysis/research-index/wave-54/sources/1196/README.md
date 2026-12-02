# Uniform shared-address Haar L² convergence without a final-prime cutoff penalty

This strengthens the moving-cutoff estimate in [#1193](https://github.com/Samsen879/a303656/pull/1193), for the seed-conditioned shared exponent Haar law. It is not an actual-integer Boolean or inverse-moment theorem. The order-of-9 bound uses at most one residue class after fixing the second exponent and the second complete address; it does not posit independent collision rows.

**可以完全去掉 \(U_Z^2\) 的依赖。** 在五行种子条件下，保留同一对共享 Haar 指数，对任意 \(Z\ge Y\ge9\) 有
\[
\boxed{\quad
\|R_Z-R_Y\|_2^2
\ll \frac{(1+\log Y)^3}{s\sqrt Y},
\quad}
\]
其中 \(s>0\) 是种子活指数的原始 Haar 质量，隐含常数绝对，**与最终截止 \(Z\) 无关**。因此该局部轮廓在 \(L^2\) 中收敛。证明使用二地址的真实联合碰撞，容许任意共享阶。 [原五行种子及选择器](https://github.com/Samsen879/a303656/pull/367)

### 量词与二地址公式

固定实际种子的五个读数及一个胜出相位 \((c_0,d_0)\)。令 \(\mu\) 为 \((u,v)\) 在五行存活事件上的条件 Haar 律。取任意惯性素数集合 \(\mathcal P\)，其中各素数至少为 7，并排除已固定目标的五个种子素数。令 \(R_Z\) 为集合 \(\mathcal P\cap[7,Z]\) 上归一化的避根质量：
\[
R_Z(t)=\int\prod_{\substack{p\in\mathcal P\\p\le Z}}
\frac{\mathbf1_{t_p\ne \lambda_p(u,v)}}{1-1/p}\,d\mu(u,v),
\qquad
\lambda_p(u,v)=3^{c_0}9^u+5^{d_0}(5^{18})^v\bmod p .
\]
目标 \(t_p\) 独立均匀，指数在所有行共享。沿目标过滤有 \(E(R_Z\mid\mathcal F_Y)=R_Y\)。

在两个独立抽取的**完整地址**上，写 \(I_p\) 为该行读取相等的指示，\(\gamma_p=p/(p-1)^2\)。逐目标积分给出精确二阶矩
\[
E R_Z^2=\iint \prod_{\substack{p\in\mathcal P\\p\le Z}}
[1+\gamma_p(I_p-1/p)]\,d\mu\,d\mu .
\]
按新增素数 \(p\) 逐项取差。旧乘积非负且至多为 \(\prod_{q\ {\rm old}}(1+\gamma_q I_q)\)，故该步的能量增量至多为
\[
\gamma_p\sum_{d}\gamma(d)\Pr(I_p=1,\ I_q=1\ \forall q\mid d),
\]
其中 \(d\) 遍历旧素数的平方自由乘积，\(\gamma(d)=\prod_{q\mid d}\gamma_q\)。这里先保留了同一对地址的混合项，再作上界。

令 \(r_m=\operatorname{ord}_m9\)，并置 \(r_1=1\)。固定第二个完整地址及第一个地址的第二指数，联合碰撞模 \(m\) 要求第一个地址的第一指数落在至多一个模 \(r_m\) 的余类。对第一个地址施加种子条件只损失 \(1/s\)。因此上式至多为
\[
\frac{\gamma_p}{s}\sum_d\frac{\gamma(d)}{r_{pd}}
\le
\frac{\gamma_p}{s}\int_{r_p}^\infty
     \frac{B(t)}{t^2}\,dt,
\qquad
B(t)=\prod_{\substack{q\ge7\\ r_q\le t}}(1+\gamma_q).
\]
最后一步用了 \(r_{pd}=\operatorname{lcm}(r_p,r_d)\)。积分展开后，只有 \(r_d\le t\) 的项参与，其全部素因子的阶也至多为 \(t\)。这一步可以直接放开旧素数的截止。

### 支付全部未展开行

对 \(t\ge2\)，有明确上界
\[
B(t)\le B_0(\log t)^3,\qquad
B_0=e^{9/2}(3/\log2)^3.
\]
阶至多为 \(t\) 的素数都整除 \(\prod_{j\le\lfloor t\rfloor}(9^j-1)\)。其中超过 \(t^3\) 的素数，倒数和至多为
\[
\frac{\lfloor t\rfloor(\lfloor t\rfloor+1)\log9}{6t^3\log t}<1.
\]
其余素数用 \(\sum_{q\le x}1/q\le 2+2\log(\log x/\log2)\)，这一界由阶乘估计 \(\sum_{q\le x}(\log q)/q\le2\log x\) 分部求和得到。再用 \(\gamma_q\le 3/(2q)\)，即得 \(B(t)\) 的界。

积分不超过 \(B_0(\log r_p+2)^3/r_p\)。另一方面，对整数 \(P\ge9\)，
\[
\sum_{P\le p<2P}\frac{1}{p r_p}\le\frac2{\sqrt P}.
\]
证明是将阶 \(j\le\lfloor\sqrt P\rfloor\) 的素数按 \(j\) 分组。每组至多有 \(j\log9/\log P\) 个，来自其乘积整除 \(9^j-1\)。更大的阶直接用 \(1/r_p\le1/\sqrt P\)。

将以上各步相加，并用鞅正交关系 \(\|R_Z-R_Y\|_2^2=ER_Z^2-ER_Y^2\)，得到可直接计算的统一上界
\[
\frac{3B_0}{s\sqrt Y}
\sum_{j\ge0}2^{-j/2}
       \bigl(\log(2^{j+1}Y)+2\bigr)^3 .
\]
该级数是几何权乘三次多项式，给出首段所述量级。若分桶树 \(\mathcal T\) 只读保留行，前一轮的分桶误差可直接和此尾界拼接：
\[
\|R_\infty-E(R_\infty\mid\mathcal T)\|_2^2
=\|R_\infty-R_Y\|_2^2+
  \|R_Y-E(R_Y\mid\mathcal T)\|_2^2.
\]

### 原生精确复验

以下脚本重建 `566731091` 的胜出相位和 9,387 个活地址，逐子集核对阶上界，再比较每步能量增量、保留联合碰撞的正上界、以及阶上界。43 与 127 的联合碰撞率约为单行碰撞率乘积的 10.47 倍，提供了原生的独立性反控。

The complete [native exact replay](uniform_haar_tail.py) runs with `python3 -I -S -B uniform_haar_tail.py`.

实跑输出。能量增量向下取整，两个上界向上取整，尺度均为 \(10^{12}\)。

```text
43 62731364 629624789 1363334298
127 8881296 71913907 152768366
211 826044 23518190 54969581
631 102448 2623867 6150103
883 2676761 3964882 21878052
orders [21, 63, 105, 315, 63]
43,127 shared 23641/9790641 22112180105/95856651190881
```

该结论只覆盖种子条件下的共享 Haar 避根轮廓。它留下极限轮廓的严格正性、逆矩尾和实际整数 Boolean 转移；没有据此更新例外上界。
