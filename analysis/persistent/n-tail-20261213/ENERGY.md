# 用原生双阶计数刻画整个尾部

## 1. 一个算术输入（P-NTAIL-05，PROVED）

下述是归约的证明。命题 $S_=$ 和 $S_+$ 各自的真值仍 UNRESOLVED。记 $P=10^7$，$\omega^-_{>P}(n)$ 只计 $n$ 的不同素因子中 $p>P,\ p\equiv3\bmod4$ 的个数。对每一对奇正整数 $h,g$ 计算
$$
 \begin{aligned}
 W(a,b)&=\omega^-_{>P}(\gcd(9^a-1,25^b-1)),\\
 c(h,g)&=\sum_{a\mid h,\ b\mid g}\mu(h/a)\mu(g/b)W(a,b).
 \end{aligned}\tag{E1}
$$
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。

下文 $x=(h,g)$，置 $D=[h,g]=\operatorname{lcm}(h,g)>1$，$H=\max(h,g)$，$\ell=P^+(D)$，$s=\ell^{v_\ell(h)}, t=\ell^{v_\ell(g)}, m=h/s,n=g/t,L=\max(s,t),r=[m,n]=D/L$。每个符号也可带下标 $x$。$c(1,1)=0$，不用为 $D=1$ 定义 top。记
$$
 \delta_q=\begin{cases}1/4&q\le31,\\1/2&q>31,\end{cases}
 \quad I(v)=\prod_{q\mid v}(1-\delta_q)^{-1},\quad
 \kappa_\ell=\frac1{4\delta_\ell(1-\delta_\ell)} ,
$$
乘积一律只取不同素数，$I(1)=1$。对整数 $M\ge1$ 令 $X_M=\{x:1<D_x\le M,\ h,g\ \text{奇正整数}\}$。每个 $X_M$ 只读有限多个整数 gcd 和素因子计数，无素数大小上限。这是按 **共同阶** 的截断。

**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。

**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。

## 2. 为什么是等价（P-NTAIL-05 证明）

暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
$$
 uv,\quad \min(uH_p/h_p,vH_p/g_p),\quad \min(uH_q/h_q,vH_q/g_q).
$$
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。

固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。

回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。

## 3. 全正的两轴输入（P-NTAIL-05 证明）

(E4) 的四数最小值不超过几何平均，故
$$
 C^*_{pq}\le\frac{\sqrt{uv}}{(H_p^2 h_p g_p)^{1/4}(H_q^2 h_q g_q)^{1/4}}.
$$
同时 $\operatorname{rad}(uv)\mid\gcd(r_p,r_q)$，其中 $\operatorname{rad}$ 是不同素因子之积。于是
$$
 I([r_p,r_q])\le I(r_p) I(r_q)/I(uv).
$$
这一放宽只在某个低位素因子同时存在于两端、但不在任何同轴 gcd 中时多付。若两端各自等阶，$u=v=\gcd(r_p,r_q)$，两步都等号。

对 $F(d,e)=\sqrt{de}/I(de)$ 作二维整除反演，$F(u,v)=\sum_{d\mid u,e\mid v}b(d,e)$。证明 $b>0$ 只需看各奇素数 $q$。记 $B=\sqrt q,\ \gamma=1-\delta_q$。局部函数为 $F(1,1)=1$，其余 $F(q^i,q^j)=\gamma B^{i+j}$。故局部 $b$ 为
$$
 \begin{cases}
 1 &(i,j)=(0,0),\\
 \gamma B-1 &(i,j)=(1,0),(0,1),\\
 \gamma B^{i+j-1}(B-1)& ij=0,\ i+j\ge2,\\
 \delta_q+\gamma(B-1)^2 &(i,j)=(1,1),\\
 \gamma B^{i+j-2}(B-1)^2 & i,j\ge1,\ i+j\ge3 .
 \end{cases}
$$
$\gamma B>1$ 因小素数最小为 3 且 $\gamma=3/4$，大素数至少为 37 且 $\gamma=1/2$。乘性来自两变量逐素数的独立相消。将正系数代回并对有序项求和，正是 (E3) 的有限截断，故 $S_+$ 充分。与 R01 §7 (11) 的不同点在于同时保留两个低位约数、对称处理两条轴、并使同一权重包括对角。这里给的是新的充分输入，未声称它逐项优于单轴式。

以上代数只用原 (9) 的最大允许权重，不借由小块投影，也不删去实零目标。它对四类和任意先前新旧固定 targets 共用同一个算术输入。T 到 (N) 的另一步还依赖 [RESERVE.md](RESERVE.md) 和 R01 的适应测度论证。

## 4. 必要条件、前缀和直接反驳方法（P-NTAIL-05 证明）

只保留同一精确阶格的平方，得到 T 的必要条件
$$
 \sum_{h,g\ {\rm odd},\, [h,g]>1}
 \frac{\kappa_\ell I(r)c(h,g)^2}{H L}\le 11/250 .\tag{E5}
$$
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
$$
 \sum_{\ell}\kappa_\ell
 \sum_{r,s:\ P^+(rs)<\ell}
 \frac{I([r,s])}{[r,s]}\,A_{\ell,r} A_{\ell,s}\le11/250,\qquad
 A_{\ell,r}=\sum_{a\ge1}\frac{c(\ell^a r,\ell^a r)}{\ell^a}.\tag{E6}
$$
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
$$ c(N,N)<\sqrt{(11/250)\,N\cdot5/(\kappa_5 I(3))}\quad(k\ge1). \tag{E7} $$
严格性由另加一个正项。这样的必要上限是 $\sqrt N$ 量级，单给一个 $\log\gcd=o(N)$ 的速率，直接除以 $\log N$ 时未必到这个量级。例子 $N/\log N$ 除后仍为 $N/\log^2 N$。这不是宣称真实计数达到该值。另一方面对 $N=3^k$，用 $p\mid Q_k$ 已能求和，见 [TOWER.md §3](TOWER.md)。

若已知有限部分 $\mathcal A$ 的真实 (9) 费用上界为 $\beta$，其 (E3) 费用上界为 $\eta$，其余部分 (E3) 上界为 $\xi$，则全族 (9) 费用至多
$$ \beta+2\sqrt{\eta\xi}+\xi .\tag{E8} $$
证明只在两部分的交叉项用 §3，再对 $(\sqrt{\kappa_\ell b(d,e)} Z_{\ell,d,e})$ 向量用 Cauchy。先做任意有限截断再取上确界，不遗漏两个方向。因而 (E3) 可以切掉已验证部分。即使 $\mathcal A$ 不是整阶格子，也只需在 (E1) 中减去已验证计数。这是一个只需证明一个剩余非负算术估计的接口。

**数值检验。** 编译 `code/exterior.cpp` 为 `.work/exterior` 后，`python3 -I -B code/energy.py test .work/exterior` 在五个窗口重算周期与各整数格点。在截止点分别为 7、500、2000 的三个面板，另用 Fraction 对照 (E2) 与直接 (9) 的精确相等。`python3 -I -B code/tensor.py` 逐项验证 112 个局部 $b$ 的正性，并按四次幂自由的根式作形式精确合并，核对 (E3) 与几何平均包络的等式。在截止点为 500、2000 的两个面板，分别有 108、538 个非空 $Z$。另测 11 个含相反长轴、非同 top 幂、重复阶的形式格子。所有测试均通过，形式格子只用于检验恒等式。
