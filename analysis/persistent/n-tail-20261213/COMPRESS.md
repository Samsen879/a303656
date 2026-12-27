# 保留低位支撑和长轴方向的正定上界

## 1. 比 (E3) 更紧的平方和（P-NTAIL-77 · PROVED）

这里针对原 T。沿用 [ENERGY.md §1](ENERGY.md) 的 $(h,g),q,m,n,s,t,H,L,r$，$q$ 为 top，$h=ms,\ g=nt,\ L=\max(s,t),\ r=[m,n]$。定义
$$
 J_p=\min_{a\mid m_p,\ b\mid n_p} ab\max(h_p/a,g_p/b)^2,\qquad
 M_p=H_p/\sqrt{J_p},\qquad \epsilon_p=\operatorname{sgn}(h_p-g_p).
                                                                  \tag{K1}
$$
本篇的 $J_p$ 为一个整数，与 R01 的支撑集合不同。用 $a=b=1$ 及 $\max(x,y)^2\ge xy$ 得 $h_pg_p\le J_p\le H_p^2$，故
$1\le M_p\le H_p/\sqrt{h_pg_p}$。$J_p=h_pg_p$ 当且仅当 $s_p=t_p$。确实等号要求 $h_p/a=g_p/b$，读出 $q$ 部；反向取 $a=m_p,b=n_p$。

对同轮的两端 $p,w$，令
$$
 u=\gcd(m_p,m_w),\quad v=\gcd(n_p,n_w),\quad d=\gcd(r_p,r_w),\qquad
 R_{pw}=
 \begin{cases}
 \min(M_p,M_w)&\epsilon_p=\epsilon_w,\\
 1&\epsilon_p\ne\epsilon_w .
 \end{cases}
$$
记 $x_{pw}=\mathbf1_{3\mid d,\ 3\nmid uv}$，取 $\eta=5627/5000=1.1254$。即在低位 3 同时出现，但在两端各自只出现于不同轴时付一次修正。设
$$
 K_{pw}=\kappa_q I([r_p,r_w])
  \frac{\sqrt{uv}}{H_p H_w}\ R_{pw}\ \eta^{x_{pw}},              \tag{K2}
$$
不同 top 时为 0。对同一阶的多个素数仍分别计数，自配对也用此式。

**结论。** $K$ 在每个有限面板上是非负元素的 Gram 矩阵。原 T 的 (9) 和 (E3) 之间有**逐个有序项**的夹逼
$$
 \kappa_q I([r_p,r_w])\, C^*_{pw}\ \le\ K_{pw}\ \le\
 \frac{\kappa_q I(r_p)I(r_w)}{I(uv)}
 \frac{\sqrt{uv}}{(H_p^2 h_p g_p H_w^2 h_w g_w)^{1/4}} .        \tag{K3}
$$
两端都等阶时全部为等号。右侧是 (E3) 展开后的项。因此可把 [HEIGHT.md (H4)](HEIGHT.md) 的平方范数换成 (K2) 的平方范数。对每个有限 $M$，先用同一份原生计数 $b_Y(h,g)$，按每种阶计算一次 (K1)，然后在特征坐标里按计数求和再平方即可。§2 会给出完全非负的特征坐标。此处的夹逼不要求原 (9) 本身正定，后者实际上不成立，见 [GRAM.md](GRAM.md)。

### 1.1 两个逐项比较

(E4) 的分子等于
$$
 \min_{j=p,w}\frac{H_j}{\max(h_j/u,g_j/v)} .
$$
在 (K1) 中对两端各取 $a=u,b=v$，就得到 $\sqrt{uv}\min(M_p,M_w)$ 的上界。若 $\epsilon_p\ne\epsilon_w$，两端合起来有一个长轴为 $h$、一个长轴为 $g$（相等时任取）。分子至多 $\min(u,v)\le\sqrt{uv}$。乘原来的 inflation 以及 $\eta^{x_{pw}}\ge1$，得第一式。第二式用
$$
 R_{pw}\le\sqrt{M_p M_w}\le
   \sqrt{\frac{H_p H_w}{\sqrt{h_p g_p h_w g_w}}},\qquad
 I([r_p,r_w])\eta^{x_{pw}}\le I(r_p)I(r_w)/I(uv).
