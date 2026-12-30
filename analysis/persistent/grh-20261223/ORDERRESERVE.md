# 按低位约数或光滑性增加同阶额度

## 1. 同时有一次和与平方和两份额度（P-GRH-109 续，PROVED）

本节只计费用，不用 GRH。记 $D=q^a r>1$ 为奇数，$q=P^+(D)$，$Q=q^a,\ P^+(r)<q$，$r$ 可为 1，$\kappa_q,I(r)$ 用原 schedule C。以下的 $r,s$ 都在这个范围内。记
$$
 c_r=I(r)/r,\quad K(r,s)=c_{[r,s]},\quad Z_q=1+\sum_{3\le\ell\le q}1/\ell,\quad
 L_1(q)=\sum_r c_r,\quad L_2(q)=\sum_{r,s}K(r,s).
$$
$\ell$ 只过素数，$L_2$ 为 (1996) 的 $L_q$。沿用 [ORDTRIM (1993)](ORDTRIM.md) 的 $\mathcal E$ 和 [LOWDIAGONAL §2](LOWDIAGONAL.md) 的正定性。在每个 $q$ 上各取两个非负函数 $Y_1(r),Y_2(r)$，只须
$$
        \sum_r c_r Y_1(r)\le1,\qquad
        \sum_{r,s}K(r,s)Y_2(r)Y_2(s)\le1.                          \tag{3000}
$$
空表可取零。以下构造可在每个 $q$、每种费用中各选一套或取任一凸组合。设 $b_1^*=18,b_2^*=16$，定义
$$
 W_i(D)=
   \frac{2^{-b_i^*}Q\,Y_i(r)}
        {a(a+1)(q\kappa_q Z_q^2)^{1/i}}\quad (i=1,2).
                                                                        \tag{3001}
$$
则
$$
 \boxed{\qquad
     5\sum_D\frac{\kappa_q I(r)}D W_1(D)\le 5/2^{18},\qquad
           \sqrt{\mathcal E(W_2)}\le2^{-16} .\qquad}                 \tag{3002}
$$
先对幂次用 $\sum_{a\ge1}1/(a(a+1))=1$。再用 (3000) 及 (1997) 证明中的 $\sum_q1/(qZ_q^2)\le1$，即得。对不同 $Y_2$ 的凸组合由平方核范数的三角不等式处理。无限支撑的结论都可先截断再单调放大。

### 1.1 指定常见的低位约数

对任意 $P^+(d)<q$ 的正奇数定义
$$
 \nu_1(d)=\frac1{L_1}\sum_{r:d\mid r} c_r,\qquad
 \nu_2(d)=\frac1{L_2}\sum_{r:d\mid r}\sum_s K(r,s).
$$
这里仅一端要求 $d\mid r$。每个 $\nu_i(1)=1$，对 $\ell^k\Vert d,\ k\ge1$，局部因子为
$$
 \begin{split}
 L_{1,\ell}&=1+I(\ell)/(\ell-1),\qquad
 L_{2,\ell}=1+I(\ell)(3\ell-1)/(\ell-1)^2,\\
 \nu_i(\ell^k)
   &=\frac{I(\ell)\ell^{-k}}{(1-1/\ell)L_{i,\ell}}\,
   \begin{cases}1 & i=1,\\ k+1+2/(\ell-1)& i=2.\end{cases}
 \end{split}                                                         \tag{3003}
$$
确实对 $v_\ell(r)=j\ge k$，总和中 $v_\ell(s)\le j$ 有 $j+1$ 种，余下的项提取 $\ell^{-j}$ 后合计 $1/(\ell-1)$。求几何级数后得 (3003)。两种 $\nu_i$ 均积性，且
$\nu_i(d)\le I(d)\tau(d)^{i-1}/d$，$\tau$ 是正约数个数。对第二个界用 $L_{2,\ell}\ge(1+2/(\ell-1))/(1-1/\ell)$ 即可。

对每种费用任选总和至多 1 的非负权 $\pi_i(d)$，可按真实候选选择。则
$$
      Y_i(r)=\left(\frac1{L_i}\sum_{d\mid r}
                            \frac{\pi_i(d)}{\nu_i(d)}\right)^{1/i}
                                                                    \tag{3004}
