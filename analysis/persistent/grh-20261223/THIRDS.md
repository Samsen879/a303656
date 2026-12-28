# 在共同指标的条带内保留因子 3

## 1. 适用条件（P-GRH-91 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [COUNTMEAN §§1–5](COUNTMEAN.md) 的带、历史及两份 (1421) 的非负有理系数。单看 $226\le j<288$，$h\le17$，$H\ge101$。$B,u,r,G,S,U,H,E$ 如 (1419) 及 (1426)，$R=32$。本篇的 $j$ 不是 $J$。取本篇用到的所有 $w$，在 (1144) 用两族 $(Cw,C,C)$，在 $3\nmid Cw$ 的可解符号支按 (1219) 用第一族 $([60,Cw],C,C)$。$w$ 包含 $d,d/3$（仅 $3\mid d$）、转移后各个乘积 $w\ell^a$。计素数幂及虚质量只用第一族 $(1,1,1)$ 的 RH。其它付款保留 [AUTOROW §§1–2](AUTOROW.md) 各处引用的 GRH 范围。没有在任意两份不同历史中分别取极大后作差。

## 2. 对约数的归一化

固定该带内的一个 $C$。在 (1426)–(1430) 和 (1425) 的直接界中，
$$
        \varphi(d)Z_d\qquad\text{均可加强到}\qquad
                     \frac{\varphi(Cd)}{\varphi(C)}Z_d .               \tag{1432}
$$
这里 $Z_d$ 不改，仍含 $VC^2\varphi(C)/.3691$。证法是将其中归一化因子 $\varphi(C)$ 抵消。分裂域次数为 $C^2\varphi(Cd)$，故直接界主项正好适用。误差中 $\varphi(Cd)/\varphi(C)\le d$，整数界同样成立。对 (1390) 归纳时，
$$
        \varphi(Cd\ell^a)\ \ge\ \varphi(Cd)\varphi(\ell^a).
$$
这就覆盖首幂和 (1427) 内全部保留的高次幂。对 (1428) 单独扩大 $Z_{d\ell^a}$ 时，用的也是这个关系及 $\varphi(Cd)/\varphi(C)\le d$。其余积分仍关于真实 $\lg d$，无需替换为 $\lg\varphi(d)$。所以原递推表不变。

令 $A_i(z)$ 为对 $\lg d\le z$ 的第 $i$ 列上界。可用 (1425) 与 (1430) 取小。写 $A_i(z)=A_i(0)$ 若 $z<0$。$z$ 非负时两列非降。若 $3\mid d$ 并且 $3\mid C$，
$$
       \varphi(d)Z_d\le\tfrac23 A_0(z).                                \tag{1433}
$$
因为 $\varphi(Cd)/(\varphi(C)\varphi(d))\ge3/2$。这里无须符号支。若 $3\mid d,\ 3\nmid C$，$d$ 平方自由且原子集满足符号要求，则
$$
       \varphi(d)Z_d\le
         \min\{A_0(z),\,2A_1(z-50/32)\}.                              \tag{1434}
$$
这是对真实限制集合先用 $Z_d\le Z_{d/3}$，再用 $\varphi(d)=2\varphi(d/3)$ 及 $2^{50}<3^{32}$。在 $d/3$ 上允许用符号价，因为 $3\nmid C(d/3)$。另一支仍是原来在 $d$ 上的无符号价。这个证明适用于三个有可能出现的符号，未假设符号等价于 $3\mid D$。$3\nmid d$ 时仍按原来的两列。

## 3. 六个小区间使用同一组系数

令 $s=0,\ldots,5$，上端 $h_s=h-s/24$，取 $h_s-1/24<\lg C\le h_s$。令 $U_s=U+s/8$。有
$$
  U_s\le j/2-\lg(.693148j)-3h_s,\qquad
  j-h_s-1-U_s\ge H-s/12>H-1.                                        \tag{1435}
$$
保留原 $E$，递推表采用 $H-1$。在第 $s$ 段价格记为 $A_{i,s}(z)$，可直接用这个表在 $\max(0,z-s/8)$ 处给出的 (1425)、(1430)。对 (1425) 的实数证明，将 $U$ 代为 $U_s$，越界系数可用 $3.15+.027(\lceil z-s/8\rceil-u)_+$。对第二支，将递推的 $d\le2^{U-y}$ 统一换成 $d\le2^{U_s-y}$，由 (1435) 的下界沿用 (1427)。当 $z<s/8$，用 $z=s/8$ 的较贵上界即可。这只影响价格，不改 (1420) 的大区间包络，也不扩大 $t$ 的许可上限。

