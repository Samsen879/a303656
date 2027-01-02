# 两端去掉 top 后的比与共同方向

## 1. 只付小比值和小接触（P-GRH-98 续，PROVED）

本节与 §2 不用 GRH。取 [RADIAL (3185)](RADIAL.md) 的**任意有限子表** $B$，允许一直取到任意大的素数，仍只看同轮活跃零型 $p,p'$。用 $x_p=r_p,\ w_p=1/C_p$ 的真方向，计算 (3199) 的 $\mathcal D_s(B)^2$。沿用该文 $g,\beta,I,\sigma_s$。写
$$
 \begin{gathered}
 M=q^a u,\qquad M'=q^b u',\qquad q\nmid uu',\\
 d=(u,u'),\quad u=dx,\quad u'=dy,\quad(x,y)=1,\\
 z=(r,r'),\qquad c=u_{pp'}\mid z\quad\text{如 (L2)},\\
 K(z,c)=\frac{c}{I(z)}\prod_{\substack{\ell\mid z,\ \ell>31\\\ell\nmid c}}(1+2/\ell),
 \qquad \eta(f)=j(f)-\beta(f).                                        \tag{3205}
 \end{gathered}
$$
$\ell$ 始终是素数。这里 $a,b$ 是 $M,M'$ 的指数，不要求等于 $D,D'$ 的指数。$j$ 是 [RAYS §1](RAYS.md) 的积性函数，$j(1)=1,\ j(\ell)=\ell/I(\ell)-1,\ j(\ell^k)=\varphi(\ell^k)/I(\ell)$ 对 $k\ge2$。由 (3178) 在每个奇整幂 $0\le\beta\le j$，所以所有奇数均有 $\eta\ge0$，且 $\eta(1)=0$。函数 $\eta$ 不按积性处理。

对奇数 $1\le J,Z\le55$，定义只含**异对**的余量
$$
 \Xi_s(B;J,Z)=
 \sum_{\substack{p,p'\in B\ {\rm active},\ q_p=q_{p'}\\\max(x,y)>J}}
 \frac{I(r)I(r')}{MM'}\sum_{\substack{f\mid c\\ f>Z}}\eta(f).
                                                                        \tag{3206}
$$
每个有正费用的有序对同时满足 $c>Z$ 与 $\max(x,y)>J$。允许 $J,Z$ 独立调节，不需要先排除某个大小的 $q$ 或 $C$。结论为
$$
     \boxed{\mathcal D_s(B)^2\le A_s(J)+W_s(Z)+\Xi_s(B;J,Z).}             \tag{3207}
$$
$A,W$ 是下文给出的显式常数，适用于所有 $B$。对 00 类三个量恒为零。对实际有限表，也可用 (3199) 的原始有符号和与 (3207) 取小。特别 (3207) **没有**估计 (3206) 的大小。

### 1.1 比值约分后分子分母均小

对奇数 $i\le55$ 置
$$
 \begin{split}
 E_i(q,d,a)&=\mathbf1_{iq^a d\ge2^{40}}\,
       \mathbf1_{(2iq^a d+1,15015)=1}\,\sigma_s(iq^a d),\\
 T_i&=\sum_{q>97}\ \sum_{\substack{d\ {\rm odd}\\P^+(d)<q}}
      \frac{I(d)}{d(q-1)}
             \sum_{a\ge1}\frac{E_i(q,d,a)}{q^a},\\
 L_i&=\sum_{q>97}\ \sum_{\substack{d\ {\rm odd}\\P^+(d)<q}}
      \frac{I(d)}{dq(q-1)}
             \sum_{a\ge1}\frac{E_i(q,d,a)}{q^a}.                     \tag{3208}
 \end{split}
$$
$q$ 只取素数，$d=1$ 包含在内。$E_i$ 是取 1 的必要条件，来自 $p=2M+1>2^{41}$、$M$ 的 top 和活跃标志。定义
$$
 h_s(x,y)=\max\left\{\frac1{I((15,xy,t))}:
    0\le t<15,\quad
    (2it+1,15)=1,\quad\sigma_s(it)=1\quad(i=x,y)\right\},              \tag{3209}
$$
$t$ 取整数，空集的最大值为 0。可用
$$
 A_s(J)=\sum_{\substack{x,y\ {\rm odd}\\1\le x,y\le J\\(x,y)=1}}
   \frac{I(xy)}{xy}\left[h_s(x,y)\min(T_x,T_y)
       +(1-h_s(x,y))\min(T_x,T_y,L_x+L_y)\right].                     \tag{3210}
$$

**证明。** 对 $\max(x,y)\le J$，先舍弃负的 $-g(z)$。由 (3184)、$c\mid z\mid d$、$[r,r']\mid [u,u']$、$v/I(v)$ 按整除非降，得到
$$
 \begin{split}
 \frac{I(r)I(r')}{MM'}K(z,c)
     &\le \frac{I([u,u'])d}{MM'}\\
     &=\frac{I(xy)}{xy}\,\frac{I(d)}d
                      \frac{q^{-a-b}}{I((xy,d))}.                    \tag{3211}
 \end{split}
$$
固定 $x,y,q,d,a,b$ 时两端素数已唯一确定，故只计一次，不必数 $r,r'$ 的可能值。去掉最后分母 $I((xy,d))$，用两个 $E$ 模拟保留，固定 $a$ 后 $\sum_b E_y(q,d,b)q^{-b}\le 1/(q-1)$，得到 $T_x$。反向得 $T_y$。若只求 $a<b$，则 $\sum_{b>a}q^{-b}=q^{-a}/(q-1)\le1/(q(q-1))$，给 $L_x$。加上 $b<a$ 得 $L_x+L_y$。若 $a=b$，则 $t\equiv q^a d\bmod15$ 满足 (3209)，且 $(15,xy,t)=(15,xy,d)$，所以分母的倒数至多 $h_s(x,y)$。因此一起可用 $h_s(x,y)$ 倍全部有序对，再加 $1-h_s(x,y)$ 倍指数不等者。这给 (3210)。特别 $u=u'$ 时 $x=y=1$，$A_s(1)=T_1$，其中只算异对时上界为 $2L_1$，因为此时 $a\ne b$。后三个 $s$ 在 (3209) 分别在 $x=y=1$ 时可取 $t=3,0,0$ 或其他合格值，00 类直接为零。

### 1.2 其余对的短约数

对 $\max(x,y)>J$ 保留负项的一部分。由 $c\mid z$ 和 $\beta\ge0$，
$$
 K(z,c)-g(z)\le\frac c{I(c)}-g(c)=\sum_{f\mid c}\eta(f).             \tag{3212}
$$
对 $f>Z$ 正是 (3206)。对 $1<f\le Z$ 舍弃 $\max(x,y)>J$ 和方向条件，只要求 $f\mid r,r'$。每个 $f$ 的价格等于或小于活跃表中按 $q$ 求和后平方的价格。正如 (3187)，每端 $M/f$ 仍有 top $q$，$I(r)\le I(f)I(u/f)$。故可取
$$
 W_s(Z)=\sum_{\substack{1<f\le Z\\f\ {\rm odd}}}
      \eta(f)\frac{I(f)^2}{f^2}\,G^*_{f,\sigma_s}.                   \tag{3213}
$$
合起来证明 (3207)。注意 (3212) 是在同一对上使用，未曾从扩大后的正项里减去一个也被放大的负项。

## 2. 上界与检验（P-GRH-98 续，PROVED）

所有平方量在下表乘 $10^{18}$ 后向上取整。最后一列记 $\sqrt{R_s+A_s(J)+W_s(J)}$ 的上界，$R_s$ 是 (3201) 的数，使用其算术含义时须 §3 的假设。$2L_1$ 只适用于 $u=u'$ 的异对，已含在 $A_s(1)$ 的估计内，**不再相加**。
$$
\begin{array}{c|r|r|r|r|c}
s&J& 10^{18}A_s(J)&10^{18}W_s(J)&10^{18}(2L_1)&
      \sqrt{R_s+A_s(J)+W_s(J)}\\\hline
01&1&109109793965291&0&188005108924&.024346442246\\
10&1&175730999698218&0&363106492266&.028392692717\\
11&1&143521391578914&0&289193380012&.026321183501\\
01&3&206096277489993&71097498266916&-&.027583205612\\
10&3&293029035358166&378352621208171&-&.036080405438\\
11&3&271095961871282&122357668183942&-&.030704021550\\
01&15&360953764408908&192573381674858&-&.032205071063\\
10&15&894695683225905&1003008035808078&-&.050280391000\\
11&15&819086478624442&567609737859246&-&.043999767338\\
01&55&752395533726798&408022922449551&-&.040546984009\\
10&55&2019602390782878&1863047234194862&-&.067179339272\\
11&55&1800504136232662&1063381228621911&-&.058422330270
\end{array}                                                        \tag{3214}
$$
最后一列按未整的 $A,W$ 合计，需在根号**内另加** (3206) 才覆盖全表。也可直接平方表末的向上取整值后再加 (3206)。其他 $J$ 见[逐行价格](code/receipts/radialtwin.txt)。

### 2.1 两个一次和的重用

只增加 [RADIAL §2.1](RADIAL.md) 的 (3188) 的两个累计量。同一 $q\le Q=30000000$、$i=1,3,\ldots,55$，取该处的 $g_{800-\lfloor20\lg i\rfloor,i}$ 上整到 $2^{-52}$ 的表示整数 $n$。因 $P^+(d)<q$，(3208) 中的 $\sum_d I(d)d^{-1}\sum_a E_i q^{-a}$ 正受这个数除以 $2^{52}$ 支配，不是用两次独立计数相乘。加到两个分子的是
$$
             y=\left\lceil\frac{2^{32}n}{q-1}\right\rceil,\qquad
             \left\lceil\frac yq\right\rceil .                       \tag{3215}
$$
最后除以 $2^{84}$。$n\le2^{60}$，$q<2^{25}$，项数不足 $2^{21}$，两累加器都在无符号 128 位内。程序还逐次检查。

对 $q>Q$，令 $F_i$ 是该列终值 terminal 除以 $2^{52}$，取**一次**。去掉下截断，$q$ 以及 $Q$ 以上的低位乘子都与 $15015$ 互素，故已处理部分由 $F_i$ 控制。$T_i$ 的每个 top 至多
$$
  \frac{F_i}{(q-1)^2}\prod_{Q<\ell<q}(1+2/(\ell-1)).
$$
$L_i$ 再除以 $q$。这里一份几何和来自 top，另一份是 (3208) 的外因子。局部对数至多 $2/\ell+4/\ell^2$。按 [CENTER §2.3](CENTER.md) 的 (110) 及其后分部求和，分别用 $(F,h,\nu,c)=(F_i,2,2,0),(F_i,2,3,0)$。$W$ 照旧 $G$ 行用 $(F_i^2,4,2,0)$。因此三个上界均收敛。取小、非负线性组合及开根按单调性代上界。

### 2.2 重放

取得 [RADIAL §§1–2](RADIAL.md) 的三份大表和测试小表后在本目录运行
~~~sh
for s in 1 2 3; do bash code/radialtwin.sh "$s"; done
python3 -I -B -S code/radialtwin.py check | cmp - code/receipts/radialtwin_check.txt
python3 -I -B -S code/radialtwin.py price | cmp - code/receipts/radialtwin.txt
~~~
三张 C++ 表分别用 CPU 54.7098、53.9017、56.3458 秒，前四列逐字节等于原平方表。[$Q=137$ 小表](code/receipts/radialtwin_check.txt) 用正项截断重查 37776 次贡献、168 个上界。另查 2168 个 $(z,c)$ 的 (3212) 后半不等式和 228600 次 (3209)–(3211) 的符号与指数切分，其中判空的 $(s,x,y)$ 有 332 个，非平凡折扣 468 个。两份 Python 收据各重放两次。

## 3. 有限桥段的使用（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这里仅继承 [RADIAL §4](RADIAL.md) 全部条件和 GRH 使用清单。即 [REPORT §3.1.2 (2998)](REPORT.md) 的 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md)，及第一族 $(1,1,1)$ 在 (370)、(176) 的调用。(3207) 没有新的零点输入。

在 (3202) 对每个 $s$ 可分别选 $J,Z$ 和 $B$，将其中的 $\mathcal D_s(B)^2$ 换成
$$
               A_s(J)+W_s(Z)+\Xi_s(B;J,Z).                         \tag{3216}
$$
其余 $\alpha,\mathcal I,\mathfrak G$、(3203) 的远端和右边不动。这样得到的充分条件由 (2998) 蕴涵，又蕴涵 (3203)，从而也够得 (12)、(N)、LP，另加 A2、V 可得 REPORT §3.1 的密度结论。第一步是 (3202) 还保留了原 $\mathfrak G_{\rm ax}$ 一支，第二步是 (3207) 和单调性。**未证这个充分条件。** (3206)、原桥段其他份额及远端仍要合计。不能把 (3214) 的最后一列视作已支付桥段的全部范数。
