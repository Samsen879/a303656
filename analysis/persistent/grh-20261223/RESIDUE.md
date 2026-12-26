# 一次算术不等式与原 (12)

## 1. 唯一的待证量（P-GRH-57 · CONDITIONAL）

零点假设 $\mathrm{GRH}_{9,25}$ 逐字如下。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本文件证明的是**在此假设下的归约**。下面的 (220) 是独立列出的未证命题。记号见 [GRH §2](GRH.md)、[CAPPED (183)](CAPPED.md)、[ALLOWANCE (215)–(217)](ALLOWANCE.md)。特别地固定 $c=(c_1,c_2)\in\{0,1\}^2$，对所有真素数用同一个 $c$。所有小数端点均表示精确有理数。

### 1.1 可变的有限工作区

取 $Q=30001,100001$ 或 $\infty$。第二前缀 $E_Q$ 是 $10^7<p\le2^{38}$ 的全部惰性素数中 $q<Q$ 那些。另取 $\mathcal L$ 为 [NATIVE (174)](NATIVE.md) 的有限个不交**候选**范围的并，每个范围须有 $l=38$，只含 $D>300001$。允许这些范围的真素数集合为空。在本篇 $\mathcal L$ 只限于已完整核验的范围。第一份实例用
$$
  \boxed{Q=30001,\quad\mathcal L=\{(38,54,127,3,31)\}_{(174)},
                                       \quad\delta=.0296.}          \tag{218}
$$
范围中的 $\mathcal L$ 记为五参数，成员是 $(C,D)$，在检验范围时**不要求** $2CD+1$ 为素数。模型也按同样的范围划分。$Q$ 不改变 $10^7$ 的新旧分界。

### 1.2 一颗真素数的算术价

考虑所有 $p>10^7$ 的惰性素数，$M=(p-1)/2,\ h=\operatorname{ord}_p 9,\ g=\operatorname{ord}_p25,\ D=[h,g]$。删去 $E_Q$ 和 $\mathcal L$ 中的真标签。若 $p>2^{38}$，则 $D>300001$，据基线 [P-NTAIL-93](../n-tail-20261213/COMPRESS.md) §6 的六个数，其中最大为 8705089891；亦见 [P208](../n-tail-20261213/SMOOTH.md) §5。以下列表只测试素数、两阶、整数幂、约数及显式大小，不取任意 target。

