# 平移使高密度曲线的次数受限

沿用 [MEAN_HITS](MEAN_HITS.md) 开头的 $D,K=\ln D\ge10^8,\mathcal P,A,d_p,\theta_p,e_p,W$、$\lambda_{p,j},R(\mathcal Z)$，以及 [SHIFTED_HITS](SHIFTED_HITS.md) 的精度门槛 $Y(x)$。只考虑混合周期 $d_p=3^i5^j\in(D/2,D]$。目标是对很小的点表消去 (MH1) 的含 $D$ 项。点表内各真点可以在同一个位置命中。

## 1. 高密度曲线（P-NTAIL-775 · PROVED）

给定任意有限代数环面点集 $S$ 及正整数 $H$，置
$$
   T=\{A^u Z:0\le u<H,\ Z\in S\},\qquad N=|T|>0.
$$
设 $M\ge4\sqrt N$。一条 $b$ 次不可约仿射曲线 $Q$ 若含 $m\ge bM$ 个这样的点，就有
$$
                 Hm\le4N,\qquad b\le 4N/(HM).                   \tag{TC1}
$$
事实上 $T$ 再平移 $0,\ldots,H-1$ 步的并集包含于 $T\cup A^H T$。$Q$ 的这 $H$ 个平移全异，否则 $Q$ 在某个非零次 $A^j$ 的平移下等于自身。取 $Q$ 上一个环面点，代入它的无限多个正向平移，首若干行已是不同底数 $9^{ji}25^{jk}$ 的 Vandermonde 阵乘一非奇异对角阵，矛盾。任两条平移曲线至多交 $b^2$ 个点，见 [TORSION_RANK](TORSION_RANK.md) §1.1。若在并集上计那 $m$ 个点平移后的出现次数 $n_Z$，则
$$
 (Hm)^2\le2N\sum n_Z^2\le2N(Hm+H^2 b^2)
                         \le2NHm+(Hm)^2/8.
$$
移项即得。允许原来不同的 $(u,Z)$ 给出同一点，先在 $T$ 去重即可。

## 2. 在原来分批的地方使用（P-NTAIL-776 · PROVED）

设 $\mathcal Z$ 为有理共轭稳定的 $n\ge1$ 个不同代数环面点，高度各至多 $h\ge1$，无一形如 $A^r\epsilon$（$r\in\mathbb Q$，$\epsilon$ 扭点）。记 $r_p(t)$ 为至少以精度 $t$ 命中 $\Gamma_p=\langle\theta_p\rangle$ 的点数，$1\le x\le D$。有
$$
 \boxed{\quad Y(x)=\sum_p\ln p\int_0^{e_p}\mathbf1_{r_p(t)\ge x}\,dt
       \le 2^{18}K^{20} D n^2 h/x^{5/2}
                          +256K^2(hD)^{3/4} .\quad}               \tag{TC2}
$$

用 P763 的 $U=\lceil K^4\sqrt{D/x}\rceil$ 及素数 $U/20<v\le U$。对 $S=\{Z^v\}$ 取 $H=\lfloor U/20\rfloor\ge U/40$ 构造 §1 的 $T$。它共轭稳定，$N\le U^2 n$，高度至多 $h'=5hU$。每处若达到门槛，任取 $\lceil x\rceil\le D$ 个合格点，按 (SH1) 使 $T$ 至少 $8D$ 个不同点在该精度命中。这里用 $A\equiv\theta_p\bmod p^{e_p}$，幂与平移均保持所需精度。故 $N<8D$ 时结论已成。

若 $N\ge8D$，用 [CURVE_BATCHES](CURVE_BATCHES.md) §§1–3 于 $T$，其中分批参数取 1（该文称 $Y$），$M=\lceil256N/\sqrt D\rceil$。每个有标记批次含某条 $b$ 次曲线上的 $bM$ 个不同点，可对**最初的全表**用 (TC1)。故累积次数 $B\le N/M$，且
$$
  128 h'\sum_{\rm 批} b^2
       \le 128\cdot5hU\,\frac{4N^2}{H M^2}
       \le 2 hD .                                                 \tag{TC3}
