# 用随机赋值同时移走零目标

## 1. 四种分布和完整零目标价格（P-NTAIL-64 · PROVED）

固定任一非空有限奇素数集合 $S$，$s=|S|$，所有 $h_p,g_p$ 都整除 $L=\prod_{\ell\in S}\ell^K$，$K$ 为任意正整数。不限制 $p$ 大小，始终取 $p>3,\ p\equiv3\bmod4$。可按两轴同时补到 $L$。这是有限环面上的原问题，不涉及把某个 lift 的局部计数当成投影估计。设 $\mu$ 为 Haar。给定任一 parity class 和全部固定 targets，$E_0$ 是所有零 targets 的并集。

**结论。** 对每个整数 $M\ge1$，下面四种显式分布分别满足
$$
 \begin{split}
 \nu(E_0)
 &\le \log34\sum_{1<r\mid L}\frac{M^{-\omega(r)}}{\log(2r+1)}\\
 &\le Z_s(K,M)=
 \frac{13}4\left(\frac{sH_K}{M}+
 \sum_{j=2}^s\binom sj\frac{j\,K^{j-1}}{(j-1)M^j}\right),\qquad
 H_K=\sum_{i=1}^K\frac1i ,                                      \tag{V1}\\
 \nu&\le \Lambda\mu,\qquad
 \Lambda=\prod_{\ell\in S}\frac{\ell^{M+1}}{M(\ell-1)^2}\le
 \left(\prod_{\ell\in S}\ell\right)^M.                         \tag{V2}
 \end{split}
$$
$H_K$ 在本文表示调和数。特别取
$$
 M=\begin{cases}
   \lceil16 H_K\rceil,&s=1,\\
   \lceil32s K^{1-1/s}\rceil,&s\ge2
 \end{cases}                                                   \tag{V3}
$$
即有 $\nu(E_0)<0.21$。因而即使取所有可能的零目标，未覆盖部分的 Haar 质量也大于 $0.79/\Lambda$。与只知道存在一条全局避零直线相比，这个界对固定 $S$ 的对数损失是 $o(K)$，(V1)–(V3) 给了不含未知起点的具体数值。

### 1.1 构造和逐素数公式

在两个中心化坐标 $(2a+c_1,2b+c_2)$ 及相应的 $(9,25)$ 上，同时任选是否互换，称所得有序量为 $(U,W)$、$(X,Y)$。再任选 $\epsilon=0,1$。取 $U$ 为模 $L$ 的均匀单位，令
$$
 W=\epsilon U+T.
$$
独立地对每个 $\ell\in S$，从 $0,\ldots,M-1$ 均匀选 $m_\ell$，然后在准确赋值为 $m_\ell$ 的类中均匀取 $T$ 的 $\ell$ 部。所有选择相互独立，$T$ 与 $U$ 也独立。若需更多位，先补到至少 $M$ 位再投回，特别是 $m_\ell\ge K$ 时得到零类。若 $\epsilon=0$，第二个坐标本身具有选定的赋值；若 $\epsilon=1$，则控制的是两坐标之差。前者能用另一轴的阶计数，后者会用到比值的阶。

对每个 $p$，令
$$
  g=\operatorname{ord}_pY,\quad r=\operatorname{ord}_p(X/Y^\epsilon),\quad
  e_\ell=v_\ell(g),\quad u_\ell=v_\ell(r).
$$
这里是有限域中取比值。$r\mid L$，且 $r>1$，因为 $X-Y^\epsilon$ 的绝对值只能是 8、24、16。零目标先要求
$(3^{h_p})^{c_1}(5^{g_p})^{c_2}=-1\bmod p$。若不成立，概率为零。若成立，由 [PROJECTIVE.md (L1) 的符号证明](PROJECTIVE.md)，原零方程等价于
$$
   (X/Y^\epsilon)^U=Y^T\bmod p .
$$
左侧在阶恰为 $r$ 的元素中均匀。事实上 $U$ 模 $r$ 的单位投影均匀，$r$ 次单位根由 $X/Y^\epsilon$ 生成。给定全部 $T$，右端若阶也为 $r$，则命中概率 $1/\varphi(r)$；否则为零。右侧阶是 $g/(g,T)$。故必须 $r\mid g$，此时的准确命中概率为
$$
 \frac1{\varphi(r)}
 \prod_{\ell:u_\ell>0}
       \frac{\mathbf1_{e_\ell-u_\ell<M}}{M}
 \prod_{\ell:u_\ell=0}\frac{(M-e_\ell)_+}{M}.                  \tag{V4}
