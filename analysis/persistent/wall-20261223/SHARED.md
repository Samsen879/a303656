# 当两阶缺少不同的因子时怎样付实核费用

## 1. 一窗的三个选择（P-WALL-45 · PROVED）

以 [WALL §1](WALL.md) 的原生或相对标签，按 [EXCESS (X1)](../n-tail-20261213/EXCESS.md) 揭示。可用任意更大有限面板，固定任一 parity 和任意 targets。$P$ 是各轮给定任一过去时新块密度至多 $(1-\delta_q)^{-1}$ 的同一份历史。对本批成员，$t_q$ 表示本轮各标签的实际新块命中比例之和，不含同轮其它成员。以下常数有效。

设 $X=2^k,\ V=\log X\ge2,\ 0<\epsilon\le.001$。对 $(X,2X]$ 中每个选中标签记
$$
 n=(p-1)/2,\quad K=hg,\quad D=[h,g],\quad q=P^+(D),\quad
 Q=\log_X q,\quad \lambda=\mathbf1_{q\mid (h,g)}.
$$
令 $s\in[0,1]$ 可随标签变。假设
$$
   D\ge X/(2V),\qquad K\ge X^{2-s}/(4V^2),\qquad
           \omega(n)\le3\log V.                                   \tag{Y1}
$$
$\omega(n)$ 在本篇指不同素因子数。目标为零也用同一组条件。下列三个选择可对**不同子批**分别用，混合时在同一历史下相加。

1. $q\ge V^{40},\ s\le1/2$ 时，
   $\sum_q\kappa_q\mathbb E_P t_q^2\le 20000 V^{-33}$。
2. $1/2<s\le1/2+3Q/4-\epsilon$ 时，
   $\sum_q\kappa_q\mathbb E_P t_q^2\le 20000 V^8 X^{-4\epsilon/3}$。
3. $Q\ge\epsilon$ 且
   $$
             s\le\max\{1/2+Q,(3+\lambda)Q\}-\epsilon              \tag{Y2}
   $$
   时，对每颗的完整命中集作不交分拆，本轮相加比例分作 $t_q=e_q+u_q$。任取整数 $J\ge2$，置
   $$
      B_J=\exp\left(\sqrt{JV}\log(1+JV/\log2)
                       +2JV\log2/\log(JV)\right).
   $$
   则
   $$
   \begin{split}
        \sum_q\mathbb E_P e_q &\le8192 V^5 B_1 X^{-4\epsilon/3},\\
        \sum_q\mathbb E_P u_q^J &\le X(20V^2 B_J X^{-\epsilon/3})^J .
   \end{split}                                                     \tag{Y3}
   $$
   例如 $J=\lceil12/\epsilon\rceil$ 固定时，第二式最终 $\le X^{-2}$。两式均可按二进窗求和。此项服务于**正部**，不声称同样的二阶界。

**P196 测试。** 前两项按 $K^{-2/3}$ 考察时，想得到小的相加二阶费用，价格的衰减幂需超过 $1-Q/2$。取 $K=X^{2-s+o(1)}$，对应 $s<1/2+3Q/4$。下证在 (Y1) 下确能连同所有交叉项做到这一幂。第三项超出的部分需要另一种收费。这里没有把任一条件当作在原生 $S$ 上已知的普遍输入。

## 2. 二阶的整窗求和

两轴补齐到周期 $D$，去掉 $D$ 的完整 $q$ 部后记 $r_p$。则 $r_p\mid m_p=n/q$。同轮不同标号的 $m_p$ 是**不同整数**，至多 $X/q$。对 $d\mid r_p$ 两轴都按模 $d$ 取条件，记新块已积掉的 Haar 条件概率为 $\eta_{p,d}$。使用 [P276 (R3)–(R4)](../n-tail-20261213/RMS_FLOW.md)，这里取更小的统一分母 $Z=\min(D,K^{2/3},p)$，则
$$
              \int\eta_{p,d}^2\le95d/Z^2.                        \tag{Y4}
$$
确实，零目标用 $d/D^2$。非零时原分母至少 $Z$；(R3) 最末项中 $v\le(h,g)=K/D\le K/Z$。这两个原式只用完整环面的乘法子群及陪集、[P225 (C1)–(C2)](../n-tail-20261213/COSETS.md)，故任意局部非零底数的同一证明有效。

