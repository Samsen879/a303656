# 从早轮预防一整族投影的同时命中

本篇在 (N) 层使用 R01 的扭曲过程，允许只读已知坐标而提前排除少量下一轮状态。与 [MARKERS](MARKERS.md) 对一个面板累计各标签的条件概率不同，这里一个方向可以同时代表任意多的格、标签和不同的后续轮。下侧讨论所有坐标都可以选择时仍然无法同时避开的情形。

## 1. 在任意既定面板上加入限制（P-NTAIL-263 · PROVED）

仍自然递增，整块揭示。设 $Y_0=4\cdot10^9$。允许两套 schedule，以 $J=2,1$ 表示。
* $J=2$ 用原 schedule C。
* $J=1$ 在 $\ell\le Y_0$ 用原 schedule C，其后取 $\delta_\ell=1/\log\ell$。

对每个整数 $u\ge U_0=2^{120}$，定义
$$
 \begin{split}
 b&=\log(1+u/J),\qquad
 \lambda(b)=\int_0^b\frac{e^t-1}{t}\,dt
            =\sum_{k\ge1}\frac{b^k}{k\cdot k!},\\
 M_J(u)&=2u-J\lambda(b),\qquad T_J(u)=u^2/b .
 \end{split}                                                       \tag{F1}
$$
取有限个这样的 $u$，每个给至多 $e^{M_J(u)}u^{-16}$ 个模板。每个模板 $i$ 在每个素数块 $\ell$ 上指定一串嵌套事件 $C_{i,\ell,j}$，$j=1,\ldots,k_\ell$，可全空。给定前史时在**完整新块** Haar 下每个比例至多 $\ell^{-j}$，允许依赖该前史。记 $v_{i,\ell}$ 为满足的最大 $j$，无命中记 0。写
$$
                  R_i=\prod_\ell\ell^{v_{i,\ell}} .
$$
两轴可先用 CRT 补到相同整块。典型模板是在各 $\ell$ 上给一个原始线性形式，取它模 $\ell^j$ 的零集，原始意为至少一个系数是 $\ell$ 进单位。模板彼此无需独立。

**结论。** 对任一有限面板及所有固定 targets，可逐轮加入一项只用当时信息的强制删除。它的 Haar 比例在每个前史上至多 $\delta_\ell U_0^{-2}$，核的密度仍不超过 $I(\ell)=1/(1-\delta_\ell)$，且先前质量保持。存在最终概率不超过 $U_0^{-6}$ 的异常集，在其外以概率 1 同时有
$$
           \boxed{\qquad \log R_i<T_J(u)\quad
                     \text{对每个组 }u\text{ 和其每个模板}.\qquad}  \tag{F2}
$$
异常量只记**一次**，没有按这些模板所关联的后续标签数累乘或累加。对与强制项合并的任意其它坏事件，逐轮总坏质量公式仍为 $\mathbb E(\alpha_\ell-\delta_\ell)_+/(1-\delta_\ell)$。

### 1.1 给定密度上限的前缀矩

以下估计适用于任意合格过程，不需要先知它是否作了强制删除。写 $R_i(v)$ 为只取 $\ell\le e^v$ 的乘积，$v\ge u/4$ 且 $v\le4u$，$s=b/v\le1/4$。因每一步的尾概率至多 $I(\ell)/\ell^j$，条件求和给
$$
 \log \mathbb E R_i(v)^s
 \le\sum_{\ell\le e^v}\log\left(1+I(\ell)\frac{\ell^s-1}{\ell-\ell^s}\right)
 \le J\lambda(b)+200 .                                             \tag{F3}
$$
求和只取奇素数，面板无此素数时可用空条件补入。第一个不等式逐步从最后一个因子取条件期望，对可预测的模板也成立。

给出第二个不等式的常数。用 $\ell^{s-1}\le1/2$，首项后余量至多 $4\sum_{\ell\ge3}\ell^{-3/2}<8$。对首项和用 [ENDPOINT §3.1](ENDPOINT.md) 的分部求和，$k(y)=(e^{sy}-1)/y$ 递增，$k(v)=u/(Jv)$。将 $\sum(\ell^s-1)/\ell$ 换成 $\lambda(b)$ 作上界的额外损失至多 $12k(v)\le48/J$。$J=2$ 时已足。$J=1$ 时 $I-1\le1$，在 $y=\log\ell\le1/s$ 上 $e^{sy}-1\le2sy$，这部分附加量至多 $2s(1/s+6)\le3$（这里 $s\le4b/u<1/12$）。其余 $y>1/s>\log Y_0$，故 $I-1\le2s$，附加量至多 $2s(\lambda+48)<32$。用到的
$$
                 J\lambda(b)\le 3u/b
$$
由在 $b/2$ 分开积分得出，前半至多 $e^{b/2}$，后半至多 $2 e^b/b$，且 $b>80$。这些常数合起来小于 200。