$$
后一步因为 $[u,v]\mid d$，若 $x_{pw}=1$，右端与未乘修正的左端之比至少 $I(3)=4/3>\eta$。

**(K1) 在一种明确的逐端放宽中是最小的。** 在形式奇阶对上，对所有同方向 pair 用 $\sqrt{uv}\min(M_p,M_w)$ 放宽上述分子。固定一端 $p$，若 $h_p>g_p$，给定 $a\mid m_p,b\mid n_p$，令另一端 $(h_w,g_w)=(a q^k,b)$，其中 $k\ge1$ 足够使 $aq^k>b$。则 $u=a,v=b$，另一端给出的分子正为 $a$，不小于 $p$ 端的分子。于是必有 $M_p\ge H_p/(\sqrt{ab}\max(h_p/a,g_p/b))$。交换两轴处理 $h_p<g_p$，相等时自配对需要 $M_p\ge1$。取上确界恰得 (K1)。这是保留该逐端标量结构的最优性，不要求构造的另一端来自真实素数。

## 2. 为什么只在 3 处需要修正（P-NTAIL-77 续）

先分离 $I([r_p,r_w])=I(r_p)I(r_w)/I(d)$。对一颗低位素数 $\ell<q$，令 $a=v_\ell(m_p), b=v_\ell(n_p)$，另一端为 $a',b'$，$t=\sqrt\ell$，$\gamma=1-\delta_\ell$。局部矩阵为
$$
 (\sqrt\ell)^{\min(a,a')+\min(b,b')}
  \gamma^{\mathbf1_{a+b>0,\ a'+b'>0}}\,
  \eta^{\mathbf1_{\ell=3,\ a+b>0,\ a'+b'>0,\ \min(a,a')+\min(b,b')=0}}.       \tag{K4}
$$
各个 (K4) 的乘积就是 $\sqrt{uv}\,\eta^{x_{pw}}/I(d)$。暂许把 $\ell=3$ 的 $\gamma\eta$ 换为一个 $\beta\in[\gamma,1]$，其它素数取 $\beta=\gamma$。

### 2.1 四个状态判别全部幂次

先将 $a,b$ 各压到 0 或 1。记 $0=(0,0), A=(1,0),B=(0,1), C=(1,1)$。在 $0,A,B,C$ 次序下得到
$$
 \begin{pmatrix}
 1&1&1&1\\
 1&u_0&\beta&u_0\\
 1&\beta&u_0&u_0\\
 1&u_0&u_0&v_0
 \end{pmatrix},\qquad u_0=\gamma t,\quad v_0=\gamma t^2 .        \tag{K5}
$$
所有使用的参数都满足 $v_0>u_0>1\ge\beta>0$。用第一项配方，余矩阵将右下三阶块所有元素减去 1。在反对称方向 $(1,-1,0)$ 上特征值为 $u_0-\beta>0$。剩余两维取对称单位向量及最后坐标，右下项为 $v_0-1>0$。故半正定等价于
$$
      (u_0+\beta-2)(v_0-1)-2(u_0-1)^2\ge0 .                    \tag{K6}
$$
令 $w_0=1,w_i=t^i-t^{i-1}$（$i\ge1$）。在四状态核上加
$$
 \gamma\sum_{\substack{i,j\ge0\\\max(i,j)\ge2}} w_i w_j\,
     \mathbf1_{i\le a,j\le b}\mathbf1_{i\le a',j\le b'}
                                                                  \tag{K7}
$$
就还原任意幂的核。因为两维增量分别望远镜求和，且当一端状态为 0 或横跨两轴而无共同低位时，(K7) 等于零。各增量为非负向量的外积。所以 (K6) 既必要又充分，必要性只需考察四个状态。

$\beta=\gamma$ 时 (K6) 的左端化为
$\gamma(t-1)(\gamma t^2-2t+1)$。未调整的条件即为
$$                   \delta_\ell\le(1-1/\sqrt\ell)^2 .           \tag{K8} $$
原 schedule C 对 $5\le\ell\le31$ 及 $\ell\ge37$ 均符合（分别只须 $t\ge2,t\ge4$），而 $\ell=3$ 违反。将 $\gamma=3/4,\ t=\sqrt3$ 代入 (K6)，得到 $\beta$ 的准确下限
$$
           \frac{63}{20}(2-\sqrt3)<\frac{16881}{20000}=\gamma\eta .
