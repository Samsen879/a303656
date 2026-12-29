# 把逐颗折扣和同阶总额度用于同一批难点

## 1. 四列总额及一套共同阶额度（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)，原 schedule C、同一份新旧全体历史、给定 parity $c=(c_1,c_2)$ 和每颗预先固定的单一目标。本篇仍在完整一轮首次达到 $1/25$ 时取 [BARE §2](BARE.md) 的同一个非负单位检验函数 $F\le5$。

在 BARE §2.3 只变更 1024 块（上端 $2^{41}$）的前缀签名，按 [FRONT §6.12](FRONT.md) 含入第 11 片。对每条重新在 [EXACTSIEVE §6.1](EXACTSIEVE.md) 的整张高度表检验严格不等式，然后按 (1612) 加回 $.00062309$，扣 $a_{256}$ 的 $.000652790895$。列号即 $3^{c_1},5^{c_2}$ 的指数。

|$c$|$b_0$|扣过 (1407) 后|加回旧无穷端再扣 $a_{256}$ 后 $B_c$|
|---|---:|---:|---:|
|00|22|.10432238|.104292679105|
|01|20|.11864762|.118617919105|
|10|22|.09449949|.094469789105|
|11|22|.10178475|.101755049105|

因此在 (1612) 的用法下，按 [LOGGRID (2521)–(2522)](LOGGRID.md) 计价后，四列可共同使用
$$
 B_*=\min_c B_c=.094469789105,\qquad
       B_*-.000192225784-.094=.000277563321 .                         \tag{2530}
$$

对所有奇数 $D>1$，取 [ORDTRIM (1993)–(1996)](ORDTRIM.md) 的 $\mathcal E,\mathcal A,H_1,H_2$，定义
$$
 \begin{split}
 H_*(D)&=\mathbf1_{D\ge2^{304}}+\mathbf1_{D\ge2^{400}}
   +\frac12\sum_{\substack{(l,e)\in\mathcal A\\ l\ge480}}
                 2^e\mathbf1_{D\ge2^l}+\frac{H_1(D)}{32}+\frac{H_2(D)}{16},\\
 \sqrt{\mathcal E(H_*)}&\le .000274640529097690<.000275 .              \tag{2531}
 \end{split}
$$
**验证。** 对 [ORDCAP §6](ORDCAP.md) 的 (853) 方法 2、$u=32$，使用 [原平方表](code/receipts/couple2_32.csv) 的全部 52 行。末行加 (850) 的 $2^{-182}$。各行 $s$ 各阶梯 $l$ 开根向上取到 $2^{-176}$ 得 $b_s(l)$。把 (2531) 第一行的前三项写成 $\sum_l w_l\mathbf1_{D\ge2^l}$。每行内用三角不等式，行间无交叉，故前三项合计开根的上界为
$$
      \sqrt{\sum_s(\sum_l w_l b_s(l))^2}\le.000269954113902225 .
$$
每个单独阶梯也核到与 (1995) 相同的 $10^{-18}$ 取整值。后两项开根各为至多 $117/2^{27}$、$1/2^{18}$，相加得 (2531)。例如 $D\ge2^{304}$ 时至少 1 单位，$D\ge2^{400}$ 时至少 2 单位，$D\ge2^{864}$ 时至少 $4\lg D$ 单位。末断言到 $2^{65536}$ 用每一段台阶的左端高度与右端的 $4\lg D$ 比，以上用 $t=\lg D\ge4\lg t$，此处 $H_1/32$ 已有 $2^{53+\sqrt{t\lg t}/2}$。

**零点清单。** (2530) 在 (1612) 调用两族 $(m_b,Cb,Cb)$ 或第一族 $([60,m_b],Cb,Cb)$，$b,m_b$ 取 EXACTSIEVE 真指标项的值；在 $a_{256}$ 调用两族 $(C,C,C),(Cb,C,C)$ 和第一族 $([60,Cb],C,C)$，此处 $b$ 如 PLAINPOWER (1526)。高幂、虚质量、补偿仅用第一族 $(1,1,1)$。(2522) 的 (2496) 用两族 $(d,d,1),(d,1,d)$，(2507) 用两族 $(d,d,d)$，(2500)、(2509)、(2525)、(2527) 的素数误差用第一族 $(1,1,1)$。(2531) 仅在 (370)、(648) 所用 (121) 需第一族 $(1,1,1)$。签名及所有有限表合并、下文的分配与对偶均不用额外的零点条件。

**重放。** 在本目录执行，原始输入见 EXACTSIEVE §6.1、FRONT §6.12 和 ORDCAP §6。三次分别核了 96、48、48 个严格比较，均包括较短前缀作为检查，只有 1024 块的行进入 (2530)。

~~~sh
set -eu
for c in 0 1 2
do
    bash code/match12.sh "$c"
    cmp ".work/match12_$c.txt" "code/receipts/match12_$c.txt"
    cmp ".work/match12_${c}_check.txt" "code/receipts/match12_${c}_check.txt"
