# 把点配成四对或五对

在 [SIX](SIX.md) 中保留同一乘积，再增加一至两对。这样 $p/H$ 接近 $\sqrt f$ 时不必直接用全部移位类之和，可以用 [SHIFT_MOMENTS (W3)](SHIFT_MOMENTS.md) 的四交偏差。下文 $H$ 为长阶，$f$ 为短阶，符号 $A,B,a,t,S,E$ 沿用 [MOBIUS §2](MOBIUS.md)。

## 1. 把有序点对计数送入各移位类（P-NTAIL-301 · PROVED）

设 $f\ge64,\,p>2f^2,\,2\le j<p$。设 $L_j$ 及其规范化的有序移位和陪集类如 [SHIFT_MOMENTS §2](SHIFT_MOMENTS.md)。以下用 $c$ 指类，$L_c$ 指它的大小。对任意 $F>0$，有
$$
 \begin{split}
 \frac{E^{2j+2}}{f^j}
    &\le j(j+1) f^{j+1}+2F f^{j+1}
          +2^{j+3}\sum_{L_c>F}L_c
             +8 f^{1/3}\sum_{L_c>F}m_c\sqrt{L_c},\\
     \sum_c m_c&\le f^{j+1}.
 \end{split}                                                      \tag{M1}
$$
这里 $m_c$ 是下述非退化参数组产生该类的个数。特别地，当每类都至多 $D_*$ 时，最后一项至多 $8 f^{j+4/3}\sqrt{D_*}$。

**证明。** 如 [SIX §2](SIX.md)，令 $r(v)$ 为 $S$ 中乘积为 $v$ 的有序对数，$\sum_{v\in B} r(v)^{j+1}\ge E^{2j+2}/f^j$。把点依次配成
$$
               (zw,dw/z),\qquad z=1,x,y,z_3,\dots,z_j ,
$$
其中 $w,d,x,y,z_3,\ldots,z_j\in B$，第一对定下 $w,d$。记 $u_z=z+d/z$。有两个 $u_z$ 相同的参数至多 $2\binom{j+1}2 f^j$ 组（不含 $w$），因为两参数相同或乘积为 $d$。每组至多 $f$ 个 $w$。

剩下的每组用 [SIX (S1)](SIX.md) 中的 $R=R_i,\ i=(d,x,y)$，以及
$$
       M(Z)=R\frac{Z-u_y}{Z-u_x},\qquad T_i(w)=M(Z_d(w)),\qquad
                   \kappa_z=M(u_z)\quad(z\ne x).
$$
$\kappa_y=0,\kappa_1=1$，其后按 $z_3,\ldots,z_j$ 排列。它们互异且不等于 $R=M(\infty)$。若全部配对命中，则
$$
             T_i(w)-\kappa_z=(R-\kappa_z)F_z(w)/F_x(w)
                              \ \in\ (R-\kappa_z)A .
$$
因此每组参数指定一类 $c$，其中 $R$ 本身也是成员。写 $V_c$ 为同一类中的命中总数。由于每个像至多两个原像，$V_c\le2m_c L_c$。同类内固定 $i$ 时，余下每个 $z$ 由 $\kappa_z$ 定下 $u_z$，至多两种。因此对每组参数，(S2) 的例外现在最多 $16\cdot 2^{j-2}$ 组。按 (S3) 及原像数作 Cauchy 如 (S6) 得
$$
          V_c^2\le L_c(2^{j+3}V_c+64 f^{2/3}m_c^2),\qquad
          V_c\le2^{j+3}L_c+8 f^{1/3}m_c\sqrt{L_c}.
$$
小类用逐点界，大类用后式，得到 (M1)。

## 2. 在长阶接近短阶平方处的连续范围（P-NTAIL-302 · PROVED）

给定 $0<\sigma\le 1/100$。若
$$
   \log f\ge256/\sigma,\qquad
     f^{\,2-\sigma/100}\le H\le f^{\,2+\sigma/100},
                    \qquad p\ge H f^{\,1/3+\sigma},
$$
则对任意非零目标
$$
                     \boxed{\quad E\le f^{\,1-\sigma/30} .\quad}    \tag{M2}
$$
对任意具有相应阶的乘法子群成立，不要求 $\gcd(H,f)$ 小。全部陪集系数和目标在同一个 $S$ 内固定。