* 初始允许零、非零两种类型。若 $(3^{c_1}5^{c_2})^D\not\equiv-1\bmod p$，删去零类型。此式正好检验零目标的解是否存在。两阶都是奇数，$3^D,5^D$ 都为符号，$-3^{c_1}/5^{c_2}$ 属于两循环子群生成的阶 $D$ 子群当且仅当其 $D$ 次幂为 1。零类型若有解，总相对质量为 $1/D$。
* 对 $p>2^{38}$，再删 [ALLOWANCE §1](ALLOWANCE.md) 的全部已付类型。对保留的零类型取 $(b,\gamma)=(1,1)$。对保留的非零类型取 $(b,\gamma)=(\min\{\Gamma_p,Z'_1/C,\,2.1(k^2/D)^{1/3}+2/C\},\Gamma_p)$，$k=D/(h,g)$，见 [SUPPORT](SUPPORT.md)、[UNIFORM (173)](UNIFORM.md) 和 [PAIRS (101)](PAIRS.md)。
* 对 $p\le2^{38}$ 的未收前缀，零类型仍取 $(1,1)$，非零类型取 $(D/H,D/H)$，$H=\max(h,g)$，由逐行界和条件投影给出。这里不以 (173) 外推至 $D\le300001$。
* 分量分别取最大，空表取 $(0,0)$，得到 $(b_p,\gamma_p)$。两分量各自上界有效，并且 $0\le b_p\le\gamma_p$。给已删去的 $E_Q$ 和 $\mathcal L$ 真标签也取 $(0,0)$。

在全体奇素数 $q$ 和只含较小奇素因子的 $e\ge1$ 上，取有限支撑的有理数 $0\le t_{qe}\le5$，满足
$$
 |t|^2=\sum_{q,e}\frac{\kappa_q t_{qe}^2}{j(e)}\le1,\qquad
 j(e)=\sum_{d\mid e}\mu(e/d)d/I(d).
$$
这里 $j(e)>0$ 是 [DIFFERENCE §1](DIFFERENCE.md) 的算术函数，与窗号 $j$ 不同。对 $D>1$ 写 $q=P^+(D),\ r=D/q^{v_q(D)},\ d_D=\kappa_q I(r)/D,\ S_D(t)=\sum_{e\mid r}t_{qe}$。真标签价格为
$$
                  W_c(p;t)=d_D\min\{5b_p,\gamma_p S_D(t)\}.        \tag{219}
$$
$D=1$ 不会在真标签中出现。

### 1.3 用哪一个中心

对每个正奇数 $M$ 及**所有**正约数对 $h,g\mid M$，写 $N=2M+1,\ D=[h,g],\ C=M/D$，用形式两阶按 (173) 定 $\Gamma$。定义
$$
 W_0(M,h,g;t)=
 \begin{cases}
       d_D\Gamma S_D(t),&N>2^{38},\ D>300001,\ (C,D)\notin\mathcal L,\\
       0,&\text{其余}.
 \end{cases}
$$
只在第一种情形计算 $\Gamma$。这里不删已付类型，不作 5 的截顶，不删合数候选。

对每个整数 $j\ge38$，取 $\psi_j(N)=(1-|\log_2 N-j|)_+$。用 [ATOMS §2.1](ATOMS.md) 的确定选择 $K_j=U_j=V_j$，即取通过 (202) 的最大奇数 $b\le j^2$ 对应的 $\operatorname{lcm}(1,3,\ldots,b)$。类为
$\sigma=(\gcd(M,K_j),\gcd(M/h,K_j),\gcd(M/g,K_j))$。按 ATOMS §2–3 取
$$
\begin{split}
 R_{j\sigma}&=\sum_{p=N\ {\rm inert},\sigma}\psi_j(p)\log p,\qquad
 P_{j\sigma}=\sum_{M,h,g,\sigma}\psi_j(N)L(M)\varphi(h)\varphi(g)/M^2,\\
 B_{j\sigma}(t)&=P_{j\sigma}^{-1}\sum_{M,h,g,\sigma}
       \frac{\psi_j(N)L(M)\varphi(h)\varphi(g)}{M^2\log N}\, W_0(M,h,g;t).
\end{split}
$$
其中 $L(M)=2c_2\prod_{\ell\mid M}(\ell-1)/(\ell-2)$，$c_2=\prod_{\ell\ge3}(1-1/(\ell-1)^2)$，仅过奇素数。每个分母和 $R$ 保留完整类，包括首窗左肩的所有标签。$P>0$ 可由 ATOMS §2 的模型界直接得出。

### 1.4 算术命题的完整陈述

$\mathbf S(Q,\mathcal L,\delta)$ 如下。对每个 $c\in\{0,1\}^2$ 和 §1.2 的每一组 $t$，成立
$$
 \boxed{\quad
 \sum_{\substack{p>10^7\\ p\equiv3\bmod4,\ p\ {\rm prime}}} W_c(p;t)
  -\sum_{j\ge38}\sum_\sigma R_{j\sigma} B_{j\sigma}(t)
  -\sum_{\substack{D>1\\D\ {\rm odd}}}d_D F^\circ(D) S_D(t)
                                 \ \le\ \delta .\quad}            \tag{220}
$$
$F^\circ$ 是 (217) 的固定函数。正、负三项分别按非负极限定义。以下证明在本节 GRH 下两笔扣除均有限，第一笔真价格若无界就直接判该 $t$ 失败，不作 $\infty-\infty$ 运算。这是一个只涉及算术的命题，没有历史、适应测度或覆盖目标。**没有证明 (220)。** 第一个实例 (218) 记作 $\mathbf S_{17}$。

## 2. 在 GRH 下从 (220) 推出原 (12)

### 2.1 模型、前缀和唯一使用的面板中心

以 [DIFFERENCE §2](DIFFERENCE.md) 的 23 个组为基础。可把若干组合为大组，各种非负范数上界可在这些小组间作平方和开方。对组 $G$ 取 $y_G$ 为 $Y(E_Q\cap\{q\in G\})$ 的上界**开方**。$f_G$ 为 [ALLOWANCE §2](ALLOWANCE.md) 的额度，$m_G$ 为 [MAIN (198)](MAIN.md) 校准版的上界。$\eta_G$ 为
$$
    \left\|\left(T(a^+)-T(b^\mathcal L)\right)_+\right\|_{\mathcal J,G}
$$
的上界，见 [NATIVE (205)](NATIVE.md)。$a_D^+$ 是 $\mathcal L$ 中共同阶 $D$ 的全部真标签按 $\Gamma$ 收价。若 $\mathcal L$ 的各块 top 互不交，按组接起来或做平方和即可。令
$$
    U=a_*+\left(\sum_G (y_G+1.004 m_G+f_G+\eta_G)^2\right)^{1/2}.
                                                                    \tag{221}
$$
在合并成大组时允许先把括号中后三项的小组和作平方和开方，再加该大组的 $y_G$。

给 $N>2^{38}$ 和 $D>300001$ 的模型候选，用 $\nu^\dagger=L(M)\varphi(h)\varphi(g)/(M^2\log N)$。按 (173) 有 $\Gamma\le1+(41/16)D^{-1/3}k^{2/3}$，故 (191)、(197)、(198) 给**包含 $\mathcal L$ 的整个模型**
$$
    \sum_{M,h,g} \nu^\dagger d_D\Gamma S_D(t)
                                \le\sum_G m_G |t|_G .
$$
该式取 $N>2^{38}, D>300001$。其 GRH 使用点仅为 (121) 的 $(1,1,1)$ 第一域 $\zeta_{\mathbb Q}$。使用 (203) 上限时，GRH 在 $m=D_0 r,\ u=A_0 s,\ v=B_0 v'$ 的两域，三个附加因子为 ATOMS §2 中的 Möbius 因子。由 $\sum_j\psi_j(N)=1$ 及 (205)，
$$
 \sum_{j,\sigma}R_{j\sigma} B_{j\sigma}(t)
     +\sum_D d_D b_D^\mathcal L S_D(t)
                        \le1.004\sum_G m_G|t|_G .                  \tag{222}
$$
确实首项使用模型在 $\mathcal L$ **以外**的部分，乘数至多 1.004。第二项用模型在 $\mathcal L$ **以内**的部分，乘数 $.996$，单价 $1\le\Gamma$。在同一格里也没有重复扣除。增长项只需 (217)，不超过 $\sum f_G|t|_G$。因此两个负项均有限。

### 2.2 反证

**在本节 GRH 下，若 $U+\delta<.2$ 且 (220) 成立，则每个只含 $p>10^7$ 的有限新集，在任意全体新旧历史下的 $\mathcal N<.2$。** 若否，取固定的反例及其 $c$。用 (185) 第一组放 $E_Q$ 中的真素数，第二组放 (215) 表的前六行，其余放第三组；表末行在得到 $t$ 后按 (209) 收取。这里每组只取该有限面板中对应的标签。$E_Q$ 用 (8a) 与单调性。在 $\mathcal L$ 上，即使另有类型可删，也可以直接收 $d_D\Gamma_p S_D(t)$。由 (205) 把全体该面板的费用放大到
$$
              \sum_D d_D b_D^\mathcal L S_D(t)+\sum_G\eta_G |t|_G .
$$
其余真标签可先按 §1.2 两个分量的统一上界放大，再加入面板以外的非负价格。用 (220) 和 (222)，即得
$$
 .2\le n\le a_*+\delta+\sum_G y_G w_G
                  +\sum_G(1.004m_G+f_G+\eta_G)|t|_G\le U+\delta .
$$
这里 $|t|_G\le w_G,\ \sum w_G^2=1$。应用 (220) 时若 (185) 给的是实向量，只需对原有限集用有理向量逼近，先把无限首项换成该有限子和。负的两项是有界线性泛函，由 (222)、(217) 连续。于是可取实极限。矛盾。

GRH 对 (215) 的逐次使用与 [ALLOWANCE §1.1](ALLOWANCE.md) 完全相同。所有移出、合并和 (185) 只改变估价，旧集和新集的真实坏并集、轮序和先前历史一次也没有重置。由此给 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的新集实际平方上界 $B_V=\mathcal N^2<.04$。原旧集 $B_O<.64$，故全体坏质量小于 1，给共同避点，得到 (N)。不需要原价 T 成立。

### 2.3 以 (218) 代入

[P-GRH-56](BRIDGE.md) 给前 11 组的 $y_G$，其余 $y_G=0$。这只预付了部分前缀，漏下的 $p\le2^{38}$ 仍在 (220) 的首项。$\mathcal L$ 的 $q=3$ 组 $\eta_G=0$，第二组用 P-GRH-53，其余为 0。直接用有理端点合并，
$$
 U\le .170300889099,\qquad U+.0296\le .199900889099<.2 .
$$
本目录运行下行，见 [finalprice17.txt](code/receipts/finalprice17.txt)。$U$ 已含 (215)，按 $10^{-15}$ 向上开根，末行按 $10^{-12}$ 向上取整。单独打印各行时使用 $10^{-9}$ 上整。

~~~sh
python3 -I -B -S code/finalprice.py 17 1
~~~

因而 **$\mathrm{GRH}_{9,25}+\mathbf S_{17}\Rightarrow(12)\Rightarrow(N)$**。这里的 GRH 并没有被用来假定单候选的误差符号。

## 3. 两种用于直接检验的形式

### 3.1 各候选的带符号误差

按 $p\le2^{38}$ 与其后分开。首段未付者为有限和。对于 $p>2^{38}$ 的部分，在每个三角形窗加减真值处的 $W_0$，有
$$
 \sum_{\substack{p=N\\p>2^{38}}}\psi_j(p) W_c(p;t)
          -\sum_\sigma R_{j\sigma} B_{j\sigma}(t)
   =\operatorname{Err}_j(W_0)
     -\sum_{p>2^{38}}\psi_j(p)\,[W_0(M,h_p,g_p;t)-W_c(p;t)] .    \tag{223}
$$
两处素数和都仅取惰性素数。方括号总是非负。第一项恰为 ATOMS (204) 的类内偏差，由该篇 §3 和 [CENTERING (190)](CENTERING.md)，可只用 $(M,Cia,Clb)$ 的两个域的完全分裂计数误差写成带符号和；这是有限恒等式，不调用新零点信息。该处 $i=D/h,\ l=D/g,\ a\mid h,\ b\mid g$。对 $j$ 先取有限初段再取极限，不能分别求右边两个无穷和再相减。

### 3.2 等价的凸最小值

定义非负的每阶质量
$$
 H_D=\sum_{\substack{M,h,g:[h,g]=D\\
        N>2^{38},\,D>300001,\,(C,D)\notin\mathcal L}}
 \nu^\dagger\Gamma\sum_{j\ge38}\psi_j(N)\,
                       \frac{R_{j,\sigma(M,h,g)}}{P_{j,\sigma(M,h,g)}} .
$$
分子分母的类随 $j$ 变化。$B=T(H+F^\circ)$ 满足 $\|B\|_{\mathcal J}\le 1.004\cdot.084637858+.007297677$，由 (203)、MAIN 与 (217)。按单格或非负级数换序，(220) 两个扣除项之和为 $\sum_{q,e}\kappa_q B_{qe}t_{qe}$。

在 §1 的 GRH 下，(220) **等价**于以下命题。对每个 $c$ 和每个整数 $x\ge1$，令 $A_D(\lambda)=\sum_{10^7<p\le x,\ D_p=D}\lambda_p\gamma_p$，仍采用 §1 的零权和只取惰性素数，则
$$
  \min_{0\le\lambda_p\le1}
   \left\{\|(T(A(\lambda))-B)_+\|_{\mathcal J}
            +5\sum_{10^7<p\le x}(1-\lambda_p)d_{D_p} b_p\right\}
                       \le\delta .                               \tag{224}
$$
确实对每个有限截断用 [CAPPED (186)](CAPPED.md)，实数检验可由相同支撑的有理数逼近。对 $t$ 和截断上确界可交换，扣款与截断无关。正部只在该截断的有限多个格上可能非零。取全体 $\lambda=1$、再把 $R/P$ 换成 $.996$ 只给出较强的充分条件。对同一截断下的有限比较，正部平方和也不超过双侧平方和；这一点不允许混用截断，尤其不能拿一个抽样区间代替 (224) 的所有 $x$。

若要把 (220) 本身只写成有限检验，可改为：对每个 $c,t$ 和整数 $x,m\ge1$，存在整数 $J\ge38$，使首项取 $p\le x$，第二项取 $j\le J$，第三项取 $D\le2^J$ 时，差严格小于 $\delta+1/m$。对两笔有限上升的扣款分别取极限即知等价。各有限检验可用有理区间加精，$c_2$ 的尾界如 CALIBRATION §4，且在 $P^{-1}\sum\nu^\dagger$ 中还会约掉 $c_2$。没有要求先证明所有真标签价格可和。

### 3.3 检验

运行下行，用小表查代数步骤。

~~~sh
python3 -I -B -S code/residue.py
~~~

在 $64<N<1024$、$6\le j\le10$，另加三角形两侧的全部 $M,h,g$ 以免改变分母。采用 $K=3$，把二进对数暂换成保留十位小数位的二进有理数，把 $2c_2$ 暂换为 $33/25$，仅核重排等式。共 12022 个形式阶对、25 个类、79 颗真正惰性素数，4 颗在小测试面板中。对其余素数遍历四种 parity 和两个指数，比较模幂符号、fibrekit 的零解数、所有非零目标的最大命中数。用四个给定有理向量核类内扣款与 $T$ 坐标一致、带符号余项用 (186) 右侧某给定 $\lambda$ 估计的方向、正部和截顶。共 16 个组合，4 次严格截顶。小表的筛除条件为测试用，不声称在此范围有 (203)，也没有把一次 $\lambda$ 的示例当成最小值计算。