done
python3 -I -B -S code/dualorder.py 12 | cmp - code/receipts/dualorder12.txt
~~~

## 2. 保留每个共同约数的二阶价格

以下沿用 [GAPCOVER §1](GAPCOVER.md) 的 $j,X,M,A\le B,C,P,D,q,r,z$，特别 $p>2^{256}$、$C=M/D$、$j=\lfloor\lg p\rfloor$。取 [BARE (1608)](BARE.md) 的 $h,g,n=(h,g), k=D/n, I,\kappa_q,\Gamma$。$K_D=\kappa_q I(r)$。取 [RESIDUALPRICE (2504)–(2505)](RESIDUALPRICE.md) 的 $W_p,f_i,J_i,\chi$。$i=0$ 指零目标，$i=1$ 指非零。**保留** $f_i>0$ 的类型，但 0 还须满足
$$
               (3^{c_1}5^{c_2})^D\equiv-1\pmod p.                    \tag{2532}
$$
事实上 $9^a25^{-b}$ 走遍阶 $D$ 的子群，所需比值为 $-5^{c_2}/3^{c_1}$。$D$ 为奇数，且 $3^D,5^D\in\{1,-1\}$，故 (2532) 等价于可解。不愿读取符号时可放掉 (2532)，所得条件稍强。

以下每个表达式只在保留的类型使用。省略 $p$ 下标，设
$$
 \begin{split}
 b_0&=1,\qquad x=k/\sqrt D,\qquad T=hg,\\
 b_1&=\frac1n\left\lfloor\min\left\{
    n f_1/C,\ n\Gamma,\ n J_1/C,\ T/p+\sqrt p,\
    1+\max\{2.08\,T^{1/3},4T/p\}\right\}\right\rfloor .
 \end{split}                                                         \tag{2533}
$$
此处 $b_0$ 独立于 §1 前缀参数。对 $e\mid r$ 写 $v=(e,n)$，$t_p(e)=D/(e\max(h/(e,h),g/(e,g)))$，并取
$$
 \begin{split}
 \beta_0(e)^2&=1,\qquad \beta_1(1)^2=b_1^2,\\
 \beta_1(e)^2&=\min\Big\{\Gamma^2,\ b_1J_1/C,\ b_1 t_p(e),\
       b_1 v/n+k/e,\ b_1^2/e+pv/n^2,\\
   &\hspace{38mm}
       4 b_1 v/(3n)+\max\{4x\sqrt{b_1 v/e},8 b_1/(3Ce)\}\Big\}
                        \qquad(e>1),\\
 G_i&=\max_{e\mid r}\beta_i(e) .
 \end{split}                                                         \tag{2534}
$$
均取非负根。若 $b_i=0$ 删除该型；实际有命中时 $b_i>0$。则
$$
 \begin{gathered}
 D\mu_p\le b_i,\qquad
 \frac1e\int(D\eta_{p,e})^2\le\beta_i(e)^2,\qquad
 b_i\le G_i\le\min\{\Gamma,\sqrt{b_i J_i/C}\}.                      \tag{2535}
 \end{gathered}
$$
这里 $\mu_p$ 是整周期命中率，$\eta_{p,e}$ 是 Haar 下给定两轴模 $e$ 的条件命中率。零型用核的投影，或用 $\mu_p=1/D,\ D\eta\le e$。非零型的 (2533) 用 (2494)、(173)、[PRICE §1.3](PRICE.md)、[CENTER (104)](CENTER.md) 证明中的取整前估计和 [UNIFORM (165)](UNIFORM.md) 第一行。因 $nD\mu_p$ 是整数可以向下取整。对于 (2534)，前三项是 (173)、均值乘上条件最大值（两种分别用 PRICE 和 [AXISCOUPON (1874)](AXISCOUPON.md)）。后面三项用 CENTER §1.1 的格子式。$N_j$ 是 $ev$ 个陪集对的命中数，此处 $j$ 仅为格子标号，
$$
     \frac1e\int(D\eta_{p,e})^2=\frac{v}{n^2}\sum_jN_j^2,\qquad
     \sum_j N_j\le n b_1 .
$$
异点有序对合计至多 $Dn/(ev)$，即得第四项。相对真实格子均值的偏差平方和至多 $p$ 得第五项。最后用 (165) 第二行取 $L=Dn/(ev)$，代 $p>2CD$。$e=1$ 另有 $\eta=\mu_p$，且 $b_1\le J_1/C,\Gamma$。这就验证了 (2535)。

取 $J(d)=d/\varphi(d)$，$m_{qd}=\max(255,\lfloor\lg(qd)\rfloor)$。对每个 $p,i$ **分别** 算一个有限线性规划
$$
 \begin{split}
 U_i&=\min_{\alpha_d\ge0,\ d\mid r}
      \sum_{d\mid r}\frac{\alpha_d I(d)J(d)}{d\,m_{qd}},\qquad
      \sum_{d\mid e}\alpha_d\ \ge\ \frac{e\,\beta_i(e)^2}{I(e)}
                                          \quad(e\mid r),\\
 T_i&=4.2j^2 C U_i/b_i,\qquad
   0<T_i\le\frac{4.2j^2 J_i\tau(r)}{m_q}.
 \end{split}                                                         \tag{2536}