同轮任一有序对（含自项），在支撑的并上付一次 inflation 后转 Haar，取 $d=(r_p,r_{p'})$。给定这两轴各自的模 $d$ 余数后，两边剩余低位独立，两个新块早已各自平均，故由 (Y4) 和 Cauchy，实核乘积均值至多
$$
                 95V^2(m_p,m_{p'})/(Z_p Z_{p'}).
$$
每个标签的 inflation 至多 $(4/3)^{3\log V}\le V$，因 $(4/3)^3<8/3<e$。即使还有其它标签改变历史，这里也只需所用素数块上的逐步密度界。第二种选择有 $Q>4\epsilon/3$，故 $Z\ge X^{1+2\epsilon/3}/(4V^2\sqrt q)$，第一种则有 $Z\ge X/(4V^2)$。对 $y=X/q$，
$$
   \sum_{m,m'\le y}(m,m')\le\sum_{d\le y}d\lfloor y/d\rfloor^2
                                      \le 2V y^2.
$$
乘 $\kappa_q\le2$。第一种再用 $\sum_{a\ge V^{40}}a^{-2}\le2V^{-40}$，第二种用 $\sum_{a\le X}a^{-1}\le2V$，常数 $2\cdot95\cdot16\cdot2\cdot2<20000$ 即得。全部自项在双和内。

## 3. 把少量过密的格分出，再对余项取高次

每个标签取 $\rho=qX^{-1-\epsilon/3}\ge1/X$。以下都在原环面作标记，逐个 $d\mid r_p$ 分两轴取余数，共 $G=(h,d)(g,d)=d(d,(h,g))$ 对不同陪集，每格 $N=K/G$，因此 $1/N\le d/D$。目标为零时不标记。其条件比例至多 $d/D$，直接由 (R3) 证明中的零线计数，或由剩余两轴阶的 lcm 为 $D/d$ 得到。

**取 $s\le1/2+Q-\epsilon$ 的一支。** 对非零目标，把点数大于
$$
                  2(1+4N/p)+\rho d N
$$
的格内全部命中点标记。按 [P361 §3.1 (M4)–(M6)](../n-tail-20261213/NATIVE_CLIP.md)，该 $d$ 标出的 Haar 质量至多
$$
          \frac{512G}{\rho^2 d^2 K^2}
                      \le\frac{512}{\rho^2 K^2}
                      \le8192 V^4 X^{-1-4\epsilon/3}.             \tag{Y5}
$$
这里只取该节一颗素数上的任意阈值结论。具体把原文 $Qt$（两轴 $q$ 部的积）记作 $L$，则 $N=Lij$，在 (M4) 取参数 $\rho d\sqrt{LG}\,ij$；(M5) 化为首项。此步不需要其余用到原生整数高度的部分。所有 $d$ 标记取并，与未标记部分分账。$d$ 的种数至多 $B_1$，见 [LIGHT (H5)](LIGHT.md) 前的约数证明，将 $7V$ 改为 $JV$。每颗用实际历史下新块比例的均值，低位付至多 $V$ 的 inflation，再用标号至多 $X$ 颗，得到 (Y3) 首式。余下部分的任一模 $d$ 条件平均至多
$$
             2d/D+8/p+\rho d\le20V\rho d .                       \tag{Y6}
$$
各 $d$ 的格只出现同一个非零 $z_p$。标记取并只会进一步减少各格的余下点数。

**取 $s\le(3+\lambda)Q-\epsilon$ 的一支。** 可不作任何标记。对给定格的非零目标用 (C1) 的单陪集对，比例 $\le5(G/K)^{2/3}+4/p$。由
$$
    G\le d\min\{d,K/(Dq^\lambda)\},
    \qquad (G/K)^{2/3}\le d(KDq^\lambda)^{-1/3}\le2V\rho d,
$$
同样得到 (Y6)。第一式因 $q\nmid d$，第二式用 $\min(d,u)^2\le du$。两支可在同一轮内共存。

**反向积分。** 把 $u_q^J$ 展成有序元组，允许重复。先为整体付至多 $V^J$ 的 inflation。按 [P180 (B1)](../n-tail-20261213/BATCH.md) 的次序，每一项在 Haar 下从最后一个标签往前积分。可把前面的低位都补到两轴相同周期 $T=[r_{p_l}:l<i]$，空集为 1。当前与它们共有的低位是 $d=(r_p,T)$，故 (Y6) 可用。固定任一前缀，
$$
   \sum_{p:q_p=q}(r_p,T)
     \le\sum_{m\le X/q}(m,T)
     \le(X/q)\tau(T)\le(X/q)B_J .
$$
这里 $\tau$ 指约数数，$T\le X^J$。每个位置的总因子至多 $20V B_J X^{-\epsilon/3}$，再乘 inflation，按至多 $X$ 个 $q$ 求和，即 (Y3)。当 $J$ 固定，$20V^2 B_J\le X^{\epsilon/12}$ 最终成立。故 $J\ge12/\epsilon$ 时上界至多 $X^{1-J\epsilon/4}\le X^{-2}$。这不是在实际历史中假设各标签独立。

## 4. 有限核验

运行 `code/shared.py`，从本目录用 `python3 -I -B -S code/shared.py`。在 $7\le p\le151$ 的惰性素数上遍历全部 targets 和四类，另取 P361 的 11 个 $(p,z)$ 及四类，共 5236 组。遍历全部 9468 个带 $d$ 的投影，44 个非空零线投影。检查 (Y4) 时用 $\lfloor K^{2/3}\rfloor$ 作放宽。为使高占用格在小规模真正出现，取诊断值 $\rho=q/(2^{24} n)$，(Y5) 检至第二个界，27 个投影触发标记，并后标出 180 个点。逐格复核余下命中及未用标记时的单陪集上界。另在 $X=2^k,\ 4\le k\le14$ 的原生面板，取全部 5528 个同轮有序对，$k\le11$ 还取到长度 2 的所有低位前缀 lcm，共 521 个分组，检查整窗 gcd 放宽。用分数核两支指数及常数。小例不用于声称 (Y1) 的渐近幂已在本范围生效。