$$
严格不等式可用 $3\cdot63000^2>(126000-16881)^2$ 验证。在只改变这一局部交叉数的类中，该下限不能下降。选有理 $\eta$ 是为方便整数重放。

### 2.2 全非负的平方和

所选参数使 (K5) 正定，且有显式非负因子分解。以 $A,C,B,0$ 次序作 Cholesky。第一列除以 $\sqrt{u_0}$ 逐项正，消去后在 $C,B,0$ 之间三个非对角项依次为 $u_0-\beta,0,1-\beta/u_0$。再消去 $C$ 后，$B,0$ 间的非负值不变。正定性保证全部主元正，逐列即得非负系数。这里每一步对当前矩阵取第一列除以主元平方根，再扣掉该向量的外积；余矩阵在剩余坐标上正定由配方得到。

以这些列和 (K7) 的各列为局部坐标，相乘作为整个低位的坐标 $v_p(\alpha)$，$\alpha$ 取每个 $\ell<q$ 的列号。任意固定截断都只需有限个非零列。写同轮
$$
 R_{pw}=1+\sum_{\sigma=\pm1}
   \int_1^\infty \mathbf1_{\epsilon_p=\sigma,\ M_p\ge z}\,
                 \mathbf1_{\epsilon_w=\sigma,\ M_w\ge z}\,dz.
$$
$\epsilon_p=0$ 时 $M_p=1$，无须再加一组。于是对任意非负计数 $c_p$（允许将相同阶合并为一行）设 $y_{p,\alpha}=c_p I(r_p)v_p(\alpha)/H_p$，有
$$
 \begin{split}
 \mathcal D(c)&:=\sum_{p,w} K_{pw}c_pc_w\\
 &=\sum_q\kappa_q\sum_\alpha\left[
 \left(\sum_{p:q_p=q}y_{p,\alpha}\right)^2
 +\sum_{\sigma=\pm1}\int_1^\infty
 \left(\sum_{\substack{p:q_p=q,\ \epsilon_p=\sigma\\ M_p\ge z}}
               y_{p,\alpha}\right)^2\,dz\right].               \tag{K9}
 \end{split}
$$
每个截断上的等式来自展开有限和，积分是有限阶梯。因子和计数均非负。任一面板增大，(K9) 单调，所有有限截断均可在同一套坐标中使用 Cauchy。与直接对 (E2) 有符号部分和取上确界相比，这里连单个坐标都无相消。不能据此对 $C^*$ 直接作 Cauchy。

### 2.3 代入检查

`python3 -I -B code/compress.py` 对 $\ell=3,5,7,31,37,101,997$ 的 0–5 次幂核对 9072 个局部矩阵元素，检查 (K6)，并检查未修正的 3 确实不满足。$t^i$ 先用 $t^2=\ell$ 约到一次再用有理数表示两个系数。再对 $p\le24000$ 的全部 1339 个惰性素数所生 13863 个同轮有序项比较 (K3)，其中 10589 项与原价相等，4985 项与 (E3) 相等，200 项用 3 交叉修正。另把 $m\in\{1,3,9,5,15\}$、$n\in\{1,3,25,5,15\}$、$s,t\in\{1,7,49\}$、$\max(s,t)>1$ 的 200 个形式阶组合全部两两配对，40000 项通过，含 4608 个 3 交叉项。全部比较通过平方或四次方化成有理数。

## 3. 完整前缀与范数（P-NTAIL-81 · FINITE COMPUTATION）

设 $A$ 为 $10^7<p\le400000000$ 的全部惰性素数，仍用原 schedule C。按两阶汇集计数 $a$。计入自配对及所有同轮有序异素数项后，
$$
 0.003949149828786818\le\mathcal D(a)
 \le0.003949149956599461,\qquad
 \sqrt{\mathcal D(a)}\le0.062842262504 .                      \tag{K10}
$$
直接的 (9) 上界为 $0.002790843004144$，原 (E3) 上界为 $0.005529109614219$。下表为 $10^{18}$ 倍向上端点。对角总共至多 0.001366408697647018，异素数两个方向合计至多 0.002582741258952443。