$$
零目标是完整的一条同余线，公式先计算右边的准确阶，再对整条线取质量。只要 $u_\ell>0$，赋值就被锁定在 $m_\ell=e_\ell-u_\ell$。特别地，(V4) 至多为 $1/(\varphi(r)M^{\omega(r)})$。同一方向分布用于全部 $p$，这些赋值选择不能在素数之间独立重选。

### 1.2 由同一个真实整数聚合所有共同阶

固定一个 $r>1$，无论还有多少个不同 $g$ 或 $D_p$，所涉及的 $p$ 都整除
$$
 (Y^\epsilon)^{\varphi(r)}\Phi_r(X/Y^\epsilon)
   =\prod_{\operatorname{ord}\zeta=r}(X-Y^\epsilon\zeta).
$$
这个整数非零，绝对值至多 $34^{\varphi(r)}$，因为 $X+Y^\epsilon\le34$。整除性来自 $p\nmid r$ 和准确阶，$X^r-1$ 型的分解在模 $p$ 上无重根。每个 $p$ 大于等于 $2r+1$，因为 $r$ 奇且整除 $p-1$。所以同一个 $r$ 的所有素数数目至多 $\varphi(r)\log34/\log(2r+1)$，与 (V4) 抵消 $\varphi(r)$。这给 (V1) 第一行，不按 $g$ 重复计数。

若 $r$ 恰含 $j$ 个素因子，固定其集合，最高幂指数是 $i$ 的选择数为 $i^j-(i-1)^j$。用 $r\ge3^i$ 和 $34^4<3^{13}$。$j=1$ 时直接得调和数，$j\ge2$ 时
$$
 \sum_{i=1}^K\frac{i^j-(i-1)^j}{i}
 =K^{j-1}+\sum_{i<K}\frac{i^{j-1}}{i+1}
 \le K^{j-1}+\int_1^K x^{j-2}\,dx
 \le\frac j{j-1}K^{j-1}.
$$
这证明第二行。为核 (V3)，$s=1$ 时 $13/64<0.21$。若 $s\ge2$，$H_K\le2\sqrt K$，所以 $sH_K/M\le1/16$。每项 $j\ge2$ 中，$K^{j-1}/M^j\le(32s)^{-j}$，因为 $j/s\le1$。用 $\binom sj\le s^j/j!$，$j/((j-1)j!)\le1$，其和至多 $\sum_{j\ge2}32^{-j}=1/992$。$(13/4)(1/16+1/992)<0.21$。

最后，$U$ 的局部密度比是 $\ell/(\ell-1)$。$T$ 各赋值集互斥，密度比至多 $\ell^M/(M(\ell-1))$，补位投影仅做加权平均。变换 $(U,T)\mapsto(U,W)$ 保持 Haar，两轴中心化及交换也保持 Haar。局部比值相乘即得 (V2)。所有上界仅用已知阶和算术，不要求某些先前 targets 取零；这里所选 $\nu$ 是一个完整面板的初始概率，不直接替换任何历史的条件分布。

## 2. 同时计全部非零目标，只余一个较短前缀（P-NTAIL-65 · PROVED）

对 §1 的任意 $S,K$，选择任何使 $Z_s(K,M)<1/4$ 的整数 $M$，可取 (V3)。设
$$
 X=(40\cdot 6^s\Lambda)^{12},\qquad
 E_{\rm low}=\bigcup_{\substack{z_p\ne0\\ h_p g_p<X}} F_p^c(z_p) .  \tag{V5}
$$
$E_{\rm low}$ 是在给定面板中取的真正并集。对 §1 的四种分布各自有
$$
 \nu\!\left(\bigcup_p F_p^c(z_p)\right)
 \ <\ \nu(E_{\rm low})+\tfrac12 .                              \tag{V6}
$$
因此任一覆盖必须使**同一份固定 targets** 在这四种分布上都满足 $\nu(E_{\rm low})>1/2$。若较短前缀为空，则对全部给定 targets 的未覆盖 Haar 质量大于 $1/(2\Lambda)$。

作为不涉及 targets 的特例，令 $D_p=[h_p,g_p]$，取任意
$$
 \left\{p:\ D_p\mid\prod_{\ell\in S}\ell^K,\quad D_p\ge X\right\}
                                                                  \tag{V7}
$$
中的有限惰性面板，$p$ 的大小不设上限，则每一类和任何固定 targets 都有共同避点。理由是 $D_p\le h_pg_p$。允许另加任意多个低阶零目标。固定 $S$ 时 (V3) 使 $\log X=O_S(K^{1-1/s})$（$s\ge2$）或 $O_S(1+\log K)$（$s=1$），精确起点是 (V5)。这是把所有光滑支撑内的高阶影响降到一个次线性长度的低位区间，而非先限定某条 $3^k$ 幂列上的某类素因子。