$$
这就是 [MOVING_EDGES](MOVING_EDGES.md) (ME1) 对全部新边长度的合计界。即使同一曲线分成多批也按出现次数相加。按该文 §2，对于原边付 $K^2\sqrt D$，对本原角色长度乘阶低于 $L=(hD)^{1/4}$ 的素数付 $216K^2L^3$，对新边长度和大于 $L$ 的精度平均付 $2hD/L$。其余情况下全部新边标签数 $\le D$，与其余批次限制相加，至多 $4D$ 个不能扣精度的行。相同的整数子式或共轭乘积扣除给 $\le512 N^2 h'/D^{3/2}$。代入 $U\le2K^4\sqrt{D/x}$ 即为 (TC2)。这里不能以 $h$ 替换作用于方子式的 $h'$，节省来自曲线次数的和。

## 3. 小表也只有一个主项（P-NTAIL-777 · PROVED）

对任意共轭稳定的不同点表，不再排除有理幂乘扭点。用 $X=\sum_Z(1+h(Z))\le D^{1.02}$，有
$$
 \boxed{\quad R(\mathcal Z)
       =\sum_p\frac{\ln p}{d_p}\sum_j\sum_Z\lambda_{p,j}(Z)
             \le 2^{28}K^{20} X^{4/5} .\quad}                    \tag{TC4}
$$
空表取零。若有随共轭不变的正整数长度 $l_Z$，改用 $X=\sum_Z l_Z(1+h(Z))\le D^{1.02}$，则
$$
 \boxed{\quad
 \sum_p\frac{\ln p}{d_p}\sum_j \min(e_p,\sum_Z l_Z\lambda_{p,j}(Z))
                    \le 2^{31}K^{20} X^{5/6} .\quad}             \tag{TC5}
$$
仍用 (MH2) 对无重数下的正命中负责。

**证明。** 有理幂乘扭点按 P765 §1.1 原样付 $\le(48K^3+384K)X^{2/3}+2X/D$。其余按 $h/2\le1+h(Z)<h$ 分组，$h=2,4,\ldots$。组大小 $n\le2X/h$，仍可用 (TC2)。在 (MH1) 的积分 $2D^{-1}\int_0^n Y(x)\,dx$ 中，取
$a=(n^2 h)^{2/5}$。至 $a$ 用 $W\le3KD$，至多 $6K a$。从 $a$ 积至 $\min(n,D)$（空则免），并在 $n>D$ 的尾段直接用 $Y(D)$，除去已经计过的部分，所付至多
$$
  2^{19}K^{20}(n^2 h\, a^{-3/2}+n^3 h/D^{5/2})
      +512 K^2 n h^{3/4}/D^{1/4}.
$$
这里首项括号中的分别为 $a\le2X^{4/5}h^{-2/5}$ 和 $\le8 X^{4/5}h^{-2}$，因 $X^{11/5}\le D^{5/2}$。末项去掉系数 $512K^2$ 后至多 $2X^{4/5}h^{-1/4}$，因 $X^{1/5}\le D^{1/4}$。按 $\sum_{i\ge1}2^{-i/4}<6$ 求和即得 (TC4)。再用 P766 的分层证明，对 $l_Z>\lfloor X^{1/6}\rfloor$ 的点每处至多一个标签付 $e_p$，合计 $\le6K X^{5/6}$。余下按 $l_Z\ge i$ 分层用 (TC4)，每层至多取参数 $X/i$，由 $\sum_{i\le L}i^{-4/5}\le5L^{1/5}$ 得 (TC5)。

## 4. 核查

`python3 -I -B -S code/translate_curves.py` 检验 140 组平移并集、不可约曲线、重合与二次矩，含 18 组高密度、195 对次相交。65 组真实周期平移合计 11846 个读数。另核 2000 组次数预算（42 个非空）、8987 组高度幂次。平移压缩和边的测试分别见 P763、P761。不从这些有限样本推断极大起点。这里不使用固定 targets 或任何先前历史，没有从低位估 fibre，也没有剪去零 target。对 $X$ 已在 $D$ 附近的 (MH4) 目前并不改善主指数；(TC4) 的作用在 $X$ 比 $D$ 小得多时。