|top|素数数|$s_p\ne t_p$|$\mathcal D$ 上格点|
|---|---:|---:|---:|
|3|2|1|1280|
|5–31|4858|416|258188140510074|
|37–97|49135|1496|1050834007067865|
|101–997|838960|4808|2319768410146493|
|1009–9973|2040203|1432|303046021108153|
|$>9973$|7403162|204|17313377765598|

**枚举。** 对 $4i+3>3$ 用 Eratosthenes 筛，逐因子试删 $(p-1)/2$ 求两阶。阶始终整除候选；试删失败的素因子在其余试删后仍不能删去。末尾复验两幂。按 $q$ 排序，$q=3$ 时 $r=1$，其余 $q\ge5$ 有 $r\le4\cdot10^7$。只在这个较短范围建最小素因子表，合数的最小素因子 $<65536$。当 $s_p=t_p$，直接用 $J_p=h_pg_p$；其余 8357 个素数穷举两套约数。得到 10336320 个素数与 5499549927 个无序异素数对，两方向由最终求和乘 2 计。$x_{pw}=1$ 的有序项数为 190822490。

**格点。** 令 $W=2^{52},P=2^{22},G=2^{72}$，取整数
$$
  R_p=\lceil W/H_p\rceil,\quad C_p=\left\lceil W/\sqrt{J_p}\right\rceil,
 \quad F=\left\lceil P\sqrt{uv}\right\rceil .
$$
$R_p$ 和 (K2) 的 $R_{pw}$ 区分。$C_p$ 用 $\lceil\sqrt{\lceil W^2/J_p\rceil}\rceil$，所有根号以整数平方纠正初猜。未乘 inflation、$\kappa_q$ 和 $\eta^{x_{pw}}$ 的项在 $1/G$ 格上的上界为
$$
 \left\lceil\frac F{2^{54}}\begin{cases}
 \min(C_pR_w,R_pC_w),&\epsilon_p=\epsilon_w,\\
 R_pR_w,&\epsilon_p\ne\epsilon_w
 \end{cases}\right\rceil .
$$
下界将每个 $R,C,F$ 均减一再向下取整。因 $2^{54}=W^2P/G$，两端由单调性得出。按每段、两类低位素因子数、是否对角、是否交叉 3 分桶。对照 [HEIGHT.md](HEIGHT.md) 的 `ex400.txt`，逐桶对角数和异素数对数相符。最后只做有理运算。

阶均 $<2^{28}$，$J_p$ 的候选最坏小于 $2^{112}$，保留的最小值小于 $2^{56}$。$uv\le(4\cdot10^7)^2$，根号内部均小于 $2^{105}$。$C_p,R_p\le W$；再乘 $F$ 前显式检查 128 位上限。右移并向上后每项不超过 $2^{74}$，同桶数目 $<2^{33}$，128 位累加足够。

## 4. 更弱的 signed gcd 输入（P-NTAIL-82 · CONDITIONAL）

取 $Y=400000000$。对每个奇阶对 $x=(h,g)$，$D=[h,g]>1$，记 $b(x)=b_Y(h,g)$，由 [HEIGHT.md (H1)–(H3)](HEIGHT.md) 的**整数 gcd、符号筛、奇偶和高度**给出。$b_{\le M}$ 只保留 $D\le M$。定义一个只用已知 $A$ 和给定阶对的有理数函数
$$
 L_A(x)=\sum_{\substack{p\in A\\q_p=q_x}}
 \frac{\kappa_{q_x}I([r_p,r_x])}
 {\max\left(H_p\max(h_x/u,g_x/v),\,H_x\max(h_p/u,g_p/v)\right)},
 \quad u=\gcd(m_p,m_x),\quad v=\gcd(n_p,n_x).
$$
这里按 (E4) 直接用实际 (9) 的价格。$L_A$ **不依赖** $p>Y$ 的阶分布。定义
$$
 \mathcal P(M)=\mathcal D(b_{\le M})+2\sum_{x:D_x\le M} L_A(x)b(x).    \tag{K11}
$$
$\mathcal D$ 可以完全按 (K9) 用非负平方计算。$L_A$ 的求和有固定上限。每个 $M$ 只用确定的有限个整数和代数数，不需要分解剩余大 gcd，也无需给不同 $M$ 选共同的符号或 targets。