写 $H=f^a,\ p=H f^\beta$，则 $1.9999\le a\le2.0001$。若 $\beta\ge0.8$，用 [SIX (S4)](SIX.md)，因 $8/9+a/12-1/16<1-\sigma/30-0.001$，因子 7 已可吸收。在余下范围取
$$
                 F=f^{1-\sigma},\qquad Q=(p-1)/H.
$$
只用 $j=3$ 或 4。所有这些类都受三移位的上界 $D_3$ 控制。由 [SHIFT_MOMENTS (W1)](SHIFT_MOMENTS.md)
$$
   L_c\le D_3\le96 f^{4/3-\sigma},
$$
因为 $3a/5\le1.201$ 且 $a-2\beta\le4/3-1.99\sigma$。证明以下不等式就够了，
$$
          \sum_{L_c>F}L_c\le10^{10} f^{j+2-0.01}                 \tag{M3}
$$
其中三段分别选定 $j$，取和时计全部规范化移位类。用 (M1) 即得
$$
         E^{2j+2}\le 2\cdot10^{12} f^{2j+2-\sigma/2}
                   \le f^{2j+2-\sigma/3},
$$
最后一步用 $\sigma\log f\ge256$。因 $2j+2\le10$，得到 (M2)。

### 2.1 $\beta\le0.49$

取 $j=3$。总和至多 $p^2\le f^{4.9802}$。

### 2.2 $0.51\le\beta<0.8$

取 $j=3$。由 $Q=(p-1)/H$ 有 $\mu_3\le 2f^{a-2\beta}\le2f^{0.981}<F/2$。大类上 $L_c\le4(L_c-\mu_3)^2/F$。用 (W2)，总重至多 $400p^2/F\le400 f^{4.611}$。

### 2.3 $0.49\le\beta\le0.51$

这里换 $j=4$。$\mu_4\le2 f^{a-3\beta}\le2f^{0.531}$，故 $F\ge8\max(3,\mu_4)$。用 (W3)，其中
$$
           D_3\le96 f^{1.201},\qquad
           D_3^3p^2\le96^3 f^{8.625},\qquad
           p^5/Q^{12}\le p^5/Q^8\le 256 f^{5a-3\beta}
                          \le256 f^{8.531}.
$$
所以 (M3) 左侧至多
$$
                4(1000\cdot96^3+33\cdot256) f^{8.625-2.97},
$$
满足 (M3)。这里没有在 $\beta=1/2$ 使用三移位方差给不出的节省。

## 3. 直接接合（P-NTAIL-303 · PROVED）

在 [MOBIUS §3](MOBIUS.md)、[SIX §3](SIX.md) 的共同判据中，可再加入全部
$$
   \Lambda=\log\log f\ge90000,\qquad z_p\ne0,\qquad
      H\ge f^{\,2-9/\Lambda},\qquad p\ge H f^{\,1/3+900/\Lambda} . \tag{M4}
$$
所有 (V6)、(S7)、(M4) 标签合计小于 $2^{-100}$，任一有限面板、四类各自、全部先前固定目标，按任意完整素数块顺序且每轮条件密度至多 2。先取走 (V6)(a)，故 $H\le f^{2+6/\Lambda}$。置 $\sigma=900/\Lambda$，则 $e^\Lambda\ge256/\sigma$，(M2) 给 $E\le f^{1-30/\Lambda}$。回退到完整 Haar 后乘 $I(D)$，实际费用至多 $f^{(3+6/\Lambda)/\Lambda} f^{-2-21/\Lambda}\le f^{-2-2/\Lambda}$。逐 $f$ 仍只用一次 $6f$ 的原生素数数目，同一积分上界不变。没有给整线使用 (M2)，没有在任一未补全的低位纤维上测试 (M2)，也不由此改变 (9)。

## 4. 重放

`python3 -I -B -S code/more_pairs.py`。辅助式和反演分别见 [SIX §4](SIX.md)、[SHIFT_MOMENTS §4](SHIFT_MOMENTS.md)。本次用有理数核三段端点与 (M1) 后常数。另对四个素数上两种长群、两个非零目标，逐项枚举 $j=3,4$ 所有参数组。八点的非退化命中数 46368，十点 84480；退化分别为 256479、2504203。核乘积矩的精确计数、各平移类、每组原像数和 Cauchy 平方和。小模型使用小群，意在测试代数步骤，不承担大尺度参数范围证明。
