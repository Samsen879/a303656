# 共同指标的素因子大小与同时分裂

## 1. 显式范围（P-GRH-96 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 [QUARTER §1](QUARTER.md) 和 [UNIONBANDS (301)](UNIONBANDS.md) 的同一个首次超支检验中，$p>2^{38},D>300001$，$X=2^j,\ j=\lfloor\log_2p\rfloor$，写 $L=\lfloor\log_2 j\rfloor$。仍是原 schedule C、同一 parity、每颗固定目标、同一个新旧全体历史。下文 (320) 的所有类型合在一起至多付 **$.000000703$**，可与已有范围并用，$a$ 从 $.00127534$ 变为 $.001276043$。冲突处任选一个付款，不改变任何先前转移。只在 §2.2 的逐模数计数中使用上面两个域的假设。

先列出 (320) 的部分推论。表中只列**零目标**，取 $j\ge2^{L_0}$，$C$ 的全部素因子不超过 $j^d$。表项是可以覆盖的 $C\le X^\beta$ 的 $\beta$。除第一项外，各列还要求 $q\ge D^z$。不要求 $I(r)$ 或 $\tau(r)$ 小。表按 $10^{-4}$ 向下截取。

|$L_0$|$d$|所有 top|$z=.5$|$z=.9$|$z=1$|
|---:|---:|---:|---:|---:|---:|
|64|1|.4686|.6961|.8072|.8233|
|64|2|.3933|.4299|.5234|.5421|
|64|4|.3557|.3700|.4644|.4837|
|64|8|.3369|.3444|.4385|.4580|
|128|1|.4842|.8222|.8934|.9031|
|224|1|.4909|.8904|.9362|.9423|
|224|2|.4099|.4500|.5413|.5595|
|1024|1|.4980|.9738|.9853|.9867|

$L_0$ 是窗号的二进对数下限，并非 $p$ 的二进对数。比如 $L_0=64$ 只能从 $p>2^{2^{64}}$ 起使用。§3 还给出 $C$ 只有部分小因子和 $P^+(C)\le X^\rho$ 时的版本。若不限制 top，固定整数 $d\ge1$ 时可覆盖的指数趋向 $1/3+1/(6d)$。这里的「趋向」通过 §3 的显式公式实现，未含任何非显式起点。大素数为主的 $C$ 不满足此表的假设。

## 2. 按每颗的阶检验

### 2.1 两次使用同一组权

所有 $u$ 均限正奇数 $u\le X$。把每颗素因子 $\ell$ 分入 $2^b\le\ell<2^{b+1}$ 的一组，$b\ge1$。$t_b(u)$ 是组内的指数之和，$N_b=\lfloor 2^{b+1}/b\rfloor$。置
$$
 \begin{split}
 \Pi(u)&=\prod_{b:t_b(u)>0}\binom{N_b+t_b(u)-1}{t_b(u)},\qquad
 F(u)=\prod_{\ell^h\Vert u}\ell h(h+1),\\
 \pi_0(u)&=\frac13\left(\frac1{ju}+\frac1{jF(u)}
                         +\frac{2^{-4\lceil\sqrt j\rceil}}{\Pi(u)}\right),\\
 \pi(u)&=\frac12\left(\pi_0(u)+\frac1{ju}\sum_{v\mid u}v\pi_0(v)\right),
           \qquad H_j(u)=u\pi(u).
 \end{split}                                                      \tag{318}
