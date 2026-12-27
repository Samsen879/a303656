# top 只在一轴时的非零型付款

## 1. 补充范围（P-GRH-116 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [RISING §§1、6](RISING.md) 的全部条件，$10^7$ 以下为旧集，$2^{39}$ 为前缀端点，在 D-CRIT 的原 (12)、原 schedule C、同一新旧历史中一次选定各颗目标。这里扩充的是非零型的可付范围。取
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p 9,\quad
 g=\operatorname{ord}_p25,\quad D=[h,g],\quad k=D/(h,g),\quad
 C=M/D,\quad L=C^2 k=M^2/(hg),\quad s=L\sqrt p/M .
$$
这里的 $L$ 与 (334) 的一次和无关。$p>2^{39}$ 为惰性素数，要求
$$
          97<q=P^+(D)=P^+(M)\le2^{24}.
$$
表内原有的 (817)–(819) 均保留，$B=3$，$\tau=.000084,\ b=.5001$。给定一个常数 $r_0\in\{1,3,5,7,9,11,13,15,17,21,25,31,65,101\}$，**同一张表**另可支付任一满足下式的非零型份额 $w$：
$$
 \boxed{\quad
 M\ge 2(q r_0/\tau)^2,\quad
 0\le w\le1,\quad ws\le\tau,\quad w^2(1/2+s)L\le bq .
 \quad}                                                          \tag{835}
$$
每个标签按其实际目标选一条表内规则，不叠加。另按 RISING §6 的 (710) 和小、大 top 付款。所取 $r_0$ 必须使用相应预算。这里没有改动 $1/25$、旧集或前缀的起点。

若 $C=1,\ k=q$，则 $L=q$，故 $q\sqrt p/M\le \tau/r_0$ 可整付。这允许一个轴上 $q$ 的阶指数比另一个轴少 1；特别地当 $q\Vert D$ 时**只有一轴的阶含 $q$**。后一种情形无法用 (815)，因为 $\rho=1,\ g_B(1)=1$。

这项改进本身只用有限素数表。与 RISING §6 合并时沿用其原来的 GRH 位置及参数，即 TWOMARKS §6、THREE §7、BLEND §2 的两族 $(Cd,C,C),([u,v],u,v),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,v],u,v),(\ell d,\ell,1),(u,u,1)$ 和交换两根分母的域。辅助素数和、(370)、(176) 大 top 和 (715) 只用第一族 $(1,1,1)$。本篇的 $q\le 2^{24}$ 新计数不用这条 RH。

## 2. 同时保留两个端点上的余因子

写 $\widehat r_p=M/q^{v_q(M)}$。对于 (435) 中的一对，先取真实的 $d=(\widehat r_p,\widehat r_t)$，再展开约数。用 RISING §§2–3 的 $\mu,V_w,A,Y,\Phi,H$，令
$$
 f_{p,d}=M/(qd),\qquad
 a_p(d)=\sqrt{\Phi(g_B(f_{p,d})/q)},\qquad
 z_p=\sqrt{bq/M}\,\mathbf1_{M\ge 2(qr_0/\tau)^2} .
$$
$e\mid d$ 时 $a_p(e)\ge a_p(d)$。在 (835) 下均值项仍用原未旋转的 (434)，因为 $wM\eta_{e_0}\le w/2+ws e_0^2\le 1/2+\tau e_0^2$，与 (818) 的均值证明相同。由于 $A=L(d,h)(d,g)/(Md)\le Ld/M$，且 $\mu\le1/2+s$，得到
$$
 Y\le 1/f_{p,d},\qquad
 V_w(d)\le\Phi(Y)\le H+bY,\qquad
          \sqrt{V_w(d)}\le a_p(d)+z_p\sqrt d .                    \tag{836}
$$
中间一式因 $Y>\tau/8$ 时 $\tau^2/(4Y)<2\tau<H$。对 RISING §3 的原有标签直接用 (817)，**不要求**它们满足 $Y\le1/f_{p,d}$。只要 (836) 最后一个不等式即可。

### 2.1 三个 Möbius 系数