**单个假设 $S_{\rm lin}$ 逐字。** 取 $Y=400000000$，用 (H1)–(H3)、(K1)、(K9)、(K11) 的定义，对每个正整数 $M$ 都有
$$                        \mathcal P(M)\le0.04120915.             \tag{K12} $$
**结论。** $S_{\rm lin}$ 推出原 T。给定任意有限 $V$，补齐 $A$。余下所有成员的 $D$ 取有限上限 $M$，两阶的实际重数逐点至多 $b_{\le M}$。$A$ 内按原价收，$A$ 与余项的两个方向用 (K11) 的线性项，余项内部由 (K3) 控制。于是
$$
 B_V\le0.002790843004144+\mathcal P(M)
 \le0.043999993004144<0.044 .
$$
没有将 (9) 假定为正定。这里不需要把某个 $P_{q^-}$ 作为算术输入；T 的判断与 targets 无关。由 T 转 (N) 时，按 R01/S1 §10 (13)–(14) 在同一完整历史上使用 P-NTAIL-04 的旧集余量。这不改变零目标整线的处理和原共同低位 Haar 恒等式。

### 4.1 不读 $A$ 单项的略强假设

以下给另一个独立的单一假设。取 $Y=400000000$，按同一 (H1)–(H3) 置 $b$，只保留 $200001<D\le M$ 的部分 $c_M$。**假设 $S_{\rm cmp}$ 逐字为**
$$
        \text{对每个正整数 }M,\qquad \mathcal D(c_M)\le0.0223779.   \tag{K13}
$$
**则 (K12) 成立。** 对 $D\le200001$，P-NTAIL-13、14 给 $b$ 仅有两项，都是 1，正好是
$$
        (h,g)=(93987,10443),\quad (178215,35643).
$$
此计数记为 $a'$。它在 (K9) 下的范数至多 0.000070106947，由 (K3) 和 (E3) 的整数表得到，亦可直接相加两个不同 top 的项。令
$y=0.000070106947+0.149592446334$，后一数的平方大于 $0.0223779$。则 $\sqrt{\mathcal D(b_{\le M})}\le y$。由 (K3) 及 (K9) 的 Cauchy，
$$
 \mathcal P(M)\le y^2+2\cdot0.062842262504\,y
 \le0.041209146775196<0.04120915 .
$$
所以 (K13) 和 (K12) 都是比 (H4) 的 $1/50$ 要求更宽的充分输入。这里的宽松性来自核的逐项支配和数值界，不主张某两个未证命题逻辑上不等价。

**若只求 (N)**，把 (K13) 的唯一上界改为「对每个正整数 $M$，$\mathcal D(c_M)\le0.0249$」也足够。在全部先前新旧 targets 的真实分布下逐轮取并集比例，在以 $\kappa_q$ 加权的直和中用三角不等式，正如 [HEIGHT.md §3](HEIGHT.md) 末段。此时 $A$ 段可用 (9) 的**实际上界**开根号。由 (K3) 控制后两段：
$$
 \sum_q \kappa_q\|\alpha_{V,q}\|_2^2
 \le(0.052828429886+0.000070106947+0.157797338381)^2
 \le0.044392751832194<0.0444 .
$$
[P-NTAIL-04](RESERVE.md) 独立合计的余量 $11102494673985561/250000000000000000>0.0444$，按 (14) 得 (N)。若只使用 0.044，改为 $\mathcal D(c_M)\le0.0246$ 时同法上界为 0.043991877817252。两种结论都只涉及真实并集的二阶费用，没有在 0.0249 或 0.0246 下断言原 T。所有无穷假设仍未证明。

## 5. 线性项的数值与重放（P-NTAIL-81 续）