$$
这里 $H_j$ 只作行权，非轴长度。先证明 $\sum\pi_0(u)\le1,\ \sum\pi(u)\le1$。第一列的奇数调和和不超过 $1+\tfrac12\log X\le j$，第二列按 [QUARTER §3.1](QUARTER.md) 的每个指数望远镜同样成立。第 $b$ 组中的每个素数均整除 $\binom{2^{b+1}}{2^b}<2^{2^{b+1}}$，故个数至多 $N_b$。给定整组 $t_b$，多重集计数不超过 $\Pi(u)$。又 $\sum b t_b\le j$，取 $x=\exp(-1/\sqrt j)$，所有可能的表数至多
$$
 x^{-j}\prod_{b\ge1}(1-x^b)^{-1}
 \le\exp\left(\sqrt j+\sum_{h\ge1}\frac1{h(e^{h/\sqrt j}-1)}\right)
 \le\exp((1+7/4)\sqrt j)< 2^{4\sqrt j}.
$$
这里 $\sum h^{-2}\le1+1/4+1/2$。故第三列也合格。最后一层写 $u=vw$，对 $w$ 用奇数调和和即可。

用 $U=M/h,\ V'=M/g$ 记录未排序的半指数，$C=(U,V')$。设
$$
 \begin{split}
 B_1&=\frac1{16}\sum_{u\mid C}\pi(u)\min(u^3,\sqrt X),\\
 B_2&=\frac1{16}\sum_{u\mid U,\ v\mid V'}
              \frac{\pi([u,v])}{\tau([u,v]^2)}\min([u,v]uv,\sqrt X),\\
 W&=\max(H_j(C),(B_1+B_2)/2),\\
 A_i&=\max_{2\le R\le L,\ R\in\mathbb Z}
        \frac{W^{1-1/R}}{R(R+1) j^{(i^R-1)/R}}\quad(i=2,4).
 \end{split}                                                      \tag{319}
$$
对每种目标，取 [POWER (285)](POWER.md) 的 $b,G$，零目标取 $1,1$。只要求其真实均值至多 $b/D$，且共同低位的 $W_p(e)\le G$；(285) 中的局部界并无 $j\ge2^{15}$ 限制。新增可付款标签只需下列之一：
$$
 \boxed{\qquad
 Cb\le\frac{A_2}{2^{20}j(j+1)}
 \quad\text{或}\quad
 \frac{C^2G}{qH_j(C)}\le\frac{A_4}{2^{36}j^4(j+1)^2} .
 \qquad}                                                         \tag{320}
$$

### 2.2 含因子大小记录的高阶矩

对任意 $[u,v]=m\le X$，在 [SPLIT (3)](SPLIT.md) 对 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 使用 §1 的假设。满足 $u\mid U,\ v\mid V'$ 的惰性素数个数至多
$$
    \frac X{muv}+15\sqrt X\le\frac{16X}{\min(muv,\sqrt X)}.
$$
这是 [QUARTER §3.1](QUARTER.md) 的 $T_{u,v}$，其中 $4.5\log(60X^3)<15\log X$，$m/\varphi(m)\le1.36(1+\tfrac12\log X)<.693j$。对 $u=v$ 得到 $\sum_p B_1\le X$，按 $m$ 分组、每组 $\tau(m^2)$ 个有序对得到 $\sum_p B_2\le X$。而给定 $C$ 和 $D$ 后只有一颗候选 $2CD+1$，故 $\sum_p H_j(C)\le\sum_C (X/C)H_j(C)\le X$。于是 $\sum_p W\le2X$。

记 $\tau_i$ 为 $i$ 个正整数的有序乘积表示数。有 $\kappa_q I(r)\le\tau_2(M)$ 和 $\kappa_q I(r)\tau(r)\le\tau_4(M)$。对 $r$ 的每个素数幂 $\ell^e$ 用 $I(\ell)\le2$ 及 $2(e+1)\le\binom{e+3}3$，$q$ 部单独用 $\kappa_q\le4/3$。对任意正整数 $R$，$\tau_i(M)^R\le\tau_{i^R}(M)$。确实在每个 $\ell^e$ 上将每种表示写为 $e$ 个取值于 $1,\ldots,i$ 的递增可重复标号，逐位并成 $R$ 元组，记下各元组出现的重数即可从边缘计数恢复原来的每个表示。固定前 $k-1$ 个奇因子、用调和和得 $\sum_{M\le X,\ M\ {\rm odd}}\tau_k(M)\le Xj^{k-1}$。对 (319) 的 $R$ 先把最大值换成和，再分项用 Hölder，有
$$
 \sum_p \tau_i(M) A_i
 \le\sum_{R=2}^L\frac{(2X)^{1-1/R}(Xj^{i^R-1})^{1/R}}
                  {R(R+1)j^{(i^R-1)/R}}
 \le 2X .                                                        \tag{321}
$$
一切权均可依赖本窗的 $j$。不需不同模数之间的误差独立。

### 2.3 线性价格及重新选权的 Schur 估计

对 (320) 第一组，首次超支检验的非负函数为 $t_q/n_*\le5$，见 [HITFLOW §1](HITFLOW.md)。D-CRIT (4) 给内积上界 $\sum 5\kappa_q I(r)b/D$。用 $D=M/C$、$M\ge X/2$、(321) 得每窗至多 $20/(2^{20}j(j+1))$。

余下的第二组只在**本窗同轮**求和，改 [PRICE (46)–(48)](PRICE.md) 的 Schur 权为 $g_t=H_j(C_t)/M_t$。沿用 P209 (W2) 的正系数，记为 $J_0(d)$ 以免与窗号混淆，即 $d/I(d)=\sum_{e\mid d}J_0(e)$。设 $K_{pt}=I([r,r_t])(r,r_t)$，则
$$
 \sum_t K_{pt}g_t
 \le I(r)\sum_{d\mid r}\frac{J_0(d)I(d)}{qd}
        \sum_C\pi(C)\sum_{w\le X,\ w\ {\rm odd}}\frac{I(w)}w
 \le I(r)\tau(r)j^2/q .
$$
因为 $d\mid r_t$ 时 $D_t=qdw,\ r_t\mid dw$，给定 $C_t=C$ 和 $w$ 即确定整颗标签，$g_t=\pi(C)/(qdw)$。最后用 $J_0(d)I(d)\le d$ 和 $I(w)\le\tau_2(w)$。按 [POWER §1.1](POWER.md)，以 $x_p=C\sqrt G/M$ 作为条件二阶矩的因子，应用 $2x_px_t\le x_p^2g_t/g_p+x_t^2g_p/g_t$。乘 $\kappa_q$、合并各轮，本窗第二组的平方范数至多
$$
 \sum_p \kappa_q I(r)\tau(r)\frac{j^2 C^2G}{qH_j(C)M}
 \le \frac{4}{2^{36}j^2(j+1)^2}.
$$
这次权的作用在于右边分母的 $H_j(C)$。即使分裂计数已到 $\sqrt X$ 误差，若可取的 $C$ 很少，仍能缩小行和。开方取三角不等式，与第一组一起对各窗求和，价格 $20/(38\cdot2^{20})+2/(38\cdot2^{18})<.000000703$。两组及所有先前的费用均在同一检验向量和同一真实历史内计算。

## 3. 显式的光滑部分

取 $L\ge64$，整数 $1\le d\le L$，$\alpha=(1-5/L)/d$。记 $Y(u)$ 为 $u$ 的最大 $j^d$-smooth 因子，$Y=Y(C)$。置
$$
 Z=\max\left\{Y^\alpha,\ \max_{u\mid C}
                    \min(u^2,\sqrt X/u)\,Y(u)^\alpha\right\}.
$$
证明如下两条中任意一条足以通过 (320)：
$$
 \boxed{\quad
 Cb\le Z^{1-1.3/L} X^{-.53/L}
 \quad\text{或}\quad
 \frac{C^2G}{qY^\alpha}\le Z^{1-2.65/L} X^{-1.05/L} .
 \quad}                                                           \tag{322}
$$

### 3.1 多重集的界

令 $y=Y(u),\ s=1-\alpha\ge5/L$，$B=\lfloor d\log_2 j\rfloor$。由负二项式级数逐项取系数，
$$
   \Pi(y)\le y^s\prod_{b=1}^B (1-2^{-bs})^{-N_b},
$$
这里 $2^{\sum b t_b(y)}\le y$。对数一律先取底 2。

* 在 $b\le dL/2$，用 $-\log_2(1-x)\le x/((1-x)\log 2)$，$1-2^{-s}\ge s/2\ge5/(2L)$ 及 $\sum_{b\le dL/2}2^{b\alpha}\le 2\sqrt j/\alpha$。因 $N_b\le 2^{b+1}/b$，对数之和至多 $8L\sqrt j/(5\alpha\log2)\le3L^2\sqrt j$。
* 在 $b>dL/2$，$x=2^{-bs}<.18$，故 $-\log_2(1-x)<1.8x$。用 $\sum_{b\le B}2^{b\alpha}\le 2j/(32\alpha)$，因为 $2^{B\alpha}\le j/32$。这一段至多 $14.4j/(32L(1-5/L))$。

在 (318) 的卷积中只取 $v=y$ 的第三项，则
$$
 H_j(u)\ge \frac{y}{6j\,2^{4\lceil\sqrt j\rceil}\Pi(y)}
                   \ge Y(u)^\alpha X^{-1/(2L)}.
$$
确实将对数损失乘以 $L/j$ 后，至多
$$
  \frac{3L^3}{2^{L/2}}+\frac{14.4}{32(1-5/L)}
    +L(4(2^{L/2}+1)+L+4)2^{-L}<.489 .
$$
三项自 $L=64$ 起递减，首项可用 $(65/64)^3<\sqrt2$。所以 $W\ge Z X^{-1/(2L)}/32$，分别取 $H_j(C)$ 和 $B_1/2$。

### 3.2 选矩阶

对 $i=2,4$ 依次用 $R_1=L-2\lceil\log_2 L\rceil$ 和 $R_2=\lfloor R_1/2\rfloor$。有 $R_1\ge.78L,\ R_2\ge.38L$；实取整上界 $\lceil\log_2 L\rceil\le.11L$ 在 64、65 直接验，65 后可在每个二幂后第一点归纳。两次 $i^R\le j/L^2$。在 (319)–(320) 里，除 $W$ 的幂外，所有对数损失（含 32）至多
$$
      (L+1)j/(RL^2)+64+8L.
$$
乘 $L/j$ 分别小于 $.03$、$.05$（代 $L=64$ 即可）。又 $1/.78<1.3,\ 1/.38<2.65$，且 $Z\ge1$。第一组再付 $W$ 的 $.5/L$ 指数，第二组再付 $W,H_j(C)$ 的 $1/L$ 指数，即得 (322)。

### 3.3 覆盖指数

若 $Y\ge X^{1/6}$，逐个乘上 $Y$ 的素因子，首次达到 $X^{1/6}$ 时得到 $X^{1/6}\le u\le j^d X^{1/6}$，故 $Z\ge X^m/j^d,\ m=1/3+\alpha/6$。若 $Y=C$，零目标、$q\ge D^z$，则可覆盖 $C\le X^\beta$，其中 $0\le z\le1$，
$$
 \beta=\max\left\{
 (1-1.3/L)m-.54/L,\quad
 \frac{(1-2.65/L)m+z-1.06/L}{2+z-\alpha},\quad
 \frac{z-1.06/L}{2+z-\alpha(2-2.65/L)}
 \right\}.                                                      \tag{323}
$$
第一项与 $z$ 无关。第二、三项分别用 $Z\ge X^m/j^d$ 和 $Z\ge C^\alpha$，且 $q\ge(X/(2C))^z$，$d\log_2 j+1<.01j/L$。若 $C<X^{1/6}$ 则用 (300)。各正值随 $L$ 递增（分母均为正且不增），这给出 §1 的统一表。

即使只知道 $P^+(C)\le X^\rho$，$0\le\rho<1/2$，取 $t=(1-2\rho)/3$。若 $C\ge X^{t/2}$，照样取 $X^{t/2}\le u\le X^{t/2+\rho}$，两端都给 $Z\ge X^t$。所以零目标可至 $\beta=(1-1.3/L)t-.53/L$，不足 $X^{t/2}$ 仍用 (300)。例如 $L\ge224,\ \rho=.02$ 可到 $.3157$。部分光滑的 $C$ 可直接用 (322)。

## 4. 漏出的指标及重放

在 [REPEATED §§2、4](REPEATED.md) 和 [QUARTER §4](QUARTER.md) 的形式改动处，暂用该处的 $V=\log X\ge10^{60}$，$\mathcal Y=\exp(V/(100\log V))$。所有改动后共同指标 $C>X^{.99}$ 的素因子均大于 $\mathcal Y$，且 $\Omega(C)\le100\log V,\ q\le2V^{150}$。对 $1<v\mid C$，$v,F(v)>\mathcal Y$，故 $\pi_0(v)\le V^{-1000}$，这里 $\log\mathcal Y>1000\log V$ 且 $4\sqrt j\log 2>1000\log V$。又 $\tau(C)\le V^{70}$，单列 $v=1$ 得 $\pi(C)\le(1+V^{70})V^{-1000}+1/C<1/q$。而 $B_i\le\sqrt X/16$，$H_j(C)\le C$，所以 $W,A_i\le C$。零目标在 (320) 两个左边均至少为 $C$，因而两式皆失败。这证明扩大到 (320) 后仍有相同的方法限制；只调用原表 REPEATED §2 指明的两域 GRH，未对改动表作 GRH 假设。

在本目录运行

~~~sh
python3 -I -B -S code/indexscale.py | cmp - code/receipts/indexscale.txt
~~~

[收据](code/receipts/indexscale.txt) 以有理数核对常数和 §1 向下取整的指数。对 $64\le L\le4096$ 检查矩阶和取整损失。小窗 $6\le j\le16$ 对全部正奇数检查 $\pi$ 和多重集，枚举 6147 颗惰性素数的 11199 个整除组合和 6147 个带权行和。小窗测试把 $\sqrt X$ 向下取整，单项缩小，只用于检查结构。没有把小窗的数值移到大窗。

## 5. 同时读取共同指标和阶的因子（P-GRH-96 续）

沿用 §1 逐字 GRH，$X=2^j,j\ge38,L=\lfloor\log_2 j\rfloor$，$X<p\le2X$ 的惰性素数，$D>300001$。$U=M/h,V'=M/g,C=(U,V'),M=CD$。下述扩张与 (320) **合用**仍只付 $.000000703$，故后续凡按 (320) 删除的余表均可选用。假设、选型、$b,G$ 以及同一历史的量词同 §2，这里沿用原有各表的数值。

