# 旧集有序项逐行删去重项

## 1. 同一轮、同一次目标选择（P-GRH-112 续）

沿用 [PAST §§1–2](PAST.md) 的反例历史、原 schedule C、同一 parity、每颗一个预先固定的目标。以下为 (419) 取 $\rho=0$ 的另一笔旧集付款。不用 GRH。只动 $q>31$ 的行，$\kappa_q=1$。在旧集这一轮的真实低位点上，令 $s=\sum_i\tau_i$，$o$ 为并集比例。D-CRIT §2 (1) 给 $0\le\tau_i\le1/L_i\le1/q$，且 $o\le s$。给定整数 $k\ge0$ 及 $y=k/q$，在每行选择至多 $k$ 个列号 $E_i$。则
$$
             o(o-y)_+\le s(s-y)_+
              \le\sum_i\sum_{j\notin E_i}\tau_i\tau_j .            \tag{829}
$$
因为每行至多去掉 $y\tau_i$，其余各项非负。这里删的是**计价式的有序项**，原历史和坏点集均不变。列号可用目标决定，取定后不随实际低位点变化。无须 $j\in E_i\Leftrightarrow i\in E_j$。

在 [PASTFIX §§1–2](PASTFIX.md) 的任一轮用 $M_{ij}(a,b)$ 表示两端指定类型的价格，含低位 Haar 放大及该处全部上整。用 $L_i(a)$ 记以下多重集
$$
 \{M_{ii}(a,a)\}\ \cup\
 \big\{\max_{b\in B_j}M_{ij}(a,b):j\ne i\big\},
$$
$B_j$ 由非零型和该 parity 可活跃的零型构成。对 $L_i(a)$ 去掉 $k$ 个最大值，不足则去空，余和记为 $T_i(a,k)$。取行类型为 $a$ 时就用该删除，故
$$
 \mathbb E[o(o-y)_+]\ \le\ \sum_i\max_{a\in B_i}T_i(a,k).           \tag{830}
$$
亦可与原未删上界取小，$k\ge1$ 时还可用统一去自项的 (314) 价格。各方案均是对同一 $o(o-y)_+$ 的独立上界。计算只在 $k=1$ 用去自项方案。对 (653)，先取能给第一笔全价的删除方案。第二笔仅含该方案余项中两端都不读 3 的项，可用全价、或用**不删除的**原不读 3 子表价。按段取小成立。这里沿用 THREE §6.1 的核验，且 [oldparam.py](code/oldparam.py) 又对所有被改的轮检查原价低于逐点截顶候选。$q>4999$ 完全沿用原账。

## 2. 删项的另一面是动作加价（P-GRH-112、129 续）

设 $h=1-1/r,\ 1<m<\infty,\ w=m/(m-1),\ \lambda=\sigma/(1+w\sigma)$，$\sigma\ge0$。在 (419) 用 $\sigma o(o-y)_+$，在 (417) 用
$$
 \frac{\Phi(wx)}w-Q_y(h-wx),\qquad
 Q_y(z)=
 \begin{cases}
 0&z\le y,\\
 (z-y)^2/w& y<z\le(1+w\sigma/2)y,\\
 \lambda(z-y/2)^2-\sigma y^2/4&z>(1+w\sigma/2)y.
 \end{cases}                                                       \tag{831}
$$
先固定 $o$，用 PAST §2.1 的 $s=1$、$h'=(h-o)_+$，确有 $h'\le t_0+a$。于是支付 $2ta+2d+mb^2$ 后余项至多 $\Phi(wx)/w-(h-o-wx)_+^2/w$。再支付旧项，由
$$
 Q_y(z)=\min_{o\ge0}\{(z-o)_+^2/w+\sigma o(o-y)_+\}
$$
即得 (831)。具体可取 $o=y$ 及 $o=(z+w\sigma y/2)/(1+w\sigma)$ 中的较大者，在 $z<y$ 时取 $y$ 即可。两段在截点处导数相等，$Q_y'$ 非负非降、斜率介于 0 和 $2/w$。故 (831) 对 $x$ 非降凸，增量对 $r$ 非降，$r=1$ 时非负，足够执行 PAST §2.2。$y=0$ 就是原式。