对 $\nu=0,1/2,1$ 置
$$
 J_\nu(e)=\sum_{l\mid e}\mu_{\rm Mob}(e/l)\,l^{1+\nu}/I(l),\qquad
 j=J_0,\qquad D_*(e)=J_{1/2}(e)/j(e).
$$
$\mu_{\rm Mob}$ 为 Möbius 函数。对奇素数 $\ell^i\Vert e$ 取 $a=I(\ell)/\ell$ 若 $i=1$，否则 $a=1/\ell$。局部因子是
$$
 \frac{(\ell^i)^{1+\nu}}{I(\ell)}(1-a\ell^{-\nu}).
$$
三系数为正，且 $J_1(e)\le j(e)D_*(e)^2$，因为
$(1-a/\sqrt\ell)^2-(1-a)(1-a/\ell)=a(1-1/\sqrt\ell)^2\ge0$。所以对任一对有
$$
 \frac d{I(d)}\sqrt{V_p(d)V_t(d)}\le
   \sum_{e\mid d}j(e)
       (a_p(e)+z_pD_*(e))(a_t(e)+z_tD_*(e)).                     \tag{837}
$$
这里省略了 $V$ 的份额下标。先在 (836) 的乘积中展开四项，分别对 $d^{1+\nu}/I(d)$ 作除数和，再将 $a(d)$ 换到相应的 $e$。没有直接把 $f_{p,d}^{-1/2}$ 换成较小的 $f_{p,e}^{-1/2}$。

### 2.2 平方和

乘 $I(\widehat r_p)I(\widehat r_t)/(M_pM_t)$ 对同轮求和。将 (837) 写成坐标为 $(q,e)$ 的平方和，每组用一次三角不等式。第一项的组内平方价仍用 (821)–(822)。第二项有
$$
 \frac{j(e)I(e)^2D_*(e)^2}{e^3}
 \le W(e):=\frac{I(e)}e\prod_{\ell\mid e}
 \frac{(1-I(\ell)/\ell^{3/2})^2}{1-I(\ell)/\ell}.
$$
这是因为 $G(a)=(1-a/\sqrt\ell)^2/(1-a)$ 在 $1/\ell\le a\le I(\ell)/\ell$ 上递增，导数的符号由 $1-2/\sqrt\ell+a/\sqrt\ell$ 给定，$\ell=3$ 时也为正。固定 $R\mid15015,\ 15\mid R$。用 $I_{eq,R}(f)$ 表示只在 $\ell\mid f,\ \ell\nmid (eq,R)$ 上乘 $I(\ell)$ 的数，这里 $(eq,R)$ 表示 gcd。它上界 $I(\widehat r_p)/I(e)$，因为 $\widehat r_p$ 不含 $q$。代入 $M=qef$ 后每个 $M$ 最多一颗，故第二项的平方价至多
$$
 \boxed{\quad b\sum_q\frac1{q^2}
       \sum_{P^+(e)\le q} W(e)
          \left(\sum_{\substack{P^+(f)\le q,\ ef\ge 2q(r_0/\tau)^2\\
                             (2qef+1,R)=1}}
                      \frac{I_{eq,R}(f)}{f^{3/2}}\right)^2 .\quad} \tag{838}
$$
$e,f$ 均为奇正整数，1 允许。只有第二项要用 (838)。组内两项平方价上界分别为 $U,V$ 时，所收的是 $U+2\sqrt{UV}+V$，包括首轮和低位相关导致的全部交叉。$V$ 可取不同 $R$ 所给上界之小。

## 3. 正系数递推和向上取整

### 3.1 不超过 251 的因子

按 [PAIREDSIFT §§1–3](PAIREDSIFT.md) 令 $u=16$，$b_\ell=\lceil u\log_2\ell\rceil$ 用 $\ell^u$ 的二进长度，$N=68u$。$L_0(v)=\sum b_\ell v_\ell(v)$。用
$$
 m_q=b_q+\lfloor u\log_2(2r_0^2/\tau^2)\rfloor\le N .
