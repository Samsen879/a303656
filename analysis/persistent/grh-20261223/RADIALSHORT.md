# 只读较低模数的方向

## 1. 有正负号的局部因子（P-GRH-98 续，PROVED）

固定 [RADIALGRID (3217)](RADIALGRID.md) 的一行 $q,e$、任一允许的端点集合 $S_{q,e}$。以下使用原 parity 及 (3185)，不需要 GRH。给 $e$ 的每个素数幂 $\ell^k\Vert e$ 定义
$$
 r_\ell=\begin{cases}
 0,&k\ge2,\\
 1/(3\ell-4),& k=1,\ \ell\le31,\\
 1/\ell,& k=1,\ \ell>31.
 \end{cases}                                                        \tag{3230}
$$
$r_\ell$ 是一个局部常数，和素数的低位模数 $r_p$ 无关。对 $v\mid e$，在 $\mathcal R_v$ 上作矩阵
$$
 P_v=\bigotimes_{\ell^h\Vert v}
       \left[(1+r_\ell)\operatorname{Id}
                    -r_\ell\boldsymbol1\boldsymbol1^t\right],
 \qquad |P_v|=\bigotimes_{\ell^h\Vert v}
       \left[(1-r_\ell)\operatorname{Id}
                    +r_\ell\boldsymbol1\boldsymbol1^t\right].          \tag{3231}
$$
局部维数为 $\psi(\ell^h)$，$|P_v|$ 为逐元绝对值，空积为 1。**即使 $h=1$，常数仍按 $k=v_\ell(e)$ 取**。记 $B(v)=B_{q,e}(v)$。有精确公式
$$
     X_{q,e}(S)= j(e)B(e)^t P_e B(e)
                  -\beta(e)\left(\boldsymbol1^t B(e)\right)^2 .       \tag{3232}
$$
确实把 (3217) 中 $f=1$ 加回，固定两端后在每个 $\ell^k$ 的局部矩阵元是
$$
 \beta(\ell^k)+\gamma(\ell^k)
              \left(\mathbf1_{\text{两方向模 }\ell^k\text{ 相合}}-1/\psi(\ell^k)\right).
$$
相合为 $j(\ell^k)$。不合时，依 (3230) 的三行分别为 $0,-1/4,1/\ell-1/2$，都是 $-r_\ell j(\ell^k)$。各素数相乘再扣掉 $\beta(e)$，即得 (3232)。它保留 (3199) 每个约数的正负号，不把约数之间的相消当成逐行相消。

### 1.1 丢掉一部分层时的矩阵

$v=e$ 时直接用 $L_v=P_v$。对真约数 $v$ 置
$$
 \rho=\max\left(\{r_\ell:\ell\mid e,\ \ell\nmid v\}\cup\{0\}\right),\qquad
 L_v=\frac{1-\rho}{2}P_v+\frac{1+\rho}{2}|P_v|.                      \tag{3233}
$$
给定未提升的两个方向，$P_e$ 的矩阵元不超过它们约到模 $v$ 后 $L_v$ 的矩阵元。若保留了某素数但只留部分幂次，$r_\ell=0$，故当该处已不相合时二者都为 0。保留层均相合或某些完整一次层不合时，设保留乘积为 $b$。被省略的部分只可能让 $b$ 乘一个介于 $-\rho$ 和 1 的数，因为得到负号至少要有一个未读的负因子。故上界是 $\max(b,-\rho b)$，恰为 (3233) 的矩阵元。始终 $\rho\le1/5$。

两种 (3231) 都正半定。在局部常向量上的特征值分别是 $1-(\psi(\ell^h)-1)r_\ell$ 和 $1+(\psi(\ell^h)-1)r_\ell$，在正交补上分别是 $1+r_\ell$ 和 $1-r_\ell$。第一项非负是因为 $r_\ell>0$ 时 $k=h=1,\ \ell r_\ell\le1$。于是 $L_v$ 亦正半定，且对角为 1。令 $\bar L_v$ 是每行均值，定义
$$
 \Lambda_e(v)=\prod_{\ell^h\Vert v}
               \frac{\psi(\ell^h)}{1+(\psi(\ell^h)-1)r_\ell}.
$$
对所有 $v$，
$$
       \frac{\beta(e)}{j(e)}=\bar L_e\le \bar L_v
                        \le \frac1{\Lambda_e(v)}.                    \tag{3234}
$$
第一等号可对 (3232) 的局部式取均匀方向。第一不等号来自逐对比较和均匀方向投影仍均匀。最后用 $|P_v|$。对 $v=e$ 的有符号 $L_e$ 也成立。

给 $S_{q,e}$ 上的质量 $m=\sum a_p$，记 $B^\circ(v)=B(v)-m\boldsymbol1/\psi(v)$。由 (3232)–(3234)，
$$
 \begin{split}
 X_{q,e}(S)&\le
 Z_{q,e}(S;v)+\big(j(e)\bar L_v-\beta(e)\big)m^2,\qquad
 Z_{q,e}(S;v)=j(e) B^\circ(v)^t L_v B^\circ(v),\\
 0&\le Z_{q,e}(S;v)\le j(e)(1-\bar L_v)m^2\le\eta(e)m^2.           \tag{3235}
 \end{split}