$$
此处 $T_i$ **尚未除以 $q-1$**。令 $j_*(d)=\sum_{l\mid d}\mu(d/l)l/I(l)$，非负，$j_*(d)I(d)J(d)/d\le1$，见 (47)。因此 $\alpha_d=j_*(d)G_i^2$ 可行，给出末尾上界。目标系数均正，可取闭有界次水平集，最小值存在且因 $e=1$ 为正。可以直接用这组可行解绕过优化。另一种轻量选择是把 $G_i^2$ 换成 $\max_{d\mid e\mid r}\beta_i(e)^2$，约束逐条仍成立。

**Schur 行的证明。** 在 (2512) 同一二阶和中，保持 (2511) 内第二类所有颗的原价，对未付款的实际类型给绝对份额 $x_p\in[0,1]$。设 $\tau_p$ 为本轮已读低位上的单颗条件命中率。定义
$$
       t_i^*=\frac{T_i}{q-1},\qquad a_i=5K_D b_i/D .
$$
则 (2512) 根下可以改为
$$
                 s_2^2+\sum_{p} x_p^2 (a_i/5)t_i^* ,               \tag{2537}
$$
其中 $s_2^2$ 取 (2521)，和号只过未付颗。实际上，对于同轮两颗 $p,p'$ 取 $e=(r,r')$。由 (46) 的条件化及 (2535)，乘积上界为
$$
    I([r,r'])\,e\,\frac{\beta_i(e)}D\,\frac{\beta'_{i'}(e)}{D'} .
$$
对已在第二类的端点沿用 (46) 的 $\sqrt{Z_i J_i}/M$ 代替 $\beta_i(e)/D$。对角同样成立。将两个端点各乘自己的份额，按 (48) 用 $g_p=1/(M\log^2 M)$ 对每对作加权算术几何平均。每颗的 $\beta_i(e)$ 此时允许随搭档而变。第二类一侧的行和未动。另一侧的行和有
$$
 \begin{split}
 \sum_{p':q'=q} I([r,r'])e\beta_i(e)^2g_{p'}
 &\le I(r)\sum_{d\mid r}\alpha_d I(d)
      \sum_{\substack{l\ {\rm odd},\ qdl\ge2^{255}\\2qdl+1\ {\rm prime}}}
            \frac{I(l)}{qdl(\log(qdl))^2}\\
 &\le \frac{I(r)}{q-1}\frac{6(1+1/(255\log2))}{\log2} U_i .
 \end{split}                                                         \tag{2538}
$$
第一行先用 $I([r,r'])=I(r)I(r')/I(e)$，然后用 (2536)，$d\mid r'$ 时 $M'=qdl,\ I(r')\le I(d)I(l)$。第二行用 (45) **第一** 个上界，$J(qd)/(qd)=J(d)/(d(q-1))$。乘 $\kappa_q x_p^2/(D^2g_p)$ 后用 $\log M\le j\log 2$ 及 $6\log 2+6/255<4.2$ 即得 (2537)。两类标签之间的交叉已按原权包含，换某个端点的估计不要求对方也换成同一估计。由 (2536)，$t_i^*\le (4.2/4.35)t_i$，此处右边 $t_i$ 见 (2505)。

### 2.1 直接检查

~~~sh
python3 -I -B -S code/dualprojection.py | cmp - code/receipts/dualprojection.txt
~~~

对 $11\le p\le4096$ 的惰性素数，四列共 1140 个零型直接相交，426 个可解，全部符合 (2532) 和准确命中数。再取 $p=1084103,1164811,2161279,2161927,10003951,10023511$，均有 $D>300001,P^2>M$，以 parity 10 和目标 4 枚举完整命中点，在 54 个约数上直接比较 (2533)–(2535) 的每个上界。测试非零型的局部公式时取 $R_p=1$，未使用远端分段表。平方根先通过平方比较核不等式，做线性规划时把 (2534) 最后一项的根向上取到 $2^{-96}$。六次的可行值除以 $\tau(r)\max_e\beta_1(e)^2/255$（同一取整后的表）依次小于 $.424,.453,.588,.603,.447,.310$。对这六张表和小素数上的零型表，分别验证原规划可行性及相同值的非负对偶解 $y_e$，
$$
  \sum_{d\mid e\mid r}y_e\le I(d)J(d)/(d\,m_{qd}),\qquad
  \sum_{e\mid r}y_e e\beta_i(e)^2/I(e)=U_i .
$$
比较只要逐个约束相乘再求和，不依赖求解器的最优性声明。这些小例未用于估计真实无穷和。
