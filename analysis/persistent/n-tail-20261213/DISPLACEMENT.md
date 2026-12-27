# 利用低秩位移同时捕捉所有小阶

前一篇 [CAUCHY_RANK](CAUCHY_RANK.md) 要从短向量张成的大空间中取一个系数也短的张量。这里反过来，固定一张小的整矩阵，用位移产生每个素数需要的展开。只读研究在双侧 Cauchy 分母上提出了任意右算子的版本。这条路线不需要提前列出素数及其斜率，但还缺矩阵。

## 1. 逐层计重（P-NTAIL-708 · PROVED）

$X=\operatorname{diag}(x_1,\ldots,x_m)$ 为整数对角阵。$Q$ 为秩 $k>0$ 的 $m\times n$ 整矩阵，绝对值最大条目为 $\exp h$。$G=\prod p^{e_p}$，$f_p$ 为 $x_i$ 在模 $p^{e_p}$ 下的不同值数的任意正整数上界。设对每个 $p\mid G$ **可分别选取**
$$
 S_p\in M_n(\mathbb Z_p),\qquad
 \det(x_i I-S_p)\in\mathbb Z_p^\times\quad(\text{每个 }i),\qquad
 \operatorname{rank}_{\mathbb Q_p}(XQ-QS_p)\le r_p,\quad r_p\ge1 .       \tag{DS0}
$$
则 $Q$ 的非零 Smith 因子 $b_j$（按整除序，从 0 编号）满足
$$
 v_p(b_j)\ge e_p\left\lfloor\frac{j}{r_p f_p}\right\rfloor ,
 \qquad
 \sum_{p\mid G} e_p\ln p\sum_{t\ge1}(k-t r_p f_p)_+
       \le k(h+\tfrac12\ln k) .                                      \tag{DS1}
$$
因此
$$
       \sum_{2r_p f_p\le k,\ p\mid G}
          \frac{e_p\ln p}{r_p f_p}\le\frac{4(h+\tfrac12\ln k)}{k} .    \tag{DS2}
$$

证明。在一块内选 $x_*$，把 $F=XQ-QS_p$ 的各行写为同一组至多 $r_p$ 条整行的 $\mathbb Z_p$ 线性组合。可直接取行模的基，用赋值最浅的元做主元消去对应列，再递归到剩余列。记 $B=(x_* I-S_p)^{-1}$。则第 $i$ 行为
$$
 Q_i=F_i(x_i I-S_p)^{-1}
      \equiv \sum_{a=0}^{t-1}(x_*-x_i)^a F_i B^{a+1}
                                 \pmod {p^{e_p t}} .
$$
每块右侧的秩至多 $r_p t$，叠起来至多 $r_p f_p t$。若整矩阵模 $p^b$ 等于一个整的秩至多 $l$ 的矩阵，则至多 $l$ 个 Smith 因子赋值 $<b$。确实作可逆整行列变换使左边对角化，若有 $l+1$ 个这样的主元，右边对应子块逐行除以该主元后仍模 $p$ 为单位矩阵，矛盾。代入 $b=e_p t$ 即证第一式。各素数同时应用于同一个非零 $k$ 阶子式，Hadamard 给第二式。对 $a=r_p f_p$，
$\sum_{t\ge1}(k-ta)_+\ge k^2/(2a)-k/2$，用梯形上和即可。若 $k\ge2a$ 则至少 $k^2/(4a)$，得到 (DS2)。未限制 $F$ 的大小，也没有在取子式时删掉 $S_p$ 的列。

## 2. 跨整段对数尺度的门槛（P-NTAIL-709 · PROVED）

取任意有限组惰性素数 $p>5$，
$$
 d_p=[\operatorname{ord}_p9,\operatorname{ord}_p25],\qquad
 p^{e_p}\mid (9^{d_p}-1,25^{d_p}-1),\qquad
 x_i=9^{qu_i}25^{qv_i},\quad u_i,v_i\ge0,\qquad q\mid d_p .
$$
方括号是 lcm。$q\ge1$ 为公共整数。则可取 $f_p=d_p/q$。因为所有频率均是模 $p^{e_p}$ 的 $f_p$ 次单位根，而 $p\nmid f_p$，同值模 $p$ 的两根以差商为单位而相等模 $p^{e_p}$。在 (DS0) 中可以一律取 $S_p=-\operatorname{diag}(y_j)$，其中 $y_j$ 也是 $9,25$ 的非负幂积，此时只需核位移秩。因 $d_p$ 为奇数，$-1$ 不在相应子群内。