在第 $s$ 小区间对奇数 $C$ 将 $\lceil S/(C\varphi(C))\rceil$ 按 $3\mid C,\ 3\nmid C$ 两类分别求和，除以 $S$ 记为 $b_s,c_s$。这些均为原带的精确分拆，因 $h\le17$ 可逐个计。记 $b_*=\sum b_s,\ c_*=\sum c_s$。以 $z=k^+/32$ 为 (1424) 的上长度，在 (1423) 的每一项上两列分别用下表的价格。

|列|$3\nmid d$|$3\mid d$|
|---|---|---|
|$3\mid C$|$\sum_s b_s A_{0,s}(z)$|$\frac23\sum_s b_s A_{0,s}(z)$|
|$3\nmid C$ 且有符号|$\sum_s c_s A_{1,s}(z)$|$\sum_s c_s\min\{A_{0,s}(z),2A_{1,s}(z-50/32)\}$|

按 (1421) 的无符号系数求第一行得到 $x_3$，按有符号系数求第二行得到 $y_*$。各项非负，取小均对同一列的同一对象有效，所以上界可逐项加。此处已经乘入各 $C$ 的倒数权，**不再乘** (1237) 的 $F,F_3$。相反，若使用整带上界则仍要乘该权。

### 3.1 整带价格怎样取小

设 $(p,q)$ 为 (1416) 的含历史扣减两列，$m$ 为不带该扣减的无符号列，$(x,y)$ 为 COUNTMEAN 在母带上的无符号和有符号价格，均未乘 (1237) 倒数权。令 $\lambda$ 为 (1315) 的 $.515\cdot2^{-l}$ 的上界（程序先将 $2^{-l}$ 的有理上界上整至 $1/S$，再乘 $.515$）。用
$$
 \begin{split}
  K&=\min\{b_*p,b_*x,x_3\}+\min\{c_*q,c_*y,y_*\},\\
  L&=(b_*+c_*)\min(m,x),\\
  P_{\rm new}
    &=\frac{5\cdot.3691}{.693147j}\big[(1-\lambda)K+\lambda L\big] .
 \end{split}                                                         \tag{1436}
$$
这里 $q$ 只指价格，非 top。$K$ 付符号子集的真实 $\rho_p$，$L$ 覆盖完全不限制符号、取 $\rho_p=1$。确实，在符号子集上 $\rho_p\le(1-\lambda)\rho_p+\lambda$，在其余标签 $\rho_p\le\lambda$，对 $00$ 仍可用 (1315) 中的借用符号。由 [LIFTCREDIT §3.3](LIFTCREDIT.md) 和上表，(1436) 对应原 (1237) 同一计价。原先的 (1332) 只留在 $p,q$ 里。若未算第三个候选，可去掉 $x_3,y_*$。旧候选和 COUNTMEAN 的两列均逐项有序，且脚本还检查整笔上整后新价不超过 (1416)。没有给真实算术命题多分配一份费用。

## 4. 移到相邻窗口的证书

行号 $L_0$ 指 AUTOROW 的 $4y$，$20\le L_0<56$，$l=L_0/4+(j-256)/40$。在一组至多十个连续窗的第一窗 $a$，固定 $L_0,B$，求一对 (1421) 的有理系数，记 $u(a)$ 为 (1419) 的整数部分。在每个后续窗把每个正的 $t$ 换成 $t+u(j)-u(a)$，常数列仍用原来的 0。使用前核 $u(j)\ge u(a)$。这个变换**不保证覆盖**。在新参数下对 (1420) 的全部 $m,n$ 计算精确最小比值，按 COUNTMEAN §4 重归一，然后再验 (1421)。核验不通过就不能据此改价。故没有假设价格单调，也未把样本的改进外推到其它窗。

在整数表中将 $c_{abt}$ 放大 $Z=2^{64}$ 倍。对固定的 $(a,b)$，在每个总下长度 $k$ 直接算
$$
                  R Z c_{ab0} + \sum_{t>0} Z c_{abt}(Rt-k)_+ .        \tag{1437}