### 1.2 触发规则和异常概率

在素数 $\ell$ 之前，令 $R_i^-$ 只读严格更小的素数。给组 $u$ 计算
$$
       A_{\ell,u}=\sum_i\sum_{j\ge1}
           \ell^{-j}\mathbf1\{\log R_i^-+j\log\ell\ge T_J(u)\}.
                                                                     \tag{F4}
$$
可截到实际新块长度，也可以把无穷几何尾都算进去。若 $A_{\ell,u}>\delta_\ell u^{-3}$，则该组**本轮**不强制删除，并将此前缀记为异常。否则删除触发 (F4) 的 $C_{i,\ell,j}$ 的并。所有组删除比例的和至多 $\delta_\ell\sum_{u\ge U_0}u^{-3}<\delta_\ell U_0^{-2}$。

若 $\log\ell>4u$，有 $A_{\ell,u}\le e^{2u}/(\ell-1)<\delta_\ell u^{-3}$，用 $\delta_\ell\ge1/\log\ell$ 在此段成立。其余轮按 $v=\lceil\log\ell\rceil\in[2,4u]$ 合并。给定 $v$，置 $w=\max(v,u/4)$，$s=b/w$。**沿同一条路径**，这个区间上所有 $A_{\ell,u}$ 均至多
$$
     B_{v,u}=\sum_i\sum_{j\ge1}
        e^{-(v-1)j}\mathbf1\{\log R_i(w)+jv\ge T_J(u)\}.
$$
这个上界允许看后续，不用于当轮决策。用 (F3) 和 Markov，
$$
 \begin{split}
 \mathbb E B_{v,u}
 &\le u^{-16}\exp(2u+200-sT_J(u))
                              \sum_{j\ge1}e^{-(v-1-sv)j}\\
 &\le e^{205}u^{-15}.                                             \tag{F5}
 \end{split}
$$
因为 $v-1-sv\ge1/2$，$sv\le b$，$e^b\le2u$，而
$v+sT_J(u)=v+u^2/w\ge2u$（$w=v$ 用算术几何平均，$w=u/4$ 直接成立）。这一步保留了触发素数自身的 $e^{-v}$。直接对各素数的失败概率相加会把它丢掉。

对这 $4u$ 个区间，$\delta_\ell\ge1/(4u)$。若任一轮例外，则相应 $B_{v,u}>1/(4u^4)$。故此组的最终异常概率至多 $16e^{205}u^{-10}\le u^{-7}$。对 $u$ 求和即小于 $U_0^{-6}$，适用于实际合并后的同一概率。

### 1.3 强制项和普通坏项并存

给定前史，强制删除集合 $C$ 比例为 $c<\delta=\delta_\ell$。记它与其它坏事件的并为 $B$，比例 $\alpha$。若 $\alpha\le\delta$，只在 $B^c$ 均匀。否则对 $C$ 取密度 0，对 $B\setminus C$ 取密度
$$
                   \frac{\alpha-\delta}{(1-\delta)(\alpha-c)}
$$
而在 $B^c$ 取 $1/(1-\delta)$。同 [PRIMITIVE §2](PRIMITIVE.md) 的直接计算，总质量为 1，密度合格，坏质量正好为正部公式。沿任一未进入异常且避开所有强制项的路径，$\log R_i$ 首次跨过阈值时必触发 (F4) 并被删除，故 (F2) 成立。前缀统计和模板在当轮决策时都确实可得。特别是证明中不需要计算未来的 $B_{v,u}$。

### 1.4 检验

`python3 -I -B -S code/profile_guard.py`。`track` 用 3 种低块、8 个小阈值、2 种删除容量，逐项核 2515 次正概率转移、145 个非空强制删除，以及 566 个普通和 351 个例外末态。`grid` 用 90 位 Decimal 算两套 $J$ 在 $u=2^{128},2^{256},2^{512},2^{1024}$ 的 (F1) 及 72 个 $v/u$，检验 (F5) 的鞍点。$T_J\log M_J/M_J^2$ 从约 0.255 降至 0.251 以内，极限是 $1/4$，由 $J\lambda(b)\le3u/b,\ b/\log u\to1$ 直接得到。

## 2. 常数和隐函数都不能大幅改进（P-NTAIL-264 · NEGATIVE STRUCTURAL）

取 (F1) 的 $J=1$，任意整数 $u\ge2^{120}$。存在至多 $\lceil u^{16}e^{M_1(u)}\rceil$ 个预先固定的方向模板，**每个坐标取值**都满足某个模板的
$$
                            \log R_i\ge T_1(u).                    \tag{F6}
$$
这些模板只用 $e^{\sqrt u}<\ell\le e^u$ 的奇素数，每个只用第一位上的过原点直线。等价地，展开为普通的 CRT 线，便可用无平方因子的 $D$ 且
$$
                  T_1(u)\le \log D\le T_1(u)+u                    \tag{F7}