特别地若 $r_p\le r$，$D\le d_p\le D^2$，$D>1$，$k\ge 2rD^2/q$，则
$$
       \boxed{\quad \sum_p\frac{e_p}{d_p}\le
       \frac{1}{\ln D}\sum_p\frac{e_p\ln p}{d_p}\le
           \frac{4r(h+\tfrac12\ln k)}{q k\ln D} .\quad}               \tag{DS3}
$$
仅第一不等式的写法用到 $p\ge D$。对混合阶 $3^a5^b$，将每个素数按较大素幂分配给 $\ell=3,5$ 之一，取 $q$ 为不超过 $\sqrt D$ 的最大 $\ell$ 幂，即可分两表。若对 $D=D_0^{2^j}$，$j\ge0$，每表可以做到
$r(h+\tfrac12\ln k)/(qk)\le C(\ln D)^{1-\eta}$，$D_0>1,\eta>0$，则这类素数在 $d_p\ge D_0$ 的 $\sum e_p/d_p$ 至多
$8C(\ln D_0)^{-\eta}/(1-2^{-\eta})$。因为 (DS3) 对每个有限子集成立，再取上确界。未取得该参数，特别是不能把 $D$ 到 $D^2$ 偷换成 $D/2$ 到 $D$ 而保留同一求和因子。

这只针对 $\sum 1/d_p$。一般 $H_p\le d_p$，倒数方向相反。即使 $H_p=d_p$，(9) 的异素数项也有低位因子。因此 (DS3) 没有直接推出 T。

## 3. 分离必然涨高（P-NTAIL-710 · PROVED）

不要求本节的实或有理算子 $S$ 满足 (DS0)。只要 $\operatorname{rank}(XQ-QS)\le r$，便有以下两类障碍。

* 若 $|x_i|\ge B A$，$\|S\|_{2\to2}\le A$，$A>0,\ B>1$，则
$$
          h+\tfrac12\ln(mn)\ \ge\ \tfrac12(k/r-1)\ln B .            \tag{DS4}
$$
  记奇异值降序为 $\sigma_j$，从 1 起。$B A\sigma_{j+r}(Q)\le\sigma_{j+r}(XQ)\le A\sigma_j(Q)$。第二步是将 $QS$ 在 $Q$ 最前 $j-1$ 个奇异方向截断，再加入位移，得到秩至多 $j+r-1$ 的近似，误差至多 $A\sigma_j(Q)$。该误差不小于左侧第 $j+r$ 个奇异值，取前 $j+r$ 个右奇异方向内被近似杀掉的单位向量即知。第一步同理用 $X^{-1}$。于是
  $\prod_{j=1}^k\sigma_j(Q)\le (\sqrt{mn}\exp h)^k B^{-\sum_{j=0}^{k-1}\lfloor j/r\rfloor}$。任意非零 $k$ 阶子式的绝对值夹在 1 与这个乘积之间（奇异分解限制行列后两侧正交因子子式绝对值至多 1）。用 §1 的梯形下界即得。
* 若 $S$ 为可逆的 $\mathbb Q_l$ 矩阵，$l$ 为素数，存在整数 $a$、正整数 $b$ 使 $l^{-a-b}X$ 和 $l^a S^{-1}$ 均整，则
$$
     v_l(b_j)\ge b\lfloor j/r\rfloor,\qquad
     h+\tfrac12\ln k\ \ge\ \tfrac12(k/r-1)b\ln l .                 \tag{DS5}
$$
  因 $Q-X^t Q S^{-t}=-\sum_{j=0}^{t-1}X^j (XQ-QS) S^{-j-1}$ 秩至多 $tr$，而左端整且模 $l^{bt}$ 等于 $Q$。这里无需右端每个加项分别整。再用 §1 的 Smith 论证。