$$
因为常向量为特征向量，交叉项为零。每个点质量的中心化向量在此核下有相同的范数 $\sqrt{j(e)(1-\bar L_v)}$，故可用三角不等式。**上行包含新增平均，不能只留 $Z$。** 若 $v=e$，平均补项为零。

## 2. 模数上限（P-GRH-98 续，PROVED）

给定实数 $T>1$，按从大到小将 $e$ 的素因子逐个放入 $v$，计入重数，第一次 $\Lambda_e(v)\ge T$ 就停止，所有因子都已放入时也停。此选择只依赖 $e,T$。于是
$$
        v\le\max(P^+(e),4T^2),\qquad
        0\le j(e)\bar L_v-\beta(e)\le j(e)/T .                       \tag{3236}
$$
确实一次局部因子的代价 $\Lambda_e(\ell)$ 至少 $(\ell+1)/2$，其后每增一幂乘 $\ell$。若只取一个因子，模数界显然。否则令 $w$ 是末次之前的值、$a=\omega(w)\ge1$、$\ell$ 为最后一颗因子。则 $w\le2^a\Lambda_e(w)<2^aT$。已有一个素因子至少为 $\ell$，其余不同素数各付至少 2，故 $2^{a-2}\ell\le\Lambda_e(w)<T$。两式相乘得 $w\ell<4T^2$。若 $v<e$，第二个结论用 (3234)，否则用等号。全程不需要关于方向分布的假设。

### 2.1 所需的真方向检验

每颗只需在模 $v$ 的层上求方向，深度在各 $\ell$ 独立决定。具体地令 $\nu=v_\ell(C)$，由 $h,g$ 可知。也可从 $i=1$ 起测试两个数 $9^{M/\ell^i},25^{M/\ell^i}$ 模 $p$ 是否均为 1，直到第一次不同时为 1 或 $i=v_\ell(M)$。前面连续相同为 1 的层数就是 $\nu$，因 $D\mid M/\ell^i$ 等价于 $\ell^i\mid C$。令 $\ell^h\Vert v$，则 $e\mid r$ 保证 $h+\nu\le v_\ell(M)$。给任一模 $\ell^h$ 的原始向量 $(x,y)$，方向检验是
$$
         9^{\,x M/\ell^{h+\nu}}
                         =25^{\,y M/\ell^{h+\nu}}\pmod p .            \tag{3237}
$$
因为两个底数的 $D/\ell^h$ 次幂的阶都整除 $\ell^h$，同取 $C/\ell^\nu$ 次幂是可逆的。局部结果按 CRT 合并。故 (3236) 限制**方向空间**，并不把 (3237) 的 $\ell^{h+\nu}$ 或原来的 $e$ 也限到 $4T^2$。若 (3237) 以后改用 Kummer 域估计，需另核其根分母。

### 2.2 有限检验及重放

从本目录执行
~~~sh
python3 -I -B -S code/radialshort.py check | cmp - code/receipts/radialshort_check.txt
bash code/radialrows.sh 1024 1025 3 1
python3 -I -B -S code/radialshort.py real | cmp - code/receipts/radialshort_real.txt
~~~
[局部检验](code/receipts/radialshort_check.txt) 逐个奇数 $3\le e<4096$ 做 10107 次矩阵元核对，14329 个 $(e,T)$ 中 7647 个选出真约数，检查 17776 个局部常分量及其正交补组合。相同 $e,T,c$ 下有 21630 次 (3233) 比 $|P_v|$ 严格省。另对小 $e$ 用相合集合的直接求和核行均值。

[真素数比较](code/receipts/radialshort_real.txt) 取 [RADIALTEST §1.3](RADIALTEST.md) 首块全部活跃记录中的 $q=101,127,211,241$。共 1219 颗，180 颗 $C>1$，7014 次局部幂次核对，88 次需先去掉 $C$ 中的幂次。按第二大幂深度查 (3237)，与使用 $D$ 的幂次比较；遍历全部 241920 个不重复异对，其中 197004 个 $c<z$。表中给出以 (3235) 上行整个右端代左端，在这四轮合计 (3218) 的**新增平方费用**，每个数为 $10^{21}$ 倍的上整。每列一对整数，前为 (3233)，后为在 $v<e$ 时换成 $|P_v|$，$v=e$ 时两边都照用 $P_e$。
$$
\begin{array}{r|r|r|r}
 T&01&10&11\\\hline
 8&(107790,249335)&(1236260,2218914)&(852017,1494822)\\
 32&(47418,122795)&(423206,900340)&(268809,571800)\\
 128&(6846,12052)&(63290,123655)&(42256,78515)\\
 512&(4964,7587)&(28641,52670)&(14396,26499)\\
 2048&(292,1121)&(4270,9306)&(3121,6211)\\
 8192&(41,60)&(890,2174)&(703,1890)
\end{array}                                                         \tag{3238}
$$
确实对每个 $e\mid z,\ e>1$，先按有理数取 $j(e)$ 乘两个矩阵元之差，求和后乘 $2a_pa_{p'}$。同向对和自项差为 0。每对合价先向下和向上到 $2^{-150}$，汇总再向外取整，完整区间见收据。两项重放均两次相同。这里比较的是**逐对替换**，下面若以统一均值界再放大，不允许用 (3238) 的数值代替。
