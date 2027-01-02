# 从同一批整除检验恢复不同层的交叉项

## 1. 只在给定检验之间作精确乘法（P-GRH-98 续，PROVED）

本节至 §3 不用 GRH。沿用 [RADIALHAAR §§1–3](RADIALHAAR.md) 全部记号，固定表 $B^+$。在每个 $q,\ell$ 的奇素数集 $l\le\ell$，令
$$
 f_d=L_{q,\ell,d}/D(d),\quad
 u_d=\prod_{l\le\ell}c_l^{v_l(d)},\quad
 e_{d,d'}=\prod_{l\le\ell}E^{(l)}_{v_l(d),v_l(d')}.                  \tag{3327}
$$
这里 $c_l=3/2$ 或 $7/2$ 如 (3314)，$E^{(l)}$ 指该坐标所用的 (3313)，含常数项。$u_d$ 仅是权，与 $u_p=M/q^a$ 区别。$e$ 为正半定矩阵，元素非负，除非 $\operatorname{rad}(d)=\operatorname{rad}(d')$，元素为零。

选有限集 $Z=Z_{q,\ell}$ 包含本组所有可能的 $f_d\ne0$。若只知道 $M<Y$，可用
$$
 Z=\{d:\ P^+(d)\le\ell,\quad d/\operatorname{rad}(d)<Y/(q\ell)\}
                                                                    \tag{3328}
$$
（限正奇数，含允许的 1）。因为 $\Psi_d(v)\ne0$ 蕴涵 $d/\operatorname{rad}(d)\mid v$，且 $q\ell v\le M$。若已有表，还可把整除某个 $v$ 作为保留条件。$Z$ 与实际检验的向量值无关。

取 $\epsilon=2^{-k}$，$k\ge1$。以下每一组都可在给定数据前选定数 $\rho_d$ 和集合 $G$ 满足
$$
 \sum_{d'\in Z}e_{d,d'} u_{d'}/u_d
       \le \rho_d\le D(d)\gamma(d),\qquad
 G=\{d\in Z:\rho_d>\epsilon D(d)\}.                                   \tag{3329}
$$
相容性由 (3314) 逐坐标相乘即得。总可用有理数上端或下端；用下端会多做一些与方向无关的加法。定义
$$
\begin{split}
 R_k={}&\sum_{q,\ell}\left\{
  \sum_{d\in G}(\rho_d-\epsilon D(d))\|f_d\|^2
  -\sum_{\substack{d,d'\in G\\d<d'}}
           e_{d,d'} u_d u_{d'}\|f_d/u_d-f_{d'}/u_{d'}\|^2
             \right\},\\
 V_G={}&\sum_{q,\ell}\sum_{d\in G}D(d)\|f_d\|^2,\qquad
 Q_G=\sum_{q,\ell}\sum_{d,d'\in G}e_{d,d'}\langle f_d,f_{d'}\rangle .
\end{split}                                                         \tag{3330}
$$
函数 $R_k$ 可以是负数，$Q_G$ 非负。若 $V$ 是 (3324) 左侧的任何上界，例 $\mathfrak V_{s,0}$，则
$$
\begin{split}
 P_1(B^+)&\le R_k+\epsilon V\le\mathcal H_k+\epsilon V,\\
 \left|\sqrt{P_1(B^+)}-\sqrt{Q_G}\right|&\le
                                 \sqrt{\epsilon (V-V_G)} .
\end{split}                                                         \tag{3331}
$$
两式只须 $G$ 中的原检验，保留条件比 (3321) 还可以严格。第二式还给必要条件，有利于在数量级不够时尽早终止这一路。不能将 $Q_G$ 独自作为上界或下界。

**证明。** (3322) 由正交基展开，等于每组 $Z$ 内全体 $e_{d,d'}\langle f_d,f_{d'}\rangle$ 的和。先按 (3329) 用 $\sum_{d\in Z}\rho_d\|f_d\|^2$，减去 $G$ 内两不同检验贡献的配方平方。全体不同对都这样减，余量恰为原值加上每个 $\rho_d$ 相对 (3329) 下端的超额乘 $\|f_d\|^2$。因此只减一部分仍是上界。将 $Z\setminus G$ 的对角用 $\epsilon D(d)$，提取公共项后合计，即得第一式。对只含 $Z\setminus G$ 的主子矩阵，用相同的行界，费用至多 $\epsilon(V-V_G)$。在整个正半定形式中用三角及反三角不等式得第二式。

## 2. 可逐素因子相乘的上界（P-GRH-45 续，PROVED）

为核验交叉项的数值影响，给出不需枚举 $Z$ 的计算。它可单独使用。每个 $l$ 固定 $H\ge1$。局部矩阵 $B_H$ 以 $E$ 的下标编号。

* 常数行列原样保留。
* 两个正层不超过 $H$ 时保留非对角项 $E_{h,j}$。其它非对角项置零。
* $h>H$ 时对角取 $\gamma_z(l,h)D_h$。$1\le h\le H$ 时取
$$
 E_{h,h}+
 \min\left\{\gamma_z(l,h)D_h-\sum_{j=1}^H E_{h,j} c_l^{j-h},\
   \frac{A_h U x^h(c_l x)^{H+1-h}}{(H+1+s)(1-c_l x)}
     \right\}.                                                       \tag{3332}
$$
于是按二次型顺序
$$
 E\ \preceq\ B_{H+1}\ \preceq\ B_H\
 \preceq\ \operatorname{diag}(\gamma_z(l,h)D_h),\qquad
                  B_H\longrightarrow E                              \tag{3333}
$$
（对每个有限主子式）。此处 $s$ 为 (3309) 的局部参数。

**证明。** (3332) 中两数都不小于 $\sum_{j>H}E_{h,j}c_l^{j-h}$，第一数由 (3314)，第二数由 (3313) 的末尾几何和。故所有未保留的对按 (3314) 插到对角上仍足够，得到下界。上界由第一数及保留的交叉对用同一不等式。$H$ 加一时，第一数正好减少 $E_{h,H+1}c_l^{H+1-h}$，第二数至少减少这一项，因为剩余几何和的分母也从 $H+1+s$ 增加到 $H+2+s$。新层自身的对角减少量至少是和较低正层作配对的所需量之和。这样恢复交叉项只会降低二次型。取极限用第二数趋零。全部结论不需要每个矩阵元之差非负。

如 (3322)，把 $B_H$ 换回原指数坐标，条目为
$$
 b_{l,H}(a,b)=m_a m_b \sum_{h\le a+1,\,j\le b+1}
   \frac{\psi_h(a)\psi_j(b)(B_H)_{h,j}}{D_hD_j} .                     \tag{3334}
$$
取各坐标的张量积给出上界 $P_1^{[H]}$，按 (3333) 它随 $H$ 非增，有限表上极限为 $P_1$。无需方向独立，也没有在不同素数上使用不同的历史。若要同时限于 (3321) 的检验，可把 (3327)、(3329)–(3331) 中的 $E^{(l)}$ 改为 $B_H$，因各元素仍非负且相同的 $\gamma D$ 行上界有效。此时 (3331) 第二式估计的是 $\sqrt{P_1^{[H]}}$，而第一式仍能上界原 $P_1$。

## 3. 四轮真实标签（P-GRH-84 续，FINITE COMPUTATION）

取 [RADIALLEAD §4](RADIALLEAD.md) 相同样本，1219 颗，243139 个含对角无序对。令 $A$ 为 (3320) 中间的全体 $\gamma V$ 和。下表列的是 $A/P_1$ 及 $P_1^{[H]}/P_1$ **上界**，$H$ 在所有素数取相同整数。未对整份检验再作 (3321) 截断。
$$
\begin{array}{c|r|r|r|r|r|r}
 & A/P_1& H=1 & H=2 & H=4 & H=8 & H=16\\\hline
 01&2.977265&2.935337027&1.706313596&1.195321303&1.021059987&1.000074516\\
 10&3.819464&3.770328496&2.124390325&1.307416083&1.023335756&1.000068691\\
 11&3.834824&3.785717846&2.116035780&1.287951186&1.018140339&1.000046632
\end{array}                                                         \tag{3335}
$$
在 10 类，乘 $10^{27}$ 后取下整，$P_1$、$A$ 的对角分别为 86426622464295813、330101683492384330，异对分别为 $-423818555216$、63939680713。即使正半定上界也可以改变异对项的符号。$d=1$ 的常数投影总量同单位下取下整为 7497413913663。这里的狭窄样本不能代表整个桥段。

按 [RADIALTEST §1.3](RADIALTEST.md) 生成首块并重核 RADIALLEAD §4 后，在本目录运行
~~~sh
python3 -I -B -S code/radialhaarreal.py | cmp - code/receipts/radialhaarreal.txt
python3 -I -B -S code/radialjoint.py | cmp - code/receipts/radialjoint.txt
~~~
两程序在共同 $O=0$ 处按最大素数展开。对每个 $\ell$ 用 (3322) 的原有理项乘一组矩阵元比值，分母为 (3308)，分子按下列方法选择。$A$ 用 (3334) 中把 $B_H$ 换成 $\operatorname{diag}(\gamma D)$ 的值；$d=1$ 用首项；全部 $V$ 用 $m_a\mathbf1_{a=b}$；其余列直接用 (3334)。分母严格正，因 $i<l$。较小素数中两端均不整除者仍须取比，按连续空档缓存积。逐项算到整数除法以前用精确分子和分母，共 359173 个位置，乘 $2^{168}$ 后下整，各补一单位向上。首个程序与按方向直接计算的 (3295) 六对区间逐一相等。第二个程序另对 8 个素数、2 个核、5 个 $H$ 用有理消元核对 $B_H-E$ 和 $\operatorname{diag}(\gamma D)-B_H$ 换回指数基底的前 6 阶方阵，共 160 个半正定检查。两次运行均给出相同文本。

## 4. 合并回桥段（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

GRH 使用范围与 RADIALHAAR §5 一致，(370)、(176) 只需第一族 $(1,1,1)$，其余继承 USEFIELDS、MIXPLAN §1、TOPCUT §1 的清单。取任意 $k\ge1$、(3329) 的选择和 $V=\mathfrak V_{s,0}$，在 (3296) 的 B 行可选
$$
 \Lambda_1=\min\Big\{ R_k+\epsilon V,\
     \big(\sqrt{Q_G}+\sqrt{\epsilon(V-V_G)}\big)^2\Big\} .             \tag{3336}
$$
这不超过 (3326)，无须增加方向检验。由 (3331) 与 (3296) 代入 (3203)，得到的条件仍足以推出原 (12)、(N)、LP 和另加 A2、V 的密度结论。也可对 $B_H$ 作相同计算，在同一份固定表上取小。**未证** (3336) 的所需总上界或其余份额的上界。