$$
由 $ef\ge 2q(r_0/\tau)^2$，必有 $L_0(e)+L_0(f)\ge m_q$，因为右边不超过 $u\log_2(2q(r_0/\tau)^2)$ 的上整值。若这个实数是整数，后一结论仍成立。下取整由有理数的 $u$ 次幂先下整再找最高位。文件 [toploss.cpp](code/toploss.cpp) 按 residue $a\bmod R$ 存
$$
 W_i(a)=\sum_{e\equiv a,\ \min(N,L_0(e))=i}W(e),\qquad
 T_i(a)=\sum_{L_0(f)\ge i,\ (2af+1,R)=1}
                      I_{a,R}(f) f^{-3/2}.
$$
此处两和只允许已处理的奇素因子。初值只含 1。随着 $\ell$ 加入，$W$ 用指数 $v\ge1$ 向 $(\min(N,i+vb_\ell),a\ell^v)$ 推移，权为 $W(\ell)\ell^{1-v}$。$T$ 在 $(i,a)$ 处从 $(\max(0,i-vb_\ell),a\ell^v)$ 读取，权为 $\ell^{-3v/2}$，若非 $\ell\mid (a,R)$ 再乘 $I(\ell)$ 一次。$I_{a,R}$ 在加入当前素数以前的各素因子上与 $I_{a\ell^v,R}$ 相同。处理完 $q$ 后的未乘 $b$ 价为
$$
            q^{-2}\sum_{i,a}W_i(a)T_{\max(0,m_q-i)}(aq)^2 .
$$

固定 $G=2^{32},\ z_\ell=\lfloor G/\sqrt\ell\rfloor$。在 $W(\ell)$ 的 $G(a)$ 型因子（§2.2 中的函数）只把分子内的 $1/\sqrt\ell$ 换成 $z_\ell/G$，并把 $\ell W(\ell)$ 再向上到 $1/G$。$T$ 的公比用 $(z_\ell+1)/(\ell G)$。格子 $2^{-44}$ 向上。$W$ 对 $i<N$ 正序推移几何和，$T$ 对 $i>0$ 从已知小下标更新，最后才乘第一因子。$W_N$ 的几何尾先用总质量除 $\ell-1$ 上界每格，$T_0$ 用原最大值乘上整公比除以一减公比，按相应等式各迭代 52 次，保持上界。这一步允许 $\ell\mid R$ 的多对一推移。$T^2$ 也向上到 $2^{-44}$。存储和相加均验 64 位，乘法在 128 位中，第一因子不超过 $4G$，$T^2$ 乘法先验缩小后能放进 64 位；总和查 128 位溢出。各组结果向上到 $2^{-150}$。

### 3.2 此后的分组

只处理 [splitnorm_ranges.txt](code/receipts/splitnorm_ranges.txt) 的前 281 组（第 4–29 片）。另有 29 颗单独的 $101\le q\le251$。对组内相同的 $b_\ell=b_*$，上游整数给
$s\ge\sum2/\ell,\ r\ge\max1/\ell,\ w\ge\sum1/\ell^2$。令
$$
 a_0=\max(252,2^{\lfloor(b_*-1)/u\rfloor}),\qquad
 (s_W,r_W)=\left(s\frac{a_0}{a_0-2},r\right),\qquad
 (s_T,r_T)=\frac{G}{\lfloor G\sqrt{a_0}\rfloor}(s,r).