### 5.1 带额外因子的分裂计数

记 $\pi=\pi_j,H=H_j$ 如 (318)。新加以下两列，其中第二列的 $n=[u,v]$ 在和式内取。
$$
 \begin{split}
 E_1&=\frac1{16}\sum_{u\mid C}\ \sum_{w\mid M/u}
            \pi(u)\pi(w)\min(u^3w,\sqrt X),\\
 E_2&=\frac1{16}\sum_{u\mid U,\ v\mid V'}\ \sum_{w\mid M/n}
            \frac{\pi(n)\pi(w)}{\tau(n^2)}\min(nuvw,\sqrt X),\\
 W_0&=\max\left\{\frac{H(C)H(D)+H(M)}2,\frac{E_1+E_2}2\right\},
 \qquad W_+=\max(W,W_0).
 \end{split}                                                     \tag{451}
$$
$w$ 不必与 $u,v$ 互素。只在此处使用 §1 所列的两个 Dedekind zeta 函数的 GRH，取 $(m,u,v)=(nw,u,v)$，包括 $u=v$。在 [SPLIT (3)](SPLIT.md) 取第一支即 $29/40$ 项，按 §2.2 同一上界得
$$
 \#\{p:m\mid M,\ u\mid U,\ v\mid V'\}
   \le X/(muv)+15\sqrt X\le16X/\min(muv,\sqrt X).
$$
确实 $m\le X,\ u,v\mid m$，原估计用 $m/\varphi(m)$ 和 $\log(60X^3)$，都不要求 $m=n$。这里的 $m=nw$ 正是 $n\mid M,\ w\mid M/n$，若取最小公倍数 $[n,w]$ 将不能用这个强度。按固定的 $n,w$，有 $\tau(n^2)$ 对 $[u,v]=n$，所以 $\sum_p E_i\le X$。在固定 $M$ 或固定 $(C,D)$ 时都至多一个候选，故
$$
 \sum_p H(M)\le X,\qquad
 \sum_p H(C)H(D)\le X\sum_{C,D\le X}\pi(C)\pi(D)\le X .
$$
从而 $\sum_p W_0\le 2X,\ \sum_p W_+\le 4X$。

### 5.2 保留旧检验且不增加预算

记 (319) 末行以 $V$ 代 $W$ 的表达式为 $A_i(V)$，定义
$$
 \begin{split}
 T_2&=\kappa_q I(r),\qquad T_4=\kappa_q I(r)\tau(r),\\
 A_i^+&=A_i(W)+\tfrac12 A_i(W_0)+W_+/(8T_i).
 \end{split}                                                      \tag{452}
$$
在 (320) 的两处用 $A_i^+$ 代 $A_i$，其它不动。它包含先前 (320) 的每个可付款类型。由 §2.2，$T_i\le\tau_i(M)$。对 $\sum V\le2X$ 在 (321) 保留 $\sum_{R=2}^{L}1/(R(R+1))\le1/2$，得 $\sum T_i A_i(V)\le X$。于是
$$
          \sum_p T_i A_i^+\le X+X/2+4X/8=2X .
$$
这是 §2.3 两处使用 (321) 时的准确权，含 Schur 估计里的 $\tau(r)$。行权仍为 $H(C_t)/M_t$，互质性并未加到 $w$。两次总和仍分别至多 $20/(38\cdot2^{20})$ 和 $2/(38\cdot2^{18})$。这证明 (451)–(452) 的扩张。

### 5.3 明示光滑部分

若 $L\ge64$，对 $1\le d_i\le L$ 定义 $Y_i(t)$ 为其最大 $j^{d_i}$-smooth 因子，$\alpha_i=(1-5/L)/d_i$，$B_i(t)=Y_i(t)^{\alpha_i}$，$i=1,2$。也允许 $d_i=0$ 表示不检查，取 $\alpha_i=0,\ B_i=1$。按 §3.1 均有 $H(t)\ge B_i(t)X^{-1/(2L)}$。令
$$
 Z_+=\max\left\{
  B_1(C)B_2(D),\
  \max_{u\mid C,\ w\mid M/u}
     B_1(u)B_2(w)\min(u^2,\sqrt X/(uw))\right\}.
$$
这里的 $B_i(t)$ 只在本节指小因子函数。由 (451)，$W_+\ge Z_+ X^{-1/L}/32$。特别地，$w\mid D$ 可以在任何 $u\mid C$ 时用。由 (452) 得 $A_i^+\ge A_i(W_+)/2$。从而
$$
 \boxed{\qquad
 Cb\le Z_+^{1-1.3/L}X^{-1.04/L}
 \quad\text{或}\quad
 \frac{C^2G}{qB_1(C)}
        \le Z_+^{1-2.65/L}X^{-1.56/L}
 \qquad}                                                        \tag{453}
$$
足以通过新检验。证明取 §3.2 的同一对整数 $R_1,R_2$。原来的对数损失加 1 后至多 $(L+1)j/(RL^2)+65+8L$，乘 $L/j$ 对两列分别小于 $.04,.06$，用 $R\ge .78L,.38L$ 代入，剩余项自 64 起递减。第一列另付 $W_+$ 的 $1/L$，第二列另付 $W_+,H(C)$ 合计 $1.5/L$，即得 (453)。

若 $C,D$ 分别全部 $j^{d_1},j^{d_2}$-smooth（$d_1=0$ 时 $C$ 不限），$b\le 5D^e$，$e=0,1/3$，令 $t=1-1.3/L,\ y=t\alpha_2-e$。则在 $y>1.05/L$ 时足以有
$$
             C\le X^{(y-1.05/L)/(1-t\alpha_1+y)} .               \tag{454}
$$
确实 $Z_+\ge C^{\alpha_1}D^{\alpha_2}$，$D\ge X/(2C)$ 且 $5\cdot 2^y<X^{.01/L}$。取 $e=0$ 包括全部零目标及 $k\le\sqrt D$ 的非零目标，后者由 (285) 的 $2.1+2/C\le4.1$。$e=1/3$ 覆盖任意非零目标，由 (173) 的 $21D^{1/3}/8$。指数对 $L$ 递增，因其分式对 $y,t\alpha_1$ 递增且 $1.05/L$ 递减。下表给 $L\ge L_0$ 时 (454) 中指数的向下值。

|$L_0$|$d_1$|$d_2$|$e=0$|$e=1/3$|
|---:|---:|---:|---:|---:|
|64|0|1|.4659|.3525|
|64|0|2|.2997|.0910|
|64|1|1|.8867|.8301|
|64|2|1|.6108|.4948|
|64|2|2|.4351|.1527|
|224|0|1|.4905|.3868|
|224|1|2|.9364|.8190|
|224|2|1|.6509|.5500|
|1024|1|1|.9928|.9892|

(454) 只用了乘积一项。额外模数给出另一种范围。举例 $L\ge224$，$D$ 至少有 $X^{.32}$ 的 $j$-smooth 部分，$C$ 有 $X^{.059}\le u\le X^{.06}$ 的因子。在该部分按任意次序相乘至首次超过 $X^{.32}/j$，得 $w\mid D$，$X^{.32}/j<w\le X^{.32}$。因 $u^3w\le X^{.5}$，用 $d_1=0,d_2=1$，有 $Z_+\ge X^{.118+.32\alpha_2}/j$。用 $5j<X^{.01/L}$，得 $b\le5,\ C\le X^{.422}$ 即可。这里 $t(.118+.32\alpha_2)-1.05/L>.423669$，在 224 验算即可。两个吸收常数的比较都由 $100(L^2+5L)<2^L$ 自 64 起成立。

### 5.4 检验及限制

~~~sh
python3 -I -B -S code/coupled.py | cmp - code/receipts/coupled.txt
~~~

采用有理数对 $64\le L\le4096$ 检查矩阶和指数损失。在 $6\le j\le15$ 的完整小窗，以 fibrekit 取 3275 颗实际素数，逐项检查 $u\mid U,v\mid V',nw\mid M$ 和两条幂，比较 17593 个分裂三元组（2518 个有 $(n,w)>1$），38598 次匹配。该测试把 $\sqrt X$ 向上取到整数，直接检查实际计数，未把小窗当成 $j\ge38$ 的证明。两组 $E_i$ 和两个总权都通过，69 颗上的 $W_0>W$。另重数枚举全部 $n\le500$ 的 250 个奇数。

这没有覆盖只有大素因子的 $C$ 与小素因子占比不足的 $D$ 的组合。§4 所述的缺口不能由表中指数直接删除。