$$
每两个相邻折点之间是等差数列。用这一数列逐项乘入 (1424) 的虚质量和表内上界。质量的单位为 $1/S$，整带上界的单位为 $1/S$，表内含 $b_s,c_s$ 的则为 $1/S^2$。两种分子都除以 $ZRS$ 上整一次，输出单位分别为 $1/S,1/S^2$。整带 (1423) 的取小仍用 COUNTMEAN §2 的规则。用 (1436) 时取 $1/S^2$ 上整的加权括号，再按 $10^{-28}$ 上整整笔，按 (1416) 在同一母带替换一次。

## 5. 逐条核验

~~~sh
python3 -I -B -S code/counttap.py test | cmp - code/receipts/counttap.txt
python3 -I -B -S code/thirdprice.py test | cmp - code/receipts/thirdprice.txt
~~~

在 COUNTMEAN 的八组数据上另测平移 1、5、9 窗，同窗的 (1437) 与逐个 $t$ 分算的结果相差不超过 $1/S$。对 540 个细段独立逐数核 18127 个奇整数权，另直接核验 3456 组 Euler 函数乘积不等式。八组 $3\mid C,3\nmid C$ 的混合倒数权价格（尚未取 (1436) 的 $\lambda$）相对上一个整带方案减少了 4.6427% 至 7.9458%（比例逐组向下取至百万分位）。详见 [第三列校验](code/receipts/thirdprice.txt)。这些只是上界之间的差异。

## 6. 把两批证书代回整表（P-GRH-32、91 续，CONDITIONAL）

沿用 (1417) 在 [AUTOROW §5](AUTOROW.md) 的条件，$m_0=40,g=8,b=48,e=288,v=9$。只改 (1416) 中下列格在 $226\le j<256$ 的价格，仍限 $j\ge J$。每一有序对依次为 $L_0,B$。
$$
  (20,26),(21,28),(22,30),(23,30),\quad
  (24,34),(25,34),(26,36),(27,38).