在 $M=200001$ 的非空检验中，(K11) 的两项分开取值。$A$ 中有 3107 个素数与第一项同轮，5687 个与第二项同轮，合计 8794 个。逐个用 $10^{-19}$ 的格点对未乘 inflation 及 $\kappa_q$ 的有理项取下界和增加一格的上界，最后按素因子数聚合。对 $\mathcal D(a')$，每项用 (K2) 的有理平方夹到 $10^{-24}$。得到下列 $10^{20}$ 倍的区间：
$$
 \begin{array}{lrr}
 &\text{下}&\text{上}\\
 \sum_x L_A(x)a'(x)&6172387518054&6172388078410\\
 \mathcal D(a')&491498395505&491498395506\\
 \mathcal P(200001)&12836273431613&12836274552325
 \end{array}
$$

本目录下重放，§3 完整大窗耗时约 1563 s，$L_A$ 两项重筛约 25 s。预先按 [HEIGHT.md §4](HEIGHT.md) 核对 `ex400.txt` 和 `native200.csv`。只查合计时已有收据。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/compress.cpp -o .work/compress
g++ -O3 -std=c++17 -Wall -Wextra code/linear.cpp -o .work/linear
python3 -I -B code/compress.py
python3 -I -B code/compress_check.py test .work/compress
timeout 4200 .work/compress 10000000 400000000 > .work/comp400.txt
timeout 200 .work/linear 10000000 400000000 59 93987 10443 109 178215 35643 > .work/linear.txt
cmp .work/comp400.txt code/receipts/comp400.txt
cmp .work/linear.txt code/receipts/linear.txt
python3 -I -B code/compress_check.py summary code/receipts/comp400.txt code/receipts/ex400.txt
python3 -I -B code/linear.py .work/linear code/receipts/linear.txt
```

两份输出 SHA-256 分别为 `d5c3d43bf24334562a78092db7a02f14fc2598f156a4a132383c0deb8f837d3f` 和 `17df9f2f6d0cf8a1c977efd818d338678f167981d609e0e51053798ad3bb8003`。Python 在 $(3,200],(3,2000],(5000,12000],(3,24000],(74000,80500],(1993000,2000000]$ 六个窗口，用 fibrekit 和逐项有理平方手段验证 (K10) 的所有相应桶，另在四窗选取 203 个阶对，逐个核对 $L_A$ 的 979 个同轮输入和两个端点。`linear.py` 同时用分数检查 §4 的全部门槛。

## 6. 把线性项与完整共同阶前缀一同推进（P-NTAIL-93 · FINITE COMPUTATION）

补算全部 $200003\le D\le300001$ 的 50000 个奇整数。按 §4 的 $Y=4\cdot10^8$，$b_{\le300001}$ 在该窗口新增 4 个非零格，计数均为 1，均为 $h=g=D$。加上原先两格，合计 6 个，记为 $a''$。它们逐格与真实惰性素数计数相等。完整表如下。

|$D$|$p$|$h$|$g$|top|$A$ 中同轮数|
|---|---|---|---|---|---|
|93987|1685186911|93987|10443|59|3107|
|178215|8705089891|178215|35643|109|5687|
|221707|531653387|221707|221707|221707|44|
|223923|824484487|223923|223923|10663|896|
|249443|1245718343|249443|249443|5801|1552|
|295121|5415470351|295121|295121|701|5524|

**完备性。** 新程序按 $D$ 增加 2 分别乘 81 和 625 更新两个幂，直接计算 $G(D)=\gcd(9^D-1,25^D-1)$。两边 2 部恰为 8，由 $D$ 奇可知。对每个素数 $\ell\mid D$，把当前余数与 $G(D/\ell)$ 的 gcd 取出后饱和去尽。只需在当前余数上对两轴模幂。余下的每一素因子均有共同阶 $D$，故为 $1\bmod 2D$。试除这一进程中至 $10^7$ 的所有整数即得 $J_D(10^7)$，因为任何会删去的素因子都不可能比试除数大，所有应删素数自身也会被试到。非 1 者的最大位长在程序中检查为不超过 4000。对 $3\le D\le10001$ 用同一程序与 P-NTAIL-13 的另一实现逐行相符。仅重放收据中的非 1 行不能验证没有遗漏，须重算两段 gcd。

新增 469 个非 1 的 $J_D(10^7)$ 和 474 个不同素因子。两窗总计 852 个非 1、858 个不同素因子，最大为 15559324741。对全部记录用 Python 重算素性、两阶、共同阶及同余成立的准确素数幂。惰性者共 345 个，等阶 224 个，$H<D$ 有 6 个。286 轮、150 个有序异素数项，(9) 费用在 $[17562920147552,17562920147553]\cdot10^{-18}$。这里 $p$ 没有上限。再从这些原生乘积中去尽 $p\le Y$，对剩余 17 个非空签名格逐格用 (H1)–(H3)。$a''$ 仅由这些**未分解**剩余值的高度、符号和模 4 计算，和独立分解核对。

**交叉项。** 用 §3 的筛输出 $A$ 中上述六轮的全部阶对及重数，合计 16810 项。逐对计算原 (9) 的有理数以及 (K2) 的有理平方，分别向上取整和整数开方到 $10^{-30}$ 格点，上下端点每项至多差一格。$a''$ 内六个 top 互异，仅付对角，原价与 (K2) 相等，可由 (K1) 的 $a=m,b=n$ 和 $s=t=L$ 核对。用 $\langle\, ,\,\rangle_K$ 表示 (K9) 极化得到的双线性型。下表每个格点均须乘 $10^{-30}$。

|量|下|上|
|---|---:|---:|
|$\mathcal P(300001)=\mathcal D(a'')+2\sum L_A(x)a''(x)$|163375624415298245448691|163375624415298245482317|
|$\mathcal D(a'')+2\langle a,a''\rangle_K$|220238705881456934849519|220238705881456934883145|

于是 $A$ 加六项后的原 (9) 费用至多 $0.002791006379769$，$\sqrt{\mathcal D(a+a'')}\le0.062844014793021$。后一个数用 (K10) 的未舍入合计计算。这里比把两段范数直接相加更紧。§5 的格点实现也给出 $\mathcal P(300001)$ 在 $[16337561241406,16337563631080]\cdot10^{-20}$ 内，包含上表的区间。

**重放。** 前段按 [HEIGHT.md §4](HEIGHT.md) 和本篇 §5，新区间 gcd 本机 4154.3 s，最大 RSS 3616 KiB。两个交叉实现重筛各约 25 s。`native300.csv` 只含新增区间，合并时不重复标题。SHA-256 依次为 `f38f476a060dcb102e12f8749141f40aa01f92810c86ffbc5d772f6147fb3b5d` 和 `6fd8641a72f7d1b50a6dfc6e983db889d22fd2f4239f419b05647087afd0a229`。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/native_interval.cpp -lgmpxx -lgmp -o .work/native_interval
g++ -O3 -std=c++17 -Wall -Wextra code/selected.cpp -o .work/selected
.work/native_interval 3 10001 > .work/test10001.csv
awk -F, '$1=="D"||$1+0<=10001' code/receipts/native200.csv | cmp - .work/test10001.csv
timeout 6650 .work/native_interval 200003 300001 > .work/native300.csv
cmp .work/native300.csv code/receipts/native300.csv
cat code/receipts/native200.csv > .work/nativeall300.csv
tail -n+2 .work/native300.csv >> .work/nativeall300.csv
python3 -I -B code/native_check.py .work/nativeall300.csv 300001
python3 -I -B code/linear.py .work/linear code/receipts/linear.txt .work/native300.csv 300001
timeout 200 .work/selected 10000000 400000000 59 109 701 5801 10663 221707 > .work/selected.txt
cmp .work/selected.txt code/receipts/selected.txt
python3 -I -B code/selected.py .work/selected .work/selected.txt
```

## 7. 用一个不含交叉项的输入封口（P-NTAIL-94 · CONDITIONAL）

**假设 $S_{300}$ 逐字为**　取 $Y=400000000$。对每个正整数 $M$，用 (H1)–(H3) 在所有奇正阶对中取计数 $b_Y(h,g)$，只保留 $300001<[h,g]\le M$ 的部分 $c_M$。用 (K1)–(K2) 或等价的 (K9) 定义 $\mathcal D$。有
$$
                          \mathcal D(c_M)\le0.022398397.             \tag{K14}
$$

**则原 T 成立。** 对任意 $M$，$b_{\le M}\le a''+c_M$ 逐格成立。由 (K3)，$\sum L_A(x)c_M(x)\le\langle a,c_M\rangle_K$。因而
$$
 \begin{split}
 \mathcal P(M)&\le\mathcal P(300001)+\mathcal D(c_M)
                    +2\sqrt{\mathcal D(a+a'')}\sqrt{\mathcal D(c_M)}\\
 &\le0.000000163375624415299+0.022398397+
       2\cdot0.062844014793021\cdot0.149660940128011\\
 &\le0.041209149046309<0.04120915 .
 \end{split}
$$
四个舍入端点由 §6 的分数脚本验证，平方根按整数不等式向上。再按 (K12) 即得。此处对原 T 仅加强剩余数值接口，未取得 (K14) 的无穷估计。即使六格都精确也不能判定其余各格。
