# 真实的 3、5 能凑出所需的零线方向吗？

这次检查的是一种把模型中的整条线交给真实素数的办法。要让这套办法奏效，需要很多不同的素数，而且它们给出的方向还得反复对得上。借用一个已发表的数论猜想，可以证明连素数的数量都不够。无条件地，我们能排除一部分范围，也能精确指出还缺哪一项估计。两路计算彼此吻合，但离题目的实际尺度还很远。

## 1. 一句话结论

**B 档（CONDITIONAL）**。只假设 Murty–Séguin–Stewart (2019) Conjecture 1.4 的上界对 $(9^n-1)/8$ 成立，就能对每个固定 $0<v\le0.001$ 证明 WD3-count，从而证明 LAST、THIN 的这类原始请求表充分大时全部满足 (JZ2)。

## 2. 精确陈述与标签

### 2.1 计数对象

基线为 `2b1cd817f893f9400ad3fd704d34d83537c1ccf3`。逐字原文、符号和两次删除见 [WD3 §§1–5](WD3.md)。取 $u=v/12$，$V=\log X$ 为自然对数，置
$$
 C=X^{1/3+3v/2},\quad Y=X^{1/2+3v/4},\quad
 L_0=X^{1/2+23v/10},\quad H=X^{1/4-v},\quad
 T=X^{1/2+71v/30}.
$$
$\mathcal D_v(X)$ 由 $C<d\le Y$ 中无平方因子且素因子全部落在 $(X^u,X^{43v/20}]$ 的整数构成。$N_v(X)$ 数满足下列**所有**条件的不同素数
$$
 \begin{gathered}
 \ell>3,\quad \ell\equiv3\bmod 4,\quad
 L_0<\ell,\quad \log\ell\le H,\quad Y<\ell^{1-3v},\\
 h_\ell=\operatorname{ord}_\ell 9=g_\ell=\operatorname{ord}_\ell25
     =d\in\mathcal D_v(X),\qquad 5^d\equiv-1\bmod\ell .
 \end{gathered}
$$
WD3-count 要求 $N_v(X)=o_v(T)$。先固定 $v$ 再令 $X\to\infty$。THIN 取 $v=a^2,\ 0<a\le.001$。没有对趋零的 $v$ 提出一致性结论。

### 2.2 唯一使用的猜想

**(MSS₉)** 存在实常数 $K>0$ 及整数 $N_0\ge2$，使得对每个整数 $N\ge N_0$，
$$
           \omega\left(\prod_{n=1}^N\frac{9^n-1}{8}\right)
                \le K N\log N .