$$
按 (1436) 逐个换掉同一整格，令 $a_{j,L_0,B}$ 为换后的新分子。对 (1416) 的累计价减去
$$
   \sum_{J\le j<256}\big(p'_{j,L_0,B}-a_{j,L_0,B}\big).
$$
未列的格子不改。只在换完以后的整表上取覆盖前缀的较小值。不在格之间调动质量，尤其 $J=236$ 不拿前十窗的差额。用 AUTOROW §2 的同一证明，若 (1406) 和
$$
                    \forall c,\quad F^\circ_{c,J,48}(U)\le t_c         \tag{1438}
$$
成立，则得原 (12) 与 (N)。按 (1406) 取 $G_0=1000$，已扣该项的两个方案和 §6 的四列数值均同 [AUTOROW §5 (1431)](AUTOROW.md)。每个单格虽有节省，所选累计方案没有改进。见 tapfirst 与 autolong 两份收据的逐字核对。用的 GRH 除了 AUTOROW 明列的各项，仅为本篇 §1。有限条件和 (1406) 的无穷条件均为 OPEN。

**勘误。** 本轮早期版本的累计程序把 $L_0$ 当成已移位的 $4y$，导致 $J<256$ 时对错误的条带扣去差额，撤回原 §§6–7 的数值表。现汇总按未移动的 $L_0-20$ 定位数组，复核则独立按两个实际端点匹配，检验
$$
 [L_0/4,(L_0+1)/4]+(j-256)/40
       =[y,y+1/4]+(j-J)/40 .
$$
例如 $J=226$ 时 $L_0=20$ 是标号 $4y=17$ 的行，实际选 $4y\ge20$ 便不会用这笔。给定 $j$，先按此对应逐条替换，再累计再挑选。改动不涉及任何真素数筛及 (1416) 的生成程序。

### 6.1 重放

在前述 AUTOROW §5 的收据基础上，从本目录执行以下命令。校核只需标准库。只在重新找系数时才用 scipy.optimize.linprog，换一个 LP 版本可能给出同样合格的其它系数。证书中的整数应单独验证。

~~~sh
for i in 0 1; do
  a="code/receipts/anchor_$i""_226_256"
  python3 -I -B -S code/counttap.py audit "$a.txt" | cmp - "$a.rows"
  python3 -I -B -S code/thirdprice.py price "$a.txt" | cmp - "$a.third"
  python3 -I -B -S code/tapcheck.py "$a" | cmp - "code/receipts/tapcheck$i.txt"
done
python3 -I -B -S code/taprows.py both code/receipts/anchor_{0,1}_226_256.rows |
  cmp - code/receipts/tap01.txt
python3 -I -B -S code/tapcap.py emit 288 2560 9 226 236 -- tap01 |
  cmp - code/receipts/tapfirst.txt
python3 -I -B -S code/tapcap.py audit tapfirst 226 236 -- tap01 |
  cmp - code/receipts/tapfirst_check.txt
~~~

如需重新找第一批系数，运行下列命令，第二批改 0 为 1。输出为候选，不能覆盖已经核验的收据。

~~~sh
mkdir -p .work
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/tapbuild.py 0 226 256 >.work/anchor_0_226_256.txt
~~~

240 个整格都严格省。这个计数包括不同改价选项，不能当作最终表中实际用到的格数。tapcheck.py 逐条重建证书的首尾窗，对原始价格逐个 $t$ 直接求值，对子区间再直接求六段之和，比对 (1437) 的整数算法。第三列无符号支另有逐格 $2/3$ 上整，重算先保留分母 3 到最后，差的上界由该列对应的非负乘数和给出。tapcap.py audit 使用 autoaudit.py 的反向复加，按两个 $J$ 和六个 $b$ 核 288 个严格比较，最小余量至少 $152112\cdot10^{-16}$。核验只检查已选方案的可行性。

两批各 120 行中各有 24 行首尾直接重算，共 6753831 和 6877382 个非零循环项。母带价逐项一致，含 3 的细分价在上述上整范围内。

## 7. 扩至 32 对参数及 3072 块前缀

(1438) 中有限端的前缀改成 [FRONT §6.9](FRONT.md) 时，也可将表延至 3072 块。仍用同一 $j$ 区间，除 §6 的八对外，再用下列 24 对。
$$
\begin{array}{rrrr}
 (28,40)&(29,40)&(30,42)&(31,44)\\
 (32,46)&(33,48)&(34,48)&(35,48)\\
 (20,24)&(20,28)&(21,26)&(21,30)\\
 (22,28)&(22,32)&(23,32)&(24,32)\\
 (24,36)&(25,36)&(26,38)&(27,40)\\
 (28,42)&(29,42)&(30,44)&(31,46)
\end{array}
$$
按相同的行号校正，$e=288,v=9,b=48$，$4y$ 按 (1431)，两个起点 $J=226,236$ 在 §6 的六个前缀上仍与 AUTOROW §5 相同。新增的 3072 块端点为 $3\cdot2^{41}$，其后到 $2^J$ 的四个 (1438) 充分门槛（扣额同 §6）如下。负值表示这一方案不能给该类非负额度，未推出真值超支。

|$J$|前缀|00|01|10|11|
|---:|---|---:|---:|---:|---:|
|226|$3\cdot2^{41}$|.00594907|.00028188|−.00417484|−.00201697|
|236|$3\cdot2^{41}$|.04247154|.03617411|.03127745|.03364279|

~~~sh
for i in 2 3 4 5 6 7; do
  a="code/receipts/anchor_$i""_226_256"
  python3 -I -B -S code/counttap.py audit "$a.txt" | cmp - "$a.rows"
  python3 -I -B -S code/thirdprice.py price "$a.txt" | cmp - "$a.third"
done
python3 -I -B -S code/tapcheck.py code/receipts/anchor_{2,3,4,5}_226_256 |
  cmp - code/receipts/tapcheck25.txt
python3 -I -B -S code/tapcheck.py code/receipts/anchor_{6,7}_226_256 |
  cmp - code/receipts/tapcheck67.txt
python3 -I -B -S code/taprows.py both code/receipts/anchor_{2,3,4,5,6,7}_226_256.rows |
  cmp - code/receipts/tap27.txt
python3 -I -B -S code/tapcap.py emit 288 3072 9 226 236 -- tap01 tap27 |
  cmp - code/receipts/tapsum.txt
python3 -I -B -S code/tapcap.py audit tapsum 226 236 -- tap01 tap27 |
  cmp - code/receipts/tapsum_check.txt
~~~

共 960 行，866 行严格改进，其中另 192 行直接重算 53197530 项，按 §6.1 通过。总价 336 个严格比较通过，最小余量至少 $152112\cdot10^{-16}$。