$$
满足 (3000)。第一式是交换求和，第二式先用 $2Y_2(r)Y_2(s)\le Y_2(r)^2+Y_2(s)^2$。例如全部权放在一个 $d$，每个 $d\mid r$ 的行相对于 $d=1$ 的方案，分别至少得到 $d/I(d)$ 和 $\sqrt{d/(I(d)\tau(d))}$ 倍。也可在 $\ell^k$ 上按 $1/(k(k+1))$ 分配。要求同轮共用一份 $\pi_i$，同一 $r$ 可叠加全部整除项。

### 1.2 同时使用许多光滑数估计

给 $0\le u<1$，令
$$
 \begin{split}
 P_1(q,u)&=\sum_r c_r r^u
  =\prod_{3\le\ell<q}\left(1+I(\ell)\frac{x_\ell}{1-x_\ell}\right),\\
 P_2(q,u)&=\sum_{r,s} K(r,s)(rs)^{u/2}
  =\prod_{3\le\ell<q}\left[1+I(\ell)
         \left(\frac{1+y_\ell}{(1-y_\ell)(1-x_\ell)}-1\right)\right],\\
             x_\ell&=\ell^{u-1},\qquad y_\ell=\ell^{u/2-1}.
 \end{split}                                                         \tag{3005}
$$
乘积只过素数。第二行即 [P-NTAIL-33 (G5)](../n-tail-20261213/GROWTH.md) 的局部和；取两指数的最小值后余下至多一边非零，故几何级数分解在这里的整个 $[0,1)$ 范围都有效。$P_i(q,0)=L_i(q)$。

取 $n=n(r)$ 为使 $r\le2^{2^n}$ 的最小非负整数，$w_n=1/(2^n(n+1)(n+2))$。**每行可自动挑选指数**，下列取大仍满足 (3000)，
$$
 Y_i(r)= w_n\max_{0\le k<2^n}
               \left(\frac{r^{k/2^n}}{P_i(q,k/2^n)}\right)^{1/i}
      \ \ge\ w_n\left(\frac{r^u}{2 P_i(q,u)}\right)^{1/i}
                      \quad(0\le u<1).                              \tag{3006}
$$
事实上左侧逐点至多对所有 $n\ge0,\ 0\le k<2^n$ 以 $w_n$ 作凸组合的对应和，每个未加权函数在 (3000) 中取等。对下界取 $k=\lfloor2^nu\rfloor$，分母只减小，分子至多损失 2。这里只需有限个代数数的比较。$r=1$ 时 $n=0$ 也适用。

另有保留精确权的变体：对固定 $q$ 可指定任一个 $u$，直接取 $(r^u/P_i(q,u))^{1/i}$；若逐行在多套方案中取大，必须使用如 (3006) 的总权控制。

## 2. 放入同一份预算（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [STAIRCREDIT §§1–5](STAIRCREDIT.md) 的原 (12)，原 schedule C，固定 parity、逐颗预定目标、同一新旧全历史。以下每个版本分别沿用 [STAIRCREDIT §1](STAIRCREDIT.md)、[POWERDUAL §1](POWERDUAL.md)、[NETDUAL §§1、3](NETDUAL.md)、[BRIDGESHIFT](BRIDGESHIFT.md)、[BRIDGEGAP §2](BRIDGEGAP.md)、[ANGLEDIAGONAL §2](ANGLEDIAGONAL.md) 或 [MIXEDLAYERS §1](MIXEDLAYERS.md) 和 [USEFIELDS](USEFIELDS.md) 的逐项用域清单。§1 及本节的替换本身不加 GRH 调用。

**结论。** 在 (2999) 的任一版本，都可以把
$$
 \begin{split}
     H_\dagger(D)&\ \longmapsto\ H_\dagger(D)+W_1(D)+W_2(D),\\
     .101319824399&\ \longmapsto\ .101285492123,\qquad
     .101320746899\ \longmapsto\ .101286414623 .
 \end{split}                                                         \tag{3007}
$$
若用了 (2868)，$H_{qr}$ 随之换成
$$
             H_{qr}+q\sum_{i=1}^2
                  \frac{2^{-b_i^*}Y_i(r)}{(q\kappa_q Z_q^2)^{1/i}} .
                                                                     \tag{3008}
