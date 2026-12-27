# 用真实命中率少付低位 inflation

## 1. 范围和每一对的两种情形

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇对非零目标单独作较小估计，[TWOMARKS (432)](TWOMARKS.md) 中用它替代 [PAIREDSIFT (371)](PAIREDSIFT.md)。只在 §3 的 $q>2^{24}$ 处用上述第一族 $(m,u,v)=(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 零点假设。合并 (432) 仍按该式的依赖使用本段假设。

在原 D-CRIT (12) 的同一全体历史下，考虑任意有限个
$$
 p>2^{39},\quad C=1,\quad k=D/n\le K=31,\quad n=(h,g),\quad
               z_p\ne0,\quad 97<q=P^+(D)\le2^{64}.
$$
两个小 top 段在 (432) 已由 $z_0,z_1$ 支付。确实 $D=(p-1)/2\ge 2^{38}$，故 $16k^2\le D$，[式 (173)](UNIFORM.md) 给 $\Gamma_p=1$。每个 $D$ 只有一个候选。固定任意 parity，所有目标事先固定。

记 $b=.5001,\ \epsilon=.000084$，$r=r_p=D/q^{v_q(D)}$。$e$ 是 $r$ 的初始积，即取所有不超过某个界的素因子并保留其整次幂，也允许空积。由 [CENTER (104)–(106)](CENTER.md)，在两个指数都读到模 $e$ 后的 Haar 条件命中率 $\eta_{p,e}$ 满足
$$
 D\eta_{p,1}=E_p/n\le b,\qquad
 D\eta_{p,e}\le\tfrac12+\epsilon e^2.                            \tag{433}
$$
因为每格是两个大小为 $x=h/(h,e),\,y=g/(g,e)$ 的陪集。非零目标的命中数至多 $xy/p+\sqrt p$，乘 $D/(xy)$ 后用 $D/p<1/2$、$(h,e)(g,e)=e(e,n)\le e^2$ 和 $k\sqrt p/D<\epsilon$。最后一个不等式来自 $31^2(2+2^{-38})2^{-38}<\epsilon^2$。

若 $s$ 为 $r/e$ 的最小素因子，令 $i_s=I(s)$；空余积时令 $i_s=2$。取
$$
 A_p=\min\left(b,\min_{e>1}
      \max\left\{\frac{1/2+\epsilon e^2}{I(e)},\frac b{\sqrt{i_s}}\right\}\right).
                                                                    \tag{434}
$$
这里仅在初始积中取最小，允许只挑部分考察，空积对应外面的 $b$。固定每颗实现这个上界的一个选择及其截止素数（空积取 1）。令 $V_p(d)$ 为 (106) 中以真均值为中心的方差除以 $d$。对本节子表 $U$ 有
$$
\begin{split}
 {\cal N}(U)^2 &\le M_*+B_*,\\
 M_* &= \sum_q\left(\sum_{p:q_p=q}\frac{I(r_p) A_p}{D_p}\right)^2,\\
 B_* &= \sum_q\sum_{p,t:q_p=q_t=q}
 \frac{I([r_p,r_t])}{D_pD_t}\,d\sqrt{V_p(d)V_t(d)},\qquad d=(r_p,r_t).
\end{split}                                                        \tag{435}
$$
此处 $\kappa_q=1$。用条件并集率不超过各 $\tau_p$ 之和，展开对含自项的有序对。对每一对考察 $D_p\tau_p\cdot D_t\tau_t$ 的期望。

* 若存在共同低位素数 $\ell$ 在两截止点之后，因 $I(\ell)$ 不减，两侧均有 $A\ge b/\sqrt{I(\ell)}$。对非负乘积先用 D-CRIT (4)，在 Haar 下以 $d$ 条件化。按 CENTER §1.1 费用至多 $I([r_p,r_t])(b^2+d\sqrt{V_p(d)V_t(d)})$。用 $I([r_p,r_t])=I(r_p)I(r_t)/I(d)$，第一项可计入 $M_*$。
* 否则设 $t$ 截止较晚或相同。给定至 $t$ 截止的整个历史，对更晚的低位用 (4)。这可逐块照用 (4) 的核上界，因为每种先前状态的后继质量均归一。两侧在更晚处已无共同素数，故改用 Haar 后乘积的积分分离。先用 (433) 将 $t$ 端换成 $I(e_t)A_t$。再对 $p$ 截止之后到 $t$ 截止之间的 $p$ 端坐标用同样的条件版 (4)，其余坐标只用质量守恒。此时 $p$ 端正好已在其截止以后的所有坐标上作了 Haar 平均，至多 $I(e_p)A_p$。两次 inflation 的乘积为 $I(r_p/e_p)I(r_t/e_t)$。故本对只用 $M_*$ 即可。

第二种情形包括无共同低位的对，也包括两侧截止已把共同素因子全部读完的自对。将非负的 $B_*$ 扩到所有对得 (435)。没有在偏置测度下减去 Haar 均值。

## 2. 均值的余类表

取 $u=12,N=38u,\ R=255255=3\cdot5\cdot7\cdot11\cdot13\cdot17,\ Q=30000000$。令 $b_\ell=\lceil u\log_2\ell\rceil,\ L(v)=\sum_{\ell^j\Vert v}j b_\ell$。逐个处理奇素数，保存
$$
 T_i(x)=\sum_{\substack{v\ \text{只含已处理素数}\\ L(v)\ge i}}
      \frac{A(v)I(v)}v\,\mathbf1_{(2xv+1,R)=1},
 \qquad 0\le i\le N,\quad x\bmod R .                             \tag{436}
$$
起初只含 $v=1$，权 $A=b$。在处理完 97 前暂用 $A(v)=b$。之后 $A$ 只看 $v$ 的 97-smooth 部分 $d$，对于 $3\le d<2^{16}$ 取 (434) 中 $d$ 的所有初始积。第二项的 $1/\sqrt{i_s}$ 向上取为 $.866026$ 或 $.707107$，取决于 $d/e$ 是否含 $\le31$ 的素因子。这是安全的，因为余下素因子若有也都 $>97$。其余用 $b$。因此对将来任意 top 都是 (434) 可用的上界。

新素数 $\ell$ 的正幂列为
$$
 G_i(x)=\sum_{j\ge1}\ell^{-j}T_{\max(0,i-j b_\ell)}(\ell^jx)
       =\ell^{-1}(T_a(\ell x)+G_a(\ell x)),\qquad a=\max(0,i-b_\ell).
$$
当 $q=\ell>97$，先计 $G_N(1)^2$，因 $D\ge 2^{38}$ 蕴涵 $L(D)\ge N$ 且 $p=2D+1$ 与 $R$ 互素。再以 $T+I(\ell)G$ 代换 $T$。在 $\ell=97$ 更新后，所有被选中的 $d$ 尚无大于 97 的因子。用 $2^{-52}$ 的倍数，将 $(b-A(d))I(d)/d$ **向下**取整，从所有 $i\le L(d),(2xd+1,R)=1$ 的格子减去。逐列以前缀最小值替换仍上界 (436)。全部其余除法向上到 $2^{-52}$。递推 $G_0$ 时以 $\max_x T_0(x)/(\ell-1)$ 为上界起迭，迭代到 $\ell^j\ge2^{54}$，每次仍为上界。$G_i=G_0$ 对 $i\le b_\ell$ 成立。

在 $\ell$ 依次超过 $251,2500,50000,1300000,7000000,17000000$ 时把当前模数分别除以 $17,13,11,7,5,3$。对每个新剩余类取旧表中同余且不被本次去掉的素数整除的 $x$ 的最大值。以后所需 $x$ 仅为 1 及以后素数的乘积，均在其中。取最大值和上面的正算子保持上界。最终 $Q$ 后用 [CENTER §2.3 (110)](CENTER.md) 的 $G$ 行，$F$ 取末表 $T_0$ 上界的平方。因为此后因子照常给 $1+2/(\ell-1)$，没有再次给予折扣。该尾和不用 GRH。

## 3. 偏差的共同因子与小指标

取 $R=15015$，仍用 $u=12,N=456$。先在真对中写 $D=dq f$，其中 $d=(r_p,r_t)$ **恰好**为共同低位。取 $P=2.001>p/D$，$f_>$ 为 $f$ 去尽所有 $\le31$ 的素因子所得。因 $d\mid D$，
$$
 \frac{(d,n)}n=\frac{d(k,D/d)}D=\frac m{q f},
 \qquad m=(k,q f)\le\min(K,f/f_>).
$$
这里用了 $q>97$。代入 (106)，$p(d,n)/n^2=(p/D)k m/(q f)$，得到
$$
 V_p(d)\le b\frac m{q f}+\min\left\{\frac Kd,\frac{P K m}{q f}\right\}.
$$
令 $\sigma(f)=\min(f_>^{-1/2},\sqrt{K/f})$。开平方并用几何平均数再给一条上界，得
$$
 \sqrt{V_p(d)}\le Y_{d,q}(f)=
 \sqrt{b/q}\,\sigma(f)+\min\left\{\sqrt{K/d},
 \sqrt{P K/q}\,\sigma(f),\left(\frac{P K^3}{dq}\right)^{1/4}f^{-1/4}\right\}.
                                                                    \tag{437}
$$
记 $I_a(f)=\prod_{\ell\mid f,\ \ell\nmid(a,R)}I(\ell)$ 只取素数。按另一端 $D'=d q f'$，有 $I([r_p,r_t])\le I(d)I_{dq}(f)I_{dq}(f')$。在代入 (437) 后才解除对 $f,f'$ 的共同因子限制，以正项扩张
$$
 B_*\le \sum_{97<q\le 2^{64}}\frac1{q^2}
       \sum_d\frac{I(d)}d
       \left(\sum_{\substack{f\\dq f\ge 2^{38}\\ (2dq f+1,R)=1}}
         \frac{I_{dq}(f)}f Y_{d,q}(f)\right)^2 .                   \tag{438}
$$
$d,f$ 都可取 1 及所有仅含不超过 $q$ 的奇素因子的正整数。$d$ 已非真 gcd 的新增项只用于放大数值和，不对新增的对主张 (437)。

### 3.1 四个尾和

用 [PAIREDSIFT (366)](PAIREDSIFT.md) 的分段和尾和，$W(d)$ 改为 $I(d)/d$，$T_i(a)$ 中改用 $\mathbf1_{(2af+1,R)=1}$，分别加入以下四个权
$$
       1,\qquad f_>^{-1/2},\qquad f^{-1/2},\qquad f^{-1/4}.
$$
设 $i=\min(N,L(d)),\ h=\max(0,N-i-b_q)$。取 $Z_i=2^{-i/(u+1)}$ 和 $\rho\ge1/q$。所有步长都满足
$u\log_2\ell\le b_\ell\le(u+1)\log_2\ell$，故 $1/d\le Z_i$，且 (438) 中每个真 $f$ 都有 $L(f)\ge h$。对四列值定义
$$
 \begin{split}
 U&=\min(L_0,\sqrt K V),\\
 {\cal F}_{i,\rho}(A,L_0,V,Z)&=\sqrt{b\rho}\,U+
      \min\left(\sqrt{K Z_i} A,\sqrt{P K\rho}\,U,
                  (P K^3\rho Z_i)^{1/4} Z\right).
 \end{split}                                                       \tag{439}
$$
在 $W_i(a)$ 后乘以用 $T_h(qa)$ 四列代入的 $\mathcal F^2$，累加再乘 $q^{-2}$ 即上界单个 top 的 (438) 项。这里每项 min 先在各个上界求和后再取，方向为放大。

### 3.2 递推和取整

至 251 保留每一剩余类，以 PAIREDSIFT (368) 的 $S,V$ 表示质量和尾和的两方向移位。新素数 $\ell$ 的质量表增量是 $I(\ell)H(S,W)$，其中 $H=A(X+H)/\ell$ 在 $(A,X)=(S,W)$ 处。尾和表仍按其第二行更新，$H$ 换成 $z V(X+H)$ 的解，$z$ 依次取
$$
 1/\ell,\quad \begin{cases}1/\ell&\ell\le K\\\ell^{-3/2}&\ell>K,\end{cases}
          \quad\ell^{-3/2},\quad\ell^{-5/4}.
$$
在质量表第 $N$ 行和尾和第 0 行，分别由总质量除以 $\ell-1$、第 0 行最大值乘 $z/(1-z)$ 起迭 52 次。合并剩余类时需把每个逆像都加上。所有除法和根号向上至 $2^{-44}$ 的倍数；$\rho,Z_i$ 在 (439) 中先向上至 $2^{-150}$，然后四个系数和 $\sqrt K$ 分别向上到 $2^{-44}$。

251 以上用 PAIREDSIFT §2.2 在每个 gcd 类内对 $W$ 和四张尾和表保存 $(t,2t')$ 范数，$t=1,2,\infty$。先用 Hölder，再用 $\|\min(f,g)\|\le\min(\|f\|,\|g\|)$ 和三角不等式，把 (439) 的四个输入都换成对应的 $2t'$ 范数。按 (369) 每格取三种乘积的最小。每组加入后再计价。对本组的 $s,y,\rho$，质量表用原 $s,y$，四列分别将这两个数都乘以
$$
                 1,\quad \sqrt\rho,\quad\sqrt\rho,\quad\rho^{1/4}.
$$
理由是组内总指数为 $m$ 的每一项都至多多出上述乘子的 $m$ 次幂。本组对应的 $q^{-2}$ 总量上界仍为 $w$。至 $2^{24}$ 用素数筛的实际 $b_\ell$ 分组。之后用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 满足 RH，在 PAIREDSIFT (370) 的四分之一窗取该式 $s,\rho,w$；换成 $u=12$ 后 $b=12k+3(h'+1)$，$0\le h'\le3,24\le k<64$。放大步长先于定义 $W_i$，且这个步长比 $u\log_2\ell$ 多至多 3，故 (439) 中 $Z_i$ 仍可用。所有组用 GMP 和 $2^{-150}$ 的单位上整。

小素数表的质量合并、加法及缩窄均验溢出。两个 64 位数相乘加 $2^{44}-1$ 在 128 位内。单格的 $\mathcal F^2$ 先上整到 $2^{-44}$，乘 $W_i$ 再用带检测的 128 位整数累加。均值表中各数组随 $i$ 不增，更新前查首行最大整数 $<2^{61}$，$G$ 上界整数不超过 $2^{60}$，故线性更新和一次除法前的加法在 64 位内。折扣表另验累加及减法，top 平方用带检测的 128 位累加。

### 3.3 计入更大 top

$q>2^{64}$ 时，直接用 [TRANCHES (176)](TRANCHES.md) 最后三行，仍只用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。因 $\Gamma_p=1$ 且每个 $D$ 至多一颗，这三段完整平方价合计至多 $3610\cdot10^{-12}$。与 (435) 的 top 不相交。§2 已将均值向无穷扩张，重复上界部分可以保留。

## 4. 结果和剩余额度（P-GRH-116 · CONDITIONAL）

含舍入的上界如下。显示数值上取整到 $10^{-18}$，相加前用原有理数。

|项|平方价|
|---|---:|
|均值至 $Q$|.000157408411085522|
|均值超过 $Q$|.000003639696890058|
|偏差至 $2^{64}$|.000013673984699762|
|超过 $2^{64}$ 的完整价|.000000003610000000|
|合计|.000174725702675341|

所以在 §1 的 GRH 下，$p>2^{39},q>97,C=1,k\le31$ 的所有非零目标在**任意有限面板、同一历史**上的范数满足
$$
               \nu_1^*\le.013218385025235 .                       \tag{440}
$$
对 $q\le97$ 不再向这项收钱，因为它们在前两项中。将 (432) 中的 $\nu_1$ 换成 (440) 的未显示上整值，仍先验证 $A\le.2$，再用严格不等式。下表的 $D'$ 是 (432) 左边除 $.4 R'$ 外的全部，显示时向上至 $10^{-15}$，额度取 $10^{-4}$ 的倍数，全部按 $D'+.4 R'<.04$ 检查。

|$J,u,s$|$c$|$D'$ 上界|$R'$ 可取上限|
|---|---|---:|---:|
|55,8,401|00|.007155790903460|.0821|
|55,8,401|01|.019853967694936|.0503|
|55,8,401|10|.036806412784767|.0079|
|55,8,401|11|.034367470402346|.0140|
|54,10,401|00|.007155790903460|.0821|
|54,10,401|01|.020709565974668|.0482|
|54,10,401|10|.038728987852660|.0031|
|54,10,401|11|.036245300762991|.0093|

第二组的 (425) 用 $(J,u,s)=(54,10,401)$，257 组，1077865 个素数，最大未扣款归一化价上整为 25.763048958422392。三类的 $W_*$ 依次为 $.010010271709479,.025344139032097,.024145601593292$ 以内。在 $q>2^{24}$ 的部分仍取 $J=52$ 的行。其它计算、角点的有向取整和验证同 TWOMARKS §§3–7。

对每个 $c$ 和每个整数 $n\ge39$，若 [TWOMARKS §6](TWOMARKS.md) 原删除后的余表 $2^{39}<p\le2^n$ 有 (336) 中的有理份额使 $R'$ 至多为所选一行的上限，则 (12) 的新集平方价 $<1/25$，从而得 (N)。只允许整套使用。本结论不提供 $R'$ 的无界验证。合并时除 (440) 中的 $\zeta_{\mathbb Q}$ 外，用到的零点假设按 TWOMARKS §6 的各项原文，特别是 BLEND §2 所列的两族域。

## 5. 本目录重放

~~~sh
bash code/firstmean.sh 255255 12 30000000 16
cmp .work/firstmean_255255_12_30000000_16.csv code/receipts/firstmean_255255_12_30000000_16.csv
bash code/nonzerovar.sh 15015 251 12
cmp .work/nonzerovar_15015_251_12.csv code/receipts/nonzerovar_15015_251_12.csv
python3 -I -B -S code/nonzerovar.py report code/receipts/nonzerovar_15015_251_12.csv | cmp - code/receipts/varreport.txt
python3 -I -B -S code/firstmean.py report code/receipts/firstmean_255255_12_30000000_16.csv | cmp - code/receipts/meanreport.txt
python3 -I -B -S code/joint.py code/receipts/marks_55_8_401.txt | cmp - code/receipts/joint55.txt
~~~

第二组用时 1456.866 秒，主程序 693.608 CPU 秒。重放时另执行

~~~sh
bash code/twomarks.sh 54 10 401
cmp .work/marks_54_10_401.txt code/receipts/marks_54_10_401.txt
python3 -I -B -S code/markscheck.py table code/receipts/marks_54_10_401.txt
python3 -I -B -S code/joint.py code/receipts/marks_54_10_401.txt | cmp - code/receipts/joint54.txt
~~~

均值表 251.294 秒，1857858 颗奇素数，4878 个初始积中 4211 个非零扣款；偏差表最终重放 160.293 秒。第一组末三行和第二组末两行只用收据。小参数的独立复核另运行

~~~sh
bash code/firstmean.sh 105 4 113 10 test
python3 -I -B -S code/firstmean.py test .work/firstmean_105_4_113_10_test.csv | cmp - code/receipts/meantest.txt
bash code/nonzerovar.sh 105 113 4 deep
python3 -I -B -S code/nonzerovar.py test .work/nonzerovar_105_113_4_test | cmp - code/receipts/vartest.txt
python3 -I -B -S code/histcheck.py | cmp - code/receipts/histcheck.txt
~~~

前两对命令按剩余类的乘法循环直接做幂级数的有理数求和，均值 149205 格、260 个折扣，偏差 624225 格、231 组大素数，幂和单格上整比精确解最多多 2 和 3 个最小单位。最后一项用 fibrekit 在 $101<p\le16000$ 取 $C=1,k\le31,q\ge11,r\mid G$ 的惰性素数，$G=105,315$ 分开（重叠各算一次）。固定 parity 10、$z_p=1+(p\bmod11)$，用第二轴查表找完整命中。小例没有 $D\ge2^{38}$，以实际的 $E_p/n,p/D$ 和各格最大值取代 (433)、(437) 的大数常数。对 $G$ 各素数幂 $e$ 在每个历史状态依先前的两个坐标删去 $\lfloor e^2/4\rfloor$ 个子点，得到分别有 4921 和 42883 个活原子的 D-CRIT §3 型测试核。逐对直接积，再检查所有截止组合的 §1 两种上界。共 2079 个投影、938 个自对、465 个异素数无序对。1772 个组合有更晚的共同低位，4748 个没有，后者中有 2854 个具有共同因子且两端截止不同。

## 6. 非零项和前缀使用同一分段（P-GRH-116 续）

仍取 §1 原 GRH。这里 (435) 的偏差尾和同 §3 只用第一族 $(1,1,1)$；在支付其它三行和 BLEND 的删除时，按 [TWOMARKS §6](TWOMARKS.md) 的逐行域及假设。筛和分组本身无须 GRH。沿用 (431) 的记号和 20 片版 $P$。不改变增加的付款范围。把 §4 所有 $\nu_1^*$ 标签从外部内积改入 (419) 的 $b_\ell$。

### 6.1 逐片上界

片号 0 至 30，左端含、右端不含，最后一片无上界，各起点为
$$
 \begin{gathered}
 3,5,37,101,251,401,601,751,1001,1401,2001,3001,5001,7501,9974,\\
 15001,20001,30001,50001,70001,100001,150001,200001,300001,\\
 500001,700001,1000001,2000001,4000001,8000001,2^{24}.
 \end{gathered}
$$
对 $s\ge3$ 取 $U_s$ 等于该片 (435) 两项上界之和的平方根。每片内 (436) 仍逐素数计算，记账时才分段。偏差在 §3.1 的组上加片号细分，仍按素数递增处理，$q\le251$ 则直接逐颗记账。$q\ge2^{24}$ 的 160 个组仍用原序。末片的均值余量 (110) 与偏差并计，$q>2^{64}$ 的**两项整体**直接加入 $3610\cdot10^{-12}$ 的完整价；保留 (110) 在这个区间的正项仅是增大上界。细分后均值不变，偏差加完整价向上为 $.000013643770037606$，合并范数至多 $.013217105508136$。各片数值在 [nonzeroparts.txt](code/receipts/nonzeroparts.txt) 前 30 行，计算中平方根向上到 $10^{-24}$。

令 $H=P(30,35)+Z_6+U_{30}$，按 1 至 30 编号写
$$
 v_1=P(0,2)+z_0,\quad v_2=P(2,3)+z_1,\quad
 v_s=P(s,s+1)+U_s\quad(3\le s<30),\quad v_{30}=H .
$$
这里 $P(0,2)$ 取 SELECTOR 的合并上界。令 $e_i=\sqrt{\sum_{s=i}^{30}v_s^2}$，
$$
 \begin{split}
 p&=(e_1,e_{22},e_{26},H,\ P(31,35)+Z_7+U_{30},\
                                  P(32,35)+Z_8+U_{30}),\\
 m'_s&=\begin{cases}11/10&s=1,2,30,\\2&s=3,4,\\5&5\le s<30.\end{cases}
 \end{split}
$$
在 (431) 仅把首个加权平方和改成 $\sum_{s=1}^{30}m'_s v_s^2$ 并代入新 $p$，所得上界记为 $\mathcal B$。每项轮权在片上恒定；不同片的支撑互斥，故基项加平方，同片的前缀和非零项先加范数。第 4、5 组都可把末片整体 $U_{30}$ 用于控制增量。这里只对余下的 $a_G$ 和 $b$ 增量这样放大，未重复支付其基项。令
$$
 \boxed{\quad D''=\mathcal B+W_*+.4\cdot .001276043,\qquad
          D''+.4R'<.04,\quad .001276043+R'\le1/5 .\quad}           \tag{446}
$$
后两条件充分，因为在 (419) 中取 $A=.001276043+R',\rho=0$，$\nu^2-2\nu A$ 在 $\nu\ge1/5$ 不减。故同 §4，只要每个 $c,n$ 的余表均能按上限通过 (336)，原 (12) 推出 (N)。

### 6.2 数值

下表为 $D''$ 向上至 $10^{-15}$。行内取相同 $J$ 的付款，其余 $W_*$ 参数允许按 $c$ 单独选取。$s=101$ 时取 [CURVE (442)](CURVE.md)，其余同 §4。全部三行对 $q>2^{24}$ 都用 $J=52$ 的价作上界。

|$J,u,s$|00|01|10|11|
|---|---:|---:|---:|---:|
|54,10,401|.003878401784979|.018408331254520|.036940981951419|.034172153968308|
|52,4,101|.003878401784979|.020623752468841|.041902250198773|.039311664380825|
|52,10,101|.003878401784979|.019859568792566|.040315209753946|.037754697214189|

第一行可取 $R'$ 上限 $(.0903,.0539,.0076,.0145)$。后两行的 10 即使 $R'=0$ 仍未给出 (446) 的证书；11 及另外两类各自已能用第三行。负的整数额度没有充分条件的含义。不能从这里读出任何真实费用下界。

~~~sh
bash code/nonzeroparts.sh
cmp .work/nonzeroparts_mean.csv code/receipts/nonzeroparts_mean.csv
cmp .work/nonzeroparts_var.csv code/receipts/nonzeroparts_var.csv
python3 -I -B -S code/nonzeroparts.py regroup .work/nonzeroparts_var.txt | cmp - code/receipts/partscheck.txt
bash code/twomarks.sh 52 10 101
cmp .work/marks_52_10_101.txt code/receipts/marks_52_10_101.txt
python3 -I -B -S code/markscheck.py table code/receipts/marks_52_10_101.txt
python3 -I -B -S code/joint.py code/receipts/marks_52_10_101.txt | cmp - code/receipts/joint52.txt
python3 -I -B -S code/nonzeroparts.py code/receipts/marks_54_10_401.txt code/receipts/marks_52_4_101.txt code/receipts/marks_52_10_101.txt | cmp - code/receipts/nonzeroparts.txt
~~~

第二行的递推收据生成见 [IID §4](IID.md)。非零两表共 376.257 秒，复核用 fibrekit 独立从素数重做低于 $2^{24}$ 的 217 组并接上 160 组尾和，全部相同。总体均值与原十行逐字节相同，小素数偏差加总与原表相同。第三行递推 266 组、墙钟 1556.039 秒，主程序 702.594 CPU 秒。

### 6.3 将零型范围再降一位

$J=53,u=11,s=101$ 用 270 组，(425) 的 $W_*$ 依次不超过 $0,.010282362854911,.026128239567782,.025142473878123$。其余收入 (446) 的项目与 §6.2 最后一行完全相同，$q>2^{24}$ 仍按 52 的行付。$D''$ 向上为
$$
     (.003878401784979,\ .018680422399952,\ .037725082487104,\ .035169026253138).
$$
所以可取 $R'$ 上限 $(.0903,.0532,.0056,.0120)$。这仅以 (446) 的方式使用 (425) 的 $D\ge 2^{53}$ 范围，$2^{39}<p<2^{54}$ 之间未删去的类型仍须交给余表。没有添加零点假设。主程序 908.398 CPU 秒，重放用时 2197.315 秒。

~~~sh
bash code/twomarks.sh 53 11 101
cmp .work/marks_53_11_101.txt code/receipts/marks_53_11_101.txt
python3 -I -B -S code/nonzeroparts.py code/receipts/marks_53_11_101.txt | cmp - code/receipts/pricemarks_53_11_101.txt
~~~

### 6.4 在不同 parity 上分别定插值端点

取 $J=52$。仅在 $c=10$ 用 [CURVE §4](CURVE.md) 的 $l=475$、每位 11 格，此类未截掉任何系数，$W_*\le .028258090404809$。其余各类仍用 §6.2 最后一行。若 $c=11$ 强行使用同一截短值，则 $D''$ 的本次上界反而到 $.051735661200419$。面板的 parity 在开始前就已固定，故可按其分开证明，并无逐轮切换。合并后的上界为
$$
 D''\le(.003878401784979,\ .019859568792566,\ .039854933324131,\ .037754697214189).
$$
取 $R'$ 上限为 $(.0903,.0503,.0003,.0056)$，最紧的两项 $10,11$ 在加 $.4R'$ 后分别至多 $.039974933324131$ 和 $.039994697214189$。付款的重叠按 §4、§6.1 处理。特别是已付的每颗 $C=1$ 零型，无论其 $k$ 为何，在 $D\ge2^{52}$ 不再列入余表。此结论全部使用 §4 同一 GRH 及其相同域。

~~~sh
bash code/halfcorners.sh 52 11 475
cmp .work/half_52_11_475.txt code/receipts/half_52_11_475.txt
python3 -I -B -S code/nonzeroparts.py code/receipts/half_52_11_475.txt | cmp - code/receipts/pricehalf_52_11_475.txt
~~~

270 组，主程序 934.174 CPU 秒，重放共 2418.909 秒。最后另算 10 的 $J=51,u=4$。按 CURVE §5 用 17、19，按 WEIGHTMARK §§5–6 取 $d_*=4$ 并用 (449)，上界为 $W_*\le.030196115727225$，$D''\le.041806146171321$。此行没有通过，不能据此判断真实费用。$q>2^{24}$ 的辅助行是 48。

~~~sh
bash code/auxmarks.sh 51 4 6 4
cmp .work/aux_51_4_6_4.txt code/receipts/aux_51_4_6_4.txt
python3 -I -B -S code/nonzeroparts.py code/receipts/aux_51_4_6_4.txt | cmp - code/receipts/priceaux_51_4_6_4.txt
~~~

### 6.5 使用有序扣款

只将 §6.4 的 $c=10$ 换成 [WEIGHTMARK §§5–6](WEIGHTMARK.md) 的 $J=52,u=10,l=475,d_*=4$，从 101 起用 (449)。正跳转仍按 00 角点在本格选定同一抽取概率。$W_*\le.027356487226734$，$D''\le.038953330146056$，加 $.4\cdot.0026$ 后至多 $.039993330146056$。故 (446) 对 $J=52$ 的余项数组可用
$$
                    (.0903,\ .0503,\ .0026,\ .0056).
$$
上两节其它条件全部保留。计算 266 组，主程序 832.993 CPU 秒，共 2170.389 秒。

~~~sh
bash code/priority.sh 52 10 475 4
cmp .work/priority_52_10_475_4.txt code/receipts/priority_52_10_475_4.txt
python3 -I -B -S code/nonzeroparts.py code/receipts/priority_52_10_475_4.txt | cmp - code/receipts/pricepriority_52_10_475_4.txt
~~~