$$
覆盖全体状态，每格至多上述数目的方向，重复方向可以去掉。确实，按递增次序取命中的素数到乘积第一次过线即得到 (F7)，将所有如此可能的子积均预先列出就行。允许射影的两个轴向。若只在两坐标都为单位的状态上讨论，也可只用斜率为单位的线。

这对 §1 中按**模板总数**作的保证给出反面。在相同的 $T_1$ 处，上下界的个数只差 $u^{32}$ 的因子和取整。下侧是完整覆盖，改变 schedule、历史乃至观察顺序不能避开。形式方向未指定相应的素数，尤其没有由 (F7) 得到 A303656 的覆盖。

### 2.1 一条局部概率下界

在上述每个 $\ell$，独立均匀地选 $\mathbb F_\ell^2$ 的 $\ell+1$ 个方向之一。对固定的任意点每次命中概率至少 $1/(\ell+1)$，原点处为 1。对单位版本取 $\ell-1$ 个方向之一也有这个下界。于是随机模板满足 (F6) 的概率至少等于独立 Bernoulli 变量 $B_\ell$ 取该下限时，
$$
           S=\sum_\ell(\log\ell)B_\ell \ \ge T,\qquad T=T_1(u)
$$
的概率。用同一个独立均匀数比较命中指示即可。

取 $b=\log(u+1),\ s=b/u$，按 $e^{s S}$ 重加权，记 $Z=\log\mathbb E e^{s S}$，新概率为 $\mathbb P_*$。令 $y=\log\ell,\ w=\ell^{s-1}$。重加权的成功率为 $w/(1+w)$。写 $\mu,\sigma^2$ 为新均值、方差，则有
$$
             Z\ge\lambda(b)-20,\qquad |\mu-T|\le 20u,\qquad
                    uT/8\le\sigma^2\le 2uT .                     \tag{F8}
$$

**细节。** $\log(1+w)-\log(1+1/\ell)\ge(\ell^s-1)/\ell-w^2$。用 §1.1 的 $k$ 在 $[\sqrt u,u]$ 分部求和，误差不超过 $12k(u)=12$，遗漏的 $\lambda(s\sqrt u)\le2s\sqrt u<1$，$\sum w^2<2$。对均值先用 $yw$，积分于 $[0,u]$ 恰为 $(e^b-1)/s=T$。误差至多 $12 e^b+2\sqrt u$，再减 $\sum yw^2\le 10$（用 $y e^{-3y/2}$ 对应的整数和及积分）。方差上界用 $u\mu$，下界只用 $u/2<y\le u$，
$$
          \sum_{y>u/2}yw\ge(e^b-e^{b/2})/s-12e^b>0.9T.
$$
逐项乘 $y/(1+w)^2\ge2u/9$，得 (F8)。

### 2.2 不借用局部中心极限定理

按新概率计算。各独立项中心化后绝对值至多 $u$，所以四阶矩至多
$u^2\sigma^2+3\sigma^4\le4\sigma^4$。用 Hölder 得
$\mathbb E_*|S-\mu|\ge\sigma/2$。置 $z=T+u$，于是
$$
 \begin{split}
   \sigma/8&\le \sigma/4-|z-\mu|
           \le\mathbb E_*[(S-\mu)\mathbf1_{S>z}]\\
           &\le\mu\,\mathbb P_*(z-u\le S\le z+u).                 \tag{F9}
 \end{split}
$$
第一步用 $\sigma\ge\sqrt{uT/8}>168u$。第二步先在 $\mu$ 截断，再移动到 $z$。第三步对每个 $X_\ell=yB_\ell$ 写 $S_-=S-X_\ell$，以 $p$ 记新成功率。该项协方差是
$y p(1-p)\mathbb P_*(z-y<S_-\le z)$，此事蕴含 $z-u\le S\le z+u$，故加总至多为末式。

所以这个区间的概率至少 $\sigma/(8\mu)\ge u^{-1}$，用 (F8)。变回去得到
$$
             \Pr(S\ge T)\ge u^{-1}\exp(\lambda(b)-20-u-2b)
                        \ge u^{-4}e^{\lambda(b)-u}.
$$
按定理数目独立选模板，一个固定点的全部失败概率至多 $\exp(-u^{12}e^u)$。两轴状态数为 $\prod\ell^2\le\exp(16e^u/5)$，由 [EXCESS §3](EXCESS.md)。并集界严格小于 1，存在一张对所有点同时成功的固定表。

**检查。** `python3 -I -B -S code/profile_guard.py` 的 `crossing` 对 832 组不等概率的 Bernoulli 和及窗口直接计算 (F9) 的协方差上界和移动阈值的损失，其中 130 组移动后仍有严格正的下界。表数和素数范围的证明不需要枚举这些模板。