$$
$a_0\le\ell$。两组参数分别上界 $\sum W(\ell),\max 1/\ell$ 和 $\sum 2\ell^{-3/2},\max\ell^{-3/2}$。仍按 (369) 处理 $W$ 的 $1,2,\infty$ 范数和 $T$ 的 $\infty,4,2$ 范数。具体地，对任一列用相应的 $s',r'$ 和 $y'=(s'+r')/2$，统一移动 $h b_*$ 的新增系数不超过 $s'(y')^{h-1},\ h\ge1$。标记一个因子的证明同 (369)，$W$ 在 $\ell>251$ 的首项至少是公比，$T$ 首项为两倍公比。$i=N,0$ 处的公比级数直接求和。$s',y'$ 和每个格都按 $2^{-150}$ 上整，所得 $y'<1$。在全组加入后的表上每格、每一 gcd 类取三个 Hölder 上界之小，乘 $w$。全程用多精度整数。模 105 和 15015 的结果不必单调。

### 3.3 独立核对

按顺序在本目录运行，先有 [RISING §7](RISING.md) 的小约数表等收据。新计数的最后一步无需访问真实大素数表。

~~~sh
python3 -I -B -S code/siftranges.py 251 16 parts | cmp - code/receipts/splitnorm_ranges.txt
bash code/toploss.sh 15 4 test
python3 -I -B -S code/toptest.py | cmp - code/receipts/toptest.txt
for R in 105 15015; do
  bash code/toploss.sh "$R" 16
  cmp ".work/toploss_${R}_16.csv" "code/receipts/toploss_${R}_16.csv"
done
~~~

[独立程序](code/toptest.py) 从不超过 101 的素数正幂直接展开两列，按 $2^{-116}$ 向下，在 5 个截面一共比较 20475 格。所有格均在 C++ 上界以下，两列的最大差向上为 $783,50$ 个 $2^{-44}$。对 $1\le d\le2047$ 的奇数直接按平方自由项收根式，核验 4693 项。另在 $p\le2^{18},\ q\ge7$ 用 fibrekit 取真实阶，得到 top 只在一轴的 128 颗，其中 64 颗 $L=q$。取子集的 954 个实际非零 fibre，调低 $w$ 在三个测试系数上共核方差 2862 次。没有把小素数样本说成满足 (835) 的大下限。两份 (838) 主表 CPU 分别 5.46289 和 53.8328 秒。

## 4. 合并结果

仍按 §1 的 GRH 原文及范围，逐个有限截断取 [RISING §6](RISING.md) 的两种余表及全部付款。只加 (835)，用 (836)–(838) 与原表共同付款，取 SIGNENERGY 的 $n=256,t=10$，即第 2–9 片。每颗整数 $M$ 在第二笔表中只出现一次。即使实际选非零目标的颗数很少，(837) 也允许用全部候选。组合次序为每组先对两笔平方价根号求和再平方，逐片加总向上至 $10^{-18}$ 后才加均值。其余全按 RISING §6，10 用 (808) 的 32 段和 (809)。以下只给每种 parity 必须**另外假设**的余表上限，$R'$ 和 $R_M$ 是两套可选条件。

|$r_0=7$|$J$|$R'$|检验上界|$R_M$|检验上界|
|---|---:|---:|---:|---:|---:|
|00|38|.1591|.199911699085413|.1513|.199935808570574|
|01|46|.0344|.039997117953435|.0336|.039970237070883|
|10|49|.0012|.039984957129965|.0012|.039971273773861|
|11|48|.0005|.039968449540038|.0004|.039975547607767|

00 列检验范数 $<.2$，其余是原平方价反例的右侧 $<.04$。取相应的 $R'$ 或 $R_M$ 上限时，任一规定 parity 可推出原 (12) 的该类结论。其余量化照 RISING §6。此处未证无界截断上这些条件本身。第一项平方价之和上整为 .000133981778251919，(838) 的和为 .000107197088676719，两笔含交叉且逐片上整前为 .000451822903626887 以内。

脚本第 3 参数 $-r_0$ 表示用两种模数逐组取小，正 1 表示 $r_0=1$ 且只用 15015。最后两行是小一些的 $r_0$ 对照；$r_0=5$ 时 10 的 $J=49$ 已过而 11 的 $J=48$ 尚未通过。收据内的 $-1$ 是余表界 0 时仍未通过的标记。

~~~sh
python3 -I -B -S code/topprice.py 10 3 -7 32 38 146 248 249 348 | cmp - code/receipts/topprice_10_3_-7_32.txt
python3 -I -B -S code/topprice.py 10 3 -5 16 38 146 247 248 249 347 348 | cmp - code/receipts/topprice_10_3_-5_16.txt
python3 -I -B -S code/topprice.py 10 3 1 16 38 138 247 248 249 347 348 | cmp - code/receipts/topprice_10_3_1_16.txt
~~~