$$
$\omega$ 按整个乘积的不同素因子计。M. Ram Murty、François Séguin、Cameron L. Stewart，J. Number Theory **194** (2019), 8–29，[Conjecture 1.4，印刷页 10](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-stewart.pdf)，[DOI](https://doi.org/10.1016/j.jnt.2018.06.017)。原文、非退化定义和特化见 [CONDITIONAL §§1–2](CONDITIONAL.md)。只取一个实例、一个方向。常数和条件起点未有效化。

### 2.3 结果分界

|标签|本次所得|位置|
|---|---|---|
|CONDITIONAL|假设 (MSS₉) 即有 $N_v(X)\le KY\log Y=o_v(T)$，推出上述 (JZ2)|P-WD3-18，[式 (20)](CONDITIONAL.md)|
|PROVED|同阶、负号、斜率提升的充要条件。违反 (JZ2) 至少要 $(2-o_v(1))T$ 颗不同真见证|P-WD3-01–02，[WD3](WD3.md)|
|PROVED|无条件删去下述若干范围，且无截点的平均 (S) 与 WD3-count 等价|P-WD3-07–10、21，[ARITHMETIC](ARITHMETIC.md)、[SIEVE](SIEVE.md)|
|PROVED|同阶见证必须在许多阶上大量出现，同一批获配素数的每个局部斜率都须重复。最大素因子处分量相同的素数对须满足 (41)|P-WD3-12–13、15–16、26–27，[TABLE](TABLE.md)、[DIRECTIONS](DIRECTIONS.md)|
|NEGATIVE STRUCTURAL|联合阶总高度与逐项估计联合使用的定量缺口，逐指标平方根误差相加的代价|P-WD3-23–25，[LIMITS](LIMITS.md)|
|FINITE COMPUTATION|两个独立范围的精确枚举、方向与算术检验|P-WD3-03–05、11、14、17、20、22、28，[NUMERICS](NUMERICS.md)|
|HEURISTIC|按独立平方模型预测 $X^{1/2-.8v}/V^2$ 量级|P-WD3-06，[NUMERICS §3](NUMERICS.md)|
|UNRESOLVED|无条件 WD3-count、(S)、最坏表的无条件 (JZ2) 及下文所提素数对上界|[文献核对](LITERATURE.md)|

全部为 AI 推导与复核，未经过人工审阅。[结果卡](CLAIMS.md) 按结论分别标注。A303656 与原生 (N) 的状态不变。未达到 A 档，未开展 Phase 2。

## 3. 主要证明

### 3.1 条件证明只要一个底数

取 $u_0=0,\ u_1=1,\ u_n=10u_{n-1}-9u_{n-2}$。特征根 9、1 之比不是单位根，两系数 $1/8,-1/8$ 及两根都非零，故 $u_n=(9^n-1)/8$ 是原文意义的非退化二阶递推。每项 $n\ge1$ 都是正整数。

对 $\ell>3$，$\ell\mid u_n$ 当且仅当 $h_\ell\mid n$，因为 $\ell\nmid8$。于是对 $N\ge2$ 有
$$
 \omega\left(\prod_{n=1}^N u_n\right)
      =1+\#\{\ell>3\text{ 素数}:h_\ell\le N\}.
$$
额外一颗是 2，$3$ 永不出现。每颗 WD3 见证已经出现在第 $h_\ell$ 项，忽略其它限制只能增大计数。取 $N=\lfloor Y\rfloor\ge N_0$ 并用 (MSS₉)，得
$$
 0\le\frac{N_v(X)}T\le
 K\left(\frac12+\frac34v\right)V X^{-97v/60}\longrightarrow0 .
$$
这就证明了 B 档的计数结论。另有一个无条件的蕴涵（P-WD3-19，PROVED）。仅要求该乘积有 $O_v(N^{1+3v})$ 个不同素因子也足够，见 [CONDITIONAL §3](CONDITIONAL.md)。没有把任何一种上界作为无条件事实。

### 3.2 从计数到整表的亏空

对 $D>1$ 奇、$s$ 为模 $D$ 单位，指定 $c=01$ 和零 target。把 $A=2a,\ B'=2b+1$ 代入 $B'=sA\bmod D$，整行恒被一颗 $\ell$ 命中恰需 $5^D=-1,\ 25^s=9\bmod\ell$。故必须 $h_\ell=g_\ell=d\mid D$ 且 $5^d=-1$。反向，在同阶且负号已知时，两个 $d$ 阶元素生成同一群，**存在某个**单位 $s$，模 $d$ 唯一且有 $\varphi(D)/\varphi(d)$ 个单位提升。对**指定**的 $s$ 仍须查 $25^s=9$。因惰性使 $(\ell-1)/(2d)$ 为奇数，负号等价于 5 为二次非剩余，无须限定 3 的符号。

令 $D_*=X^{1/2+v/15}$。原请求模数均在 $(D_*,Y)$，见 [SCALED (B10)–(B11)](../wall-20261223/SCALED.md)。$Z_0$ 为去重后原零线数，$P\le X$ 为指定补点数，$r\ge X^{5v/2}$ 为请求最小合计重数，$k=\lfloor X^{v/5}/2\rfloor$。令 $\mathcal W(I)$ 为行集 $I$ 所有可用原生素数的并，$L_k=\max_I(|I|-k|\mathcal W(I)|)$。要证的 (JZ2) 是 $L_k\ge r/2$。

在公共环面上均匀取点，$r\le Z_0/D_*+P/X$。若 $L_k<r/2$，用所有原零线作一个行集，邻接的不同素数至少
$$
 \frac{Z_0-r/2}{k}
      \ge 2T\left(1-\frac1r-\frac1{2D_*}\right),\qquad
 \frac52-\frac15+\frac1{15}=\frac{71}{30}.
$$
先去重。第一次删 $\ell\le L_0$。第二次据 [MOMENTS §3](../wall-20261223/MOMENTS.md) 的 $\sum_{[h_\ell,g_\ell]\le t}\log\ell\le44t^{3/2}$，删 $d\le C$ 和 $\log\ell>H$。合计损失除以 $T$ 至多
$$
 X^{-v/15}+44X^{-7v/60}+44X^{-29v/120}.
$$
无平方及素因子区间从 $d\mid D$ 继承，且 $(1/2+2.3v)(1-3v)-(1/2+.75v)=v(.05-6.9v)>0$。所以余下的全是 WD3 见证。$X^v\ge2^{120}$ 时这一下界已超过 $T$，渐近为至少 $(2-o_v(1))T$。因此即使只证 $\limsup N_v(X)/T<2$，也足以推出所问的整类 (JZ2)。

**逻辑边界。** 这条链没有使用 (N)。它排除的是通过违反该特定 (JZ2) 实现转移的证书。不能把 (JZ2) 成立解释为已经排除其它 $k$、(JZ1) 的其它取法、多颗分接一行或直接的原生覆盖。匹配、一次固定目标与全部 lifts 的细节见 [WD3 §5](WD3.md)。

### 3.3 无条件的等价归约

对 $d\in\mathcal D_v(X)$ 置 $A_d=\gcd(\Phi_d(9),\Phi_{2d}(5))$，$W(d)=\omega_3(A_d)$，其中 $\omega_3$ 只数 $>3$、模 4 为 3 的不同素因子。第二项保留了负号。这里 $d>P^+(d)^2$，不会混入 $\ell\mid d$ 的非本原因子。否则写 $d=\ell m$，由无平方条件和 $\Phi_{\ell m}(z)\equiv\Phi_m(z)^{\ell-1}\bmod\ell$ 得 $h_\ell=m>\ell$，矛盾。再用 $z^d-1$ 和 $z^{2d}-1$ 模 $\ell$ 无重根，$\ell\mid A_d$ 恰给 $h_\ell=d,\ \operatorname{ord}_\ell5=2d$。不同 $d$ 不会重复同一颗。

故 $0\le\sum_d W(d)-N_v(X)\le L_0+44Y^{3/2}/H=o_v(T)$。另由 [ARITHMETIC (5)](ARITHMETIC.md) 的双侧界 $|\mathcal D_v(X)|\asymp_v Y/V$，所求**等价于**
$$
 \boxed{\quad
       \frac1{|\mathcal D_v(X)|}\sum_{d\in\mathcal D_v(X)}
       \omega_3\!\left(\gcd(\Phi_d(9),\Phi_{2d}(5))\right)
          =o_v(X^{97v/60}V).
 \quad} \tag{S}
$$
这个命题不含任何素数大小截点，也不计素数高次幂。改用 $\log\gcd(\Phi_d(9),\Phi_d(25))$ 的平均为 $o_v(X^{97v/60}V^2)$ 足够，故题述 $O_v(X^{1.6v})$ 确实够用。

### 3.4 无条件已能删去哪几段

令 $\lambda_\ell$ 为非零关系 $9^i25^j=1\bmod\ell$ 的最小 $\max(|i|,|j|)$，$e=(\ell-1)/(2d)$，$U=V/\log V$。从 (S) 出发，只保留下列条件**同时成立**的素数，所删总量仍为 $o_v(T)$：
$$
 \begin{gathered}
   (TU)^{1/3}<\lambda_\ell\le\sqrt d,\qquad (TU)^{2/3}<d\le Y,\\
   T V\,\frac{\log V}{\log\log V}<\ell,\qquad
   \log\ell\le (Y^{3/2}/T)\log V,\qquad
   e>(T/Y)VU .
 \end{gathered}
$$
此外对任意一个固定 $0<\sigma<1/3$，还可删去 $\ell\le T V^{1+2\sigma}$ 且 $e$ 在 $[V^\sigma\log V,V^{1/3}/(5\log V)]$ 内有约数的部分。并非对连续所有 $\sigma$ 的并集声称同一个界。

短关系和大素数用同一 rank 2 高度，小指标用 Brun–Titchmarsh，见 [ARITHMETIC §4](ARITHMETIC.md)。更长的小素数段用了 $P^-(h_\ell)>X^u$。对小素数 $q$，必须避开 $q\mid\ell-1$ 且 $9^{(\ell-1)/q}\ne1$ 的组合。把这些局部条件按最小公倍数展开，用无条件 Chebotarev 和 Selberg 平方权得 $T\le x\le TV^2$ 上的上界 $1000x/(\log x\log\log x)$，详见 [SIEVE §§2–4](SIEVE.md)。所引绝对常数与充分大起点未数值化。此处给出无条件部分范围，剩余区间仍然很长。

### 3.5 表的排列留下的额外限制

失败表可把除少于 $r/2$ 行外的全部行统一分配，每颗至多 $k$ 行。对获配素数的每个 $D=dm$，同 $(D,s)$ 去重只容许 $\varphi(m)$ 份不同提升。将 $m$ 在 $\sqrt{kV}$ 处分段，单颗的已配零线总比例至多
$$
      \min\{k/D_*,\, J_v\sqrt{k/V}/d\},\qquad J_v=2+8/(5u).
$$
用每个 $d$ 能支撑的行数上限，得到 [TABLE (15)](TABLE.md) 的分散要求。只靠少数异常的 $d$ 无法支撑整表。另有 (16)–(19) 所列单变量方向和补点分配的必要条件，二者都只用于同一张表。

更具体地，可以留下至少 $(2-o_v(1))T$ 颗实际获配零线的素数，使每颗在**每个**素因子 $q\mid d$ 上都在这批素数中另有至少 $\lfloor X^{12v/5}/(q-1)\rfloor\ge\lfloor X^{v/4}\rfloor$ 颗**同阶、同模 $q$ 斜率**的同伴。证明按分量逐次删去缺少同伴者。每个位置首次引发删除时，所剩可删素数已不超过该处门槛。因此每阶合计至多删 $X^{12v/5}/u$ 颗。结合上式和 $\sum_d 1/d\le e^{27}$，所失比例总和为 $O_v(X^{5v/2}/\sqrt V)=o_v(r)$。[DIRECTIONS (36)–(41)](DIRECTIONS.md) 给出原始计数与整表各自的门槛、整数整除形式及不同素数对下界。对不同 $q$ 允许不同的同伴。

特别地，只为排除失败表，可以进一步要求上述每颗的 $e>X^{12v/5}V^{3/2}/\log V$。按每阶的 Brun–Titchmarsh 上界和单位提升质量计费，至多再损失 $O_v(r/\log V)$ 行质量，详见 [DIRECTIONS (42)](DIRECTIONS.md)。这比 §3.4 的指标下端高 $X^{47v/60}/\sqrt V$ 倍，只用于表。
## 4. 数值与重放

**FINITE COMPUTATION。** 对每个奇数 $1\le d\le10^5$ 用 GMP 精确算两个分圆 gcd。下表按 $d>1,\ell>d$ 的不同配对统计，$e=(\ell-1)/(2d)$。“惰且负”要求惰性和 $5^d=-1$ 同时成立。

|阶范围|配对|$e\ge10$|$e\ge30$|$\sum\log\ell$|惰性|惰且负|惰且负模型均值|
|---|---:|---:|---:|---:|---:|---:|---:|
|至 2001|253|14|4|1923.466|208|106|111.11|
|至 100000|8566|693|226|100529.443|6882|3615|3631.47|

把 $d=1$ 的 $(1,2)$ 也算入会多一对，第一行 log 和变成 1924.159。$d\le10^5$ 中无平方、所有素因子在 $(7,251]$ 且 $d>P^+(d)^2$ 的 1568 个阶上，有 120 个惰且负配对，平方和也为 120。

独立枚举 $7\le\ell\le4\cdot10^9$ 的全部 **94982713** 颗惰性素数，比较 $h_\ell=g_\ell=d\le\ell^{1-\theta}$。两路交集的 6882 个 $(\ell,d,\text{符号})$ 逐项相同。以下节选十个 $\theta$ 中的五个。

|$\theta$|同阶|惰且负|惰且负模型均值|
|---|---:|---:|---:|
|0|60565983|32939440|32938470.85|
|1/10|1139137|287531|287405.87|
|1/4|2540|1030|1076.16|
|1/3|91|34|43.84|
|1/2|0|0|0.29|

在素数侧另限 $d$ 无平方且 $P^+(d)\le251$，共 344 对不同素数有相同的阶、惰性和负号。只有 2 对在最大素因子处同斜率，无一对在所有分量都相同。全部数据与误差界见 [NUMERICS](NUMERICS.md) 和 [DIRECTIONS §4](DIRECTIONS.md)。

**HEURISTIC。** 独立均匀平方在固定素数处给准确同阶的权重 $(2\varphi(d)/(\ell-1))^2$。负号列只对 5 确实为二次非剩余的惰性素数求和。$d\le2001$ 的全素数粗模型为 114.256，改成准确阶模型为 274.412，实测 253。“约多一倍”主要反映归一化与准确阶的区别。若对变化的模数再用均匀素数密度，带符号的总量预测为 $X^{1/2-.8v}/V^2$，相对目标小约 $X^{(19/6)v}V^2$ 倍。对权重和的上界 (6) 有证明，真实的 3、5 按该模型分布没有证明。

**样本的硬限制。** 在任一计算范围，只要保留原题 $d>C$ 或 $\ell>L_0$ 的相应条件，便有 $X^{2.15v}<2$，没有合格的阶。这里仅检验各个算术条件与缩小的代理范围，不能把实际 WD3 窗口的空集当作数值支持。

从仓库根运行。需 Linux 小端、Python 3 标准库与仓库内 fibrekit、Bash、GNU coreutils、g++（C++17）和 GMP 开发库。

~~~sh
cd analysis/persistent/wd3-20261227
bash code/quick.sh
bash code/replay.sh
python3 -I -B -S code/check_report.py
~~~

quick.sh 复核三项基线和九项小检验，检查七份 CSV 的 SHA-256，再生成汇总。replay.sh 已包含 quick.sh，另从头编译、生成双侧数据并逐字节比较。check_report.py 直接从提交的小表核对 32 行报告数据，另查逐字引文、卡片和相对链接。汇总在 `.work/tables.txt`。未提交的阶表为 1139792556 字节，生成命令在 [inert.cpp](code/inert.cpp) 首行，SHA-256 为 `67def72aee2fcf1aacb9522eefbe62cfd8eda5f4ff81d538f10ab37c06f4ddc6`。工作记录见 [LOG](LOG.md)。

## 5. 走不通的路线及原因

1. **逐项 gcd 与平均。** BCZ 对每个固定 $\epsilon>0$ 的 $\epsilon d$ 尺度，以及 S-unit、blowup 高度不等式的同类误差，都不能直接给 (S)。abc 方向的大素因子下界也没有控制剩下多少共同因子。检索到的几种平均或含 $1/p$ 权，或计算 $\gcd(n,u_n)$。未查到可直接调用的无条件共同本原因子平均。核对范围、定理编号和未核原文的 **UNVERIFIED** 标记见 [LITERATURE](LITERATURE.md)。
2. **rank 2 与阶的特殊形状。** $Y^{3/2}/T=X^{1/4-(149/120)v}$。即便删去所有 $\ell\le\exp(V^2)$，把联合阶前缀高度与所有 $n$ 上 $n^{1/2+o_v(1)}$ 量级的约数和约束放在一起，单凭这些上界仍容许比 $T$ 多约 $X^{1/4-(149/120)v}/V^2$ 倍的计数。[LIMITS §§1–2](LIMITS.md) 算出相应上确界并检验行数预算。它只说明这些不等式不够，不涉及新反模型。
3. **固定阶与固定指标。** 固定 $d$ 后素数是固定整数的因子。固定指标的约数则能用 Chebotarev。若在 $P<\ell\le2P$ 对所有按大小列出的奇指标逐项支付 $\sqrt P$ 误差并相加，账面至少 $P^{3/2}/(8Y)$，到 $P=Y^2$ 早已超过 $T$。这既未证实“直到 $d^2$ 都能处理”，也没有给 GRH 的能力划上限。见 [LIMITS §3](LIMITS.md)。
4. **排列。** 最坏表需要许多阶同时有大量见证。按行数、单位提升和局部斜率收费能推出必要的重数与分散性，但没有给真实分圆值的同斜率素数对数目一个足够小的上界。把最大素因子处共同的短关系代入 (41)，所得界除以目标仍含 $X^{3/4-(13/5)v}/V^3$，见 [DIRECTIONS (43)](DIRECTIONS.md)。

## 6. 人工最该先查的三处

1. 对照 [2019 原页](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-stewart.pdf) 的 p.10 Conjecture 1.4 与 p.11 (2.1)。核 $u_n$ 非退化、除以 8 不丢 $\ell>3$、$\omega$ 作用于整个乘积。这里决定 B 档是否成立。
2. 对照 [WD3 §§3–5](WD3.md)。查 $D_*$ 的严格来源、补点按指定请求计数、先对邻接素数去重再作两次删除，以及 (JZ2) 的推理方向。
3. 对照 [DIRECTIONS §§1–3](DIRECTIONS.md)。尤其查 (37) 的首次收费，以及应用到**已经获配零线**的素数时，用 (11) 把删除的颗数换成所失的行质量。不同分量的同伴不要求相同。

## 7. 唯一最好的下一步

**先估计同阶且在最大素因子处同斜率的不同素数对。** 令 $q=P^+(d)$，$M_{d,t}=\omega_3(\gcd(A_d,9^{d/q}-25^{td/q}))$。目标是
$$
 \sum_{d\in\mathcal D_v(X)}\frac{q-1}{d}
       \sum_{t=1}^{q-1}M_{d,t}(M_{d,t}-1)
               =o_v(X^{24v/5}V).
$$
可直接把 $M_{d,t}$ 限在 (9) 和 (42) 的交集。每一项只问两颗不同素数的乘积是否同时整除指定整数，出现一次的组对该和没有贡献。由 [DIRECTIONS (41)](DIRECTIONS.md)，这个上界足以无条件推出整类 (JZ2)。这是下一项待证命题。

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-18
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 已发表的二阶递推猜想只取一例的上半部就推出 WD3-count。
Claim type: CONDITIONAL
Polarity: POSITIVE
Exact statement(s): 每个固定 0<v≤.001，u=v/12，N=⌊Y⌋≥N₀ 时，N_v(X)≤K Y log Y=o_v(T)，故 LAST、THIN 的这类原始表充分大时全部满足 (JZ2)。
Hypotheses / conditions (verbatim): 存在实常数 K>0 及整数 N₀≥2，使得对每个整数 N≥N₀，ω(∏_{n=1}^N ((9^n−1)/8))≤K N log N。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01、02。M. Ram Murty、François Séguin、Cameron L. Stewart (2019), J. Number Theory 194, 8–29, DOI 10.1016/j.jnt.2018.06.017，p.10 Conjecture 1.4 上半部，p.11 §2 (2.1)。原文与实例见 CONDITIONAL §1。
Proof location (section numbers of this report): REPORT §§3.1–3.2，CONDITIONAL §§1–2 (20)，WD3 §§3–4。
Most fragile step: 取 u₀=0、u₁=1、r=10、s=−9，u_n=(9^n−1)/8 非退化，ℓ>3 故归一化不丢 ℓ。ω 对整个乘积只计一次。
Numerical checks done (what, code location, result): code/mss.py，前 31 项全分解，3615 个带符号配对逐项核验，见 P-WD3-20。
What this does NOT show: 没有证明该猜想、无条件 WD3-count 或原生 (N)。常数和起点取决于未证假设。
Inputs still missing for the target: 去掉该假设仍缺 (S) 的平均上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估计 DIRECTIONS (41) 中最大素因子处同斜率的不同素数对。
=== END CARD ===
~~~