(DS4) 可直接用于单边多项式除法。若 $Q_i(Y)$ 为整数行多项式，$(x_i-Y)Q_i(Y)$ 位于同一 $r$ 维空间，则在足够长的系数行（补一个尾零）上，$S$ 取右移，$\|S\|\le1$。在 §2 中若幂对互异，$k\ge16$，任取独立的 $k$ 行，至多 $k/4$ 行满足 $u_i+v_i<\sqrt{k}/4$，因为这样的两坐标各有至多 $\lceil\sqrt k/4\rceil\le\sqrt k/2$ 种选择。选余下至少 $k/2$ 行，得
$$
 h+\tfrac12\ln(kn)\ge \tfrac{q\sqrt k\ln9}{8}(k/(2r)-1).
$$
(DS5) 适用于双侧 $S=-\operatorname{diag}(y_j)$ 的任意子块，若选行的第一指数全比所选列高至少 $g$，取 $l=3,b=2qg$（两侧均按 §2 同一 $q$ 取幂）。第二指数类似。反方向可转置。两种分离都没有直接约束行列处在同一尺度的双侧全矩阵。

## 4. 形式恒等式的次数下界（P-NTAIL-711 · PROVED）

令 $x_i,y_j$ 为系数 1 的二元 Laurent 单项式，$Q$ 为元素总次数至多 $H$ 的二元有理系数多项式矩阵。假设在有理函数域上 $Q$ 秩 $k$，$( (x_i+y_j)Q_{ij})$ 秩至多 $r$，$b=\lfloor k/(2r)\rfloor\ge1$。则
$$
                        H\ \ge\ b^{3/2}/2048 .                      \tag{DS6}
$$
这也适用于逐行或逐列清 Laurent 分母以后的次数。它不控制代入整数后的高度。

取任一个非零 $k$ 阶子式 $P$。在任意坐标均属 $\mu_d$ 的点，$d\le b$ 为奇数，位移的秩至多 $r$，所有 $x_i+y_j$ 非零，按 $x_i$ 的值分行，$Q$ 秩至多 $rd$。故 $P$ 的消失重数至少 $k/2$，因为常数行变换后至少 $k-rd$ 行在该点消失。

所用两项初等计数如下。

1. $\sum_{d\le b,\ d\ \mathrm{odd}}\varphi(d)\ge b^2/512$。数 $[1,b]$ 中的两奇数有序对，去掉共同奇因子 $j\ge3$ 者最多扣掉
   $b^2\sum_{j\ge3,\ j\ \mathrm{odd}}j^{-2}\le b^2(1/9+1/25+1/49+1/14)$，尾用积分。剩余至少 $b^2/256$，按较大数分组至多为左边的两倍。
2. $L=\lfloor\sqrt b\rfloor$，$1\le u,v\le L$ 且互素的对至少 $L^2/4$，用 $\sum_{j\ge2}j^{-2}\le1/4+1/2$。除去 $\max(u,v)<L/4$ 后可知所有互素对的 $\sum\max(u,v)\ge L^3/32$。

若 $H<b^{3/2}/2048$，在每条 $(X,Y)=(T^u,T^v)$ 上，$P$ 的限制次数至多 $kHL<kb^2/2048$，所以恒零。代入同态的核由 $X^v-Y^u$ 生成，按 $X$ 除后的余式单项式有互异代入幂次。此因子在环面上重数 1，单独除去任意 $j<k/4$ 次后，剩余式在原点集上重数仍大于 $k/4$，限制仍须恒零（按 $T$ 的准确奇数阶取互异根）。故每个互不相伴的素因子均至少出现 $\lceil k/4\rceil$ 次。于是
$\deg P\ge kL^3/128\ge kb^{3/2}/1024$，矛盾。

## 5. 实测与范围

本目录运行 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/displacement.py`。148 张表（双侧清行分母的 Cauchy 块与单边余因式各半）做局部最浅主元消元并用整数行列式再核总重数，138 张下界为正，其中 59 张各因子都取等。112 次检验 (DS2)，74 次高度、24 次数值奇异值检验，316 次分离子块检验，其中 174 次有正增量。18 个上限检查 (DS6) 的两项计数。实际幂对用 fibrekit 的 order 核对 lcm，另有合成高重数例。局部消元每轮把 Schur 补整体乘当轮主元，记录累计标量的赋值并在读数时扣回。

全部断言只涉及原始阶和整数矩阵，不给定 targets，也不从任何固定历史提取均匀性。P-z0、P-proj 及 D-CRIT 的事件不变。