### 2.1 证明

只需对非零目标且 $h_p g_p\ge X$ 的全部 $p$ 证明
$$
        \sum_p\mu(F_p^c(z_p))\le 10\cdot6^s X^{-1/12}.
                                                                  \tag{V8}
$$
然后用 (V2) 只乘一次 $\Lambda$，与 (V1) 相加即得 (V6)。$X\ge240^{12}>300^3$。在 Haar 下用 [TRIANGLE.md (T1)](TRIANGLE.md) 的
$41/(20(h_p g_p)^{2/3})+4/p$，这是对**整环面**的界。对第一项有
$$
 \sum_p(h_pg_p)^{-2/3}
 \ \le X^{-1/12}\left(\sum_p h_p^{-7/6}\sum_p g_p^{-7/6}\right)^{1/2}
 \ \le 2X^{-1/12}E_S,\qquad
 E_S=\prod_{\ell\in S}(1-\ell^{-1/6})^{-1}.
$$
每个 $h_p=n$ 的不同 $p$ 都整除 $9^n-1$，$g_p=n$ 的都整除 $25^n-1$。每一轴的数目分别都少于 $2n$，用 $7^2>25$，再按仅含 $S$ 的整数求和。对第二项，$D_p\ge\sqrt X$。由 [SCALES.md §2.1](SCALES.md)，同一 $D$ 的倒数和不超过
$(1+\log(2D))/(2D)\le D^{-1/2}$，最后一式在 $D=1$ 成立，清分母后求导即可。故
$$
 \sum_p \frac4p\le4\sum_{D\ge\sqrt X,\,\operatorname{supp}D\subseteq S}D^{-1/2}
 \le4X^{-1/6}E_S .
$$
因 $3^{1/6}>6/5$，$E_S\le6^s$。合并系数 $2\cdot41/20+4<10$，证明完成。先前若还有别的 targets 需要兼容，必须也在这里的面板和同一 $\nu$ 上一并处理，本证明没有在先前已条件化的低位上重置均匀分布。

### 2.2 数值、实际局限和自检

`python3 -I -B code/shifts.py` 对 $p\le10000,D_p\le125$ 的全部惰性素数，四种分布、$M=1,2,3,7$ 直接枚举 $(U,T)$ 的全部余数。逐点核对原四个 parity class 的符号，544 个分布中 433 个在符号筛前命中率为正，(V4) 及 (V2) 全部通过。另用四组 $S$ 的 $K=1,\ldots,8$、四个 $M$，比较 128 次原约数和及其向上界，检查幂和及 (V3) 的常数。对 $p\le18000,h_pg_p\ge300^3$ 的 234 个惰性素数，按 $(x^{h_p},(1-x)^{g_p})$ 分组枚举所有非零和归一化后的陪集对，逐项用整数立方核对 (T1)、按共同阶和各轴重数核对 (V8) 的中间界。

下表把 (V1) 中 $H_K$ 换成 $1+\lfloor\log_2 K\rfloor$（按二进区间各付 1），二分取使该式小于 $1/4$ 的最小 $M$。取 $R=\prod_{\ell\in S}\ell$，用 $B=12(\operatorname{bitlen}(40\cdot6^s)+M\operatorname{bitlen}(R))$，则 $2^B\ge X$。$S$ 从 3 开始取前 $s$ 个奇素数。表中的 $B$ 是整数指数，非二阶费用。

| $s$ | $K$ | $M$ | $B$ |
|---:|---:|---:|---:|
|1|1000000|261|6360|
|2|1000000|5366|257700|
|2|1000000000|161636|7758660|
|3|1000000000|2701658|226939440|
|4|1000000000000|2045122474|269956166760|

例如任意 $D_p\mid15^{1000000}$ 且 $D_p\ge2^{257700}$ 的面板符合 (V7)。表内大数只通过整数不等式验证，没有枚举到该阶。

**不能直接反复套用 (V6)。** 低位仍携带原分布。举例 $3\in S,\ p=7,\ c_{\rm par}=00,\epsilon=1$，当 $T=0\bmod3$ 时 $U=W$ 为单位。此时 $a=b=1$ 或 $2\bmod3$，$9^a+25^b=6\bmod7$。故固定非零 target 6 单独命中的质量至少为 $1-1/M$。重做一次小 $K$ 的选择会改变这份概率，单有低位的一个避点也不足以把它提升至全套面板。尤其不能把不同 $K$ 的 $\nu$ 取为彼此一致的边际。 (V7) 的窗口在对数上很宽，但没有接通从 $10^7$ 出发的整条链。