$$
只对远段 $p>2^{256}$ 用，桥段仍从 $2^{41}$ 起。每个有限面板可以独立选用满足 (3000) 的函数，所选的一套要对同轮所有行、幂次及类型同时有效。无穷和版本取一套对所有部分和都有效的函数即可。即使只选 $W_1,W_2$ 之一也可按实际用到的 (3002) 上界减款。这里的 $.101285492123$ 大于 STAIRCREDIT §5 替换前的 $.101275996229$，仍未给出全表上界。

**证明。** 在 (2853) 取 $0\le\lambda\le1$，增加 $W_1$ 至多降低 $R_D$ 达 $W_1$。故可由 (3002) 第一式付清差额。增加 $W_2$ 时按 STAIRCREDIT §2 分出一份额外的二阶价，费用上界是 (3002) 第二式。用先后次序不影响这两个上界。按幂次合并时，(3008) 由 $\sum_a q^{1-a}W_i(q^a r)$ 求和得到。由 (2872) 前对 $H_{qr}x_{qr}$ 的证明，$x_{qr}\le1$ 给第一项相同的一次价，$5x_{qr}\le\sum_{d\mid r}t_{qd}$ 和 Cauchy 给第二项相同的二阶价。后续版本的 $H_{qr}$ 仍只乘这个有界的低位量，$F$ 的投影约束不变。对 (2874)、(2949) 在得出新 (2869) 之后用原文的 (2873) 及其后推导。特别 $W_1$ 的付款只控制内积，不能把它放进 (1993) 后称其范数也小。最后
$$
          .101319824399-5/2^{18}-2^{-16}=.101285492123609375 .
$$

**一个逐阶用法。** 由 (2853)、(2534)–(2535)、(2867)、(2922)，在 (2854)、(2869)、(2924) 可以同时移走任意子表，只要每个 $D$ 在该子表上有
$$
                \sum_{p:D_p=D} \Gamma_p\le W_1(D)+W_2(D).
                                                                     \tag{3009}
$$
(2853) 直接用 $x_p\le\Gamma_p$，其余两个版本取 $s=0$ 的上界 $G_i x\le\Gamma_p x$，按 (3008) 求和。如只移走零型，可直接从 (2535) 的零线式 $G_0=1$ 在内积上给这部分用 1；若同颗仍保留其它型，仍按最大值使用余项。在 (2854) 不分型的原式直接代入时保持原 $\Gamma_p$。移走是指不再计入余项，历史照常使用，余下子表只保留原 $H$。也可以只用部分额度；(2853)–(2855) 或 (2922) 直接代入通常更好。

## 3. 检验

~~~sh
python3 -I -B -S code/orderreserve.py | cmp - code/receipts/orderreserve.txt
~~~

[收据](code/receipts/orderreserve.txt) 先核 (3007) 的严格取整。对 7 个素数、7 个深度和两种费用验证 (3003) 的前 20 层及差值界。对 $q=3,5,7,11,13,17$，低位指数均取 $0,1,2$，共 364 行，取两种非均匀权再直接求 132860 个有序项的和。程序用分母 $2^{56}$ 向上取整平方根，对照允许的舍入量 $2^{-36}$；精确 (3000) 则单独用有理数在平方前核。

[SPARSEDIRECTIONS §3](SPARSEDIRECTIONS.md) 的 $n=2802785$ 一颗已证素性。程序按完整分解重新核阶，$D=M=3^{1278}\cdot5\cdot19\cdot163\cdot181$，$q=181$。在 (3006) 只取 $u=3/4$ 已分别给出 $W_1\ge2^{1446},W_2\ge2^{702}$。在 (3004) 只将 $1/(1278\cdot1279)$ 放在 $3^{1278}$，其余权不用，分别至少为 $2^{1979},2^{978}$。将该项权提高到 1 时分别至少为 $2^{2000},2^{989}$。这是同一预算的三种选择，不能累加。该颗 $C=1$，本来即有小指标界，不作为大指标样本。

检索了 GROWTH、ORDTRIM、ADAPT、FIRSTFACTORS、RADICAL 和 LOWDIAGONAL。这里用 (G5) 的乘积，未调用外部常数。没有改变 P-NTAIL-33 或既有的统一增长率结论。