在 $q>97$ 可继续用 [TANGENT §1](TANGENT.md) 的两支，即把 (567) 的 $w\lambda(h-z)_+^2$ 换成 $wQ_y(h-z)$。在 $z\ge v/2>1/2$ 处罚项为零，同一支撑线仍适用。第一支对 $z$ 的导数不小于 $F'_{v/2}(z)$，不大于 $v$。这两个界及其随 $r$ 非降保证 (568)、(575)、(823) 全部适用。组内 $k$ 不变，沿 [OFFSET §3](OFFSET.md) 将轮素数从组首 $l$ 增至 $p$ 时，$k/p$ 和 $a_p y_l$ 都不增，其中 $y_l$ 是 (426) 的记录量。由最小值表达式，$pQ_{k/p}(h-a_p y_l)$ 不减。因此 (826)、(827) 保持原式，$37\le p\le97$ 的单颗轮只用 (831)。

### 2.1 整数动作界

对 $1/2\le\eta\le1$，
$$
 Q_y(z)\ \ge\ \lambda(z-\eta y)_+^2-\sigma(1-\eta)^2y^2 .          \tag{832}
$$
确实 $o(o-y)_+\ge(o-\eta y)_+^2-(1-\eta)^2y^2$。在 $o\le y$ 右边非正，$o\ge y$ 时差为 $(2\eta-1)y(o-y)$。加上 $(z-o)_+^2/w$ 取最小即得。代码在 $m_0<M,\ \tau=2^{m_0},\ S=2^{48}$ 的格上取 $\eta=1,1/2$。对 (429) 的同一 $D$ 及罚率向下的同一个整数，分别令横坐标、额外付款为
$$
 \left\lceil4096(w\tau y_l+\eta k)/l\right\rceil,\qquad
 \left\lceil S\sigma(1-\eta)^2 k^2/(l\tau)\right\rceil.            \tag{833}
$$
先分别**最大化**再取小，最后与上端支撑线的价格取大。若额外付款不小于 $SD$，第二个最大值加付款至少是 $2SD$，可略；两横坐标截于 2048 后相同也可略。合并层沿用无罚项上界。$k\le6$、$\sigma\le1.8$、$l\ge37$ 在 $k>0$ 时成立，代码逐格查额外付款 $\le S$，加至 $2SD<8192S$ 亦在 64 位内。动作上界始终不超过原无罚项的 $2SD$，后续位宽不变。

## 3. 参数和独立检验

10、(425) 采用 OFFSET 的全部参数。以下第一行是段的含端点右界，左界开，从 31 起。

|$q\le$|47|67|97|151|199|251|397|499|601|997|1999|4999|以后|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$k$|1|1|2|2|2|3|3|4|4|5|6|6|0|

每段原始未加权整数见 [oldparam.txt](code/receipts/oldparam.txt)，末行才乘 $\sigma$。前十二段 141407 颗、658 轮、50578861 个有序项，全价加权和从上整 .003069097612426 到 .001424248347954，**两份整数上界的精确差**向下至 $10^{-15}$ 为 .001644849264472。还要另计 $W_*$ 的上升和首轮核分支。逐行插入排序用至多六个有符号 128 位整数，界沿用 PASTFIX §2。

在本目录先按 PASTFIX §2 重放旧集，再运行

~~~sh
bash code/oldshift.sh 4999
cmp .work/oldshift_4999.csv code/receipts/oldshift_4999.csv
python3 -I -B -S code/oldparam.py | cmp - code/receipts/oldparam.txt
python3 -I -B -S code/pastfixed.py 32768 test shift | cmp - code/receipts/oldpanels.txt
python3 -I -B -S code/oldaction.py | cmp - code/receipts/oldaction.txt
~~~

每轮未删价均与 PASTFIX 对应列整数相同。独立 Python 在 25 组各取首尾五颗，共 5500 个无序项与 parity 的组合，直接枚举 3585 次类型选择，核对 1750 个行与 $k$ 组合及 13272 次完整选择后的余项。另以有理数比较 (831) 的 14994 个直接值、2142 次 (832) 和 58212 个动作点，其中按各段最大值的两种上界比较，417 组严格以 $\eta=1/2$ 为优。
