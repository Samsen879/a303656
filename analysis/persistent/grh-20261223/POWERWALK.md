# 保留质因子重数的约数转移

## 1. 付款对象与参数（P-GRH-91 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用 [BOTH §§1–2](BOTH.md) 的 (1312) 与 [LIFTCREDIT §§1–4](LIFTCREDIT.md) 的同一历史。只改 [CHARGED (1236)](CHARGED.md) 中第一项 $2A$ 的 $A$，保留 (1214) 作为备选。取 $224\le j<768,\ X=2^j,\ V=j\log2$，惰性素数 $X<p\le2X$ 的 $C,D$ 均为真值。取一个条带 $2^l<C\le 2^h$，$0<l<h\le j/6-121/8$，$H_0=j-h,\ H_1=j-l$，并限 $P^+(D)\le2^B$。有 $H_0-1\le\lg D<H_1$。参数满足
$$
 B,u,K\in\mathbb Z,\quad 18\le B\le64,\quad 36\le u<H_0/2,\quad
 K\ge1,\quad 2^u C^3 K V\le\sqrt X,\quad t=u-B\ge14.
$$
与 (1214) 一样，$B=0$ 或 $t<14$ 时不做这一步。除去不改变的部分，新增的零点假设调用仅为下列几类。

* 用 (1144) 的两个域 $(Cw,C,C)$，其中 $w\mid D$ 为正整数，含重复幂。在 $w\le2^u$ 且 $K\ge60$ 时可改用同域 (1145)。在本篇新增的误差和辅助项上不要求符号，故不从 (1219) 再省一半。
* (121) 的有理素数计数以及 (1209)–(1210) 的倒数和用第一族 $(1,1,1)$ 即 Riemann zeta 的 RH。
* 下面 $P_t$ 仍按 [INTERVAL §1](INTERVAL.md) 的清单：两族 $(Cd,C,C)$、$3\nmid Cd$ 时符号支的第一族 $([60,Cd],C,C)$；扣 (1332) 时两族 $(Cwa,C,C)$ 及 $3\nmid Cwa$ 时的第一族 $([60,Cwa],C,C)$，下界用第一族 $(1,1,1)$。没有将截断外的 $w$ 代入 (1145)。

### 1.1 用于一次和的记号

用 [EDGEWEIGHT §1](EDGEWEIGHT.md) 的正泛函 $\mathcal Z$，固定 $C$、限制 $P^+(D)\le2^B$，允许再限符号、取子集、乘 (1320) 的 $0\le\rho_p\le1$。$Z_w=\mathcal Z(\mathbf1_{w\mid D})$，即按 $VC^2\varphi(C)/.3691$ 归一化的 $1/(p-1)$ 和。$g$ 同 (1354)，有 $g(\ell)=1/3$ 至 31，随后为 1。以下各和只计奇数，且只含 $\le2^B$ 的素因子。$P_t$ 是逐项对 $2^t<w\le2^u$ 得到的 $\sum g(w)Z_w$ 上界，可在符号支与无符号支分别用原来的 (1360)，或按 LIFTCREDIT §3.3 对 (1360) 加入 (1332)。$t>0$ 且 $w$ 奇，所以左端开闭无差别。

对任意 $w$ 定义非负数
$$
 \begin{split}
 G(w)&=g(\operatorname{rad} w),\qquad
 \Psi(w)=\sum_{\ell^2\mid w}(1+1/g(\ell))\lg\ell,\qquad
 W(w)=G(w)\Psi(w),\\
 R_*&=\prod_{3\le\ell\le31}\ell,\quad
 b(w)=2\lg(w,R_*),\quad
 L\in\{10,14,18,22,26\},\\
 \lambda&=H_0-1-2t-L>0,\qquad a(w)=g(w)+W(w)/\lambda .
 \end{split}                                                           \tag{1366}
$$
$\ell$ 表示素数，未约束上限的定义同样可用于其他奇数。特别是 $g$ 在非平方自由数处为 0，而 $W$ 在平方自由数处为 0。$\lambda$ 不为正的候选直接弃用。$W$ 是本篇的辅助权，不是投影系数。

## 2. 把小重复幂留在同一恒等式里

对每个 $w$ 有
$$
    \sum_{\ell^r\mid w,\ r\ge1}(\lg\ell)a(w/\ell^r)
          \le (\lg w+b(w))a(w)+W(w).                                  \tag{1367}
$$
对 $G$ 的同一卷积等于 $(\lg w+b(w))G(w)$，因为指数 $v>0$ 时有 $v-1$ 次局部比为 1，另一次为 $1/g(\ell)$。于是 $d\mid w$ 时 $\Psi(d)\le\Psi(w)$，这直接给出 $W/\lambda$ 的相应部分。对平方自由 $w$ 剩余的 $g$ 部分恰有等号。若 $w$ 有至少两个不同的重复素因子，$g$ 部分为零。只有一个重复素因子 $\ell$ 时，只有把 $\ell$ 的指数降至 1 或 0 两项，恰好给出 $W(w)$。

对每个实际 $D$ 使用 $\lg(D/d)=\sum_{\ell^r\mid D/d,\ r\ge1}\lg\ell$，得
$$
 \sum_{d\mid D,\ d\le2^t}a(d)(\lg D-\lg d)
 =\sum_{w\mid D}\ \sum_{\substack{\ell^r\mid w,\ r\ge1\\w/\ell^r\le2^t}}
                         a(w/\ell^r)\lg\ell .
$$
令 $\eta(w)=(b(w)-L)_+$。在 $w\le2^t$ 把 (1367) 移到左端，用 $H_0-1-\lg w$ 作左边对数差的下界，余下系数至少 $\lambda a(w)-W(w)-\eta(w)a(w)=\lambda g(w)-\eta(w)a(w)$。在 $2^t<w\le 2^u$ 仍按 (1367)，分别给两种权付款。因此
$$
 \begin{split}
  \lambda\sum_{d\le2^t}g(d)Z_d
  \ \le\ &(u+L)P_t+
         (1+(u+L)/\lambda)\sum_{2^t<w\le2^u}W(w)Z_w\\
   &+\sum_{w\le2^u}\eta(w)a(w)Z_w+
       \sum_{d\le2^t}a(d)
       \sum_{\ell^r>2^u/d}(\lg\ell) Z_{d\ell^r} .
 \end{split}                                                            \tag{1368}
$$
最后一笔仍只用 $\ell\le2^B$。因为 $2^u/d\ge2^B$，它只涉及 $r\ge2$。这就把 (1216) 中对所有重复素因子的花费改为短约数表右端的带 $W$ 和及超过截断的幂，另有 $\eta$ 的小素数费用。上面定义的泛函只有一份，从未对不同 $w$ 另取历史。

## 3. 逐项上界

### 3.1 表和超出的对数

设下列量为相应和或其指定上界：
$$
 \begin{split}
   E&=\sum_d g(d)/\varphi(d),\qquad A_0=\sum_d G(d)/\varphi(d),\\
   T(0)&=\sum_d W(d)/\varphi(d),\qquad
            T(t)=\sum_{d>2^t} W(d)/\varphi(d),\\
   J_B&=\sum_{\ell\le 2^B}\sum_{\ell^r>2^B}
                      \frac{\lg\ell}{\varphi(\ell^r)} .
 \end{split}                                                           \tag{1369}
$$
$E$ 即 (1210) 后的平方自由表在 $8B,0$ 的值所界的量，$T(t)$ 可用 $T(\min(t,256))$。$J_B$ 在 $\ell\le2^{16}$ 用首个 $\ell^r>2^B$ 和几何和，局部值为 $\lg\ell/(\ell^{r-2}(\ell-1)^2)$。余下至多 $(1+1/N)^2(16+1/.693147)/N<.00027,\ N=2^{16}$，按所有整数积分。

在 $\ell\mid R_*$ 令 $u_\ell=g(\ell)/(\ell-1),\ v_\ell=g(\ell)\ell/(\ell-1)^2,\ z_\ell=(1+g(\ell))\lg\ell/(\ell-1)^2$。置
$$
 \begin{split}
  d_L&=\sum_{v\mid R_*}\eta(v)\prod_{\ell\mid v}u_\ell,\\
  e_L&=\sum_{v\mid R_*}\eta(v)
             \left(1.06+\sum_{\ell\mid v}z_\ell/v_\ell\right)
                                  \prod_{\ell\mid v}v_\ell.
 \end{split}                                                           \tag{1370}
$$
则 $\sum\eta(w)a(w)/\varphi(w)\le d_L E+ e_L A_0/\lambda$。按 $(w,R_*)=v$ 分组即可，小素数的正指数质量分别为 $u_\ell,v_\ell$，多付 $\Psi$ 的单个局部贡献是 $z_\ell$。当 $\Psi$ 取大素数时，原来 $\ell$ 处该除的 Euler 因子可以舍掉，新增和按 (1216) 的 $1.06$ 界。所有其余素数保留完整的 $E,A_0$。

$w\le2^u$ 时用 (1314) 的 $Z_w\le M/\varphi(w)$，其中 $M=.95+3.15/K$，$K\ge60$ 时可与 1 取小。这里 $M$ 只是本节标量。

### 3.2 对数权素数幂的长尾

由 (1144) 第二行对两族 $(Cw,C,C)$ 的 GRH，$Q=1+2^{-220}$，$j\ge224$，有
$$
        Z_w\le\frac1{\varphi(w)}
             +\frac{6.02}{jK2^u}(10+3h+\lg w).
$$
事实上 $C^2\varphi(Cw)\ge C^2\varphi(C)\varphi(w)$，主项系数 $Q(.35056+1/(2X))/.3691<.95$，$2.221Q/.3691<6.02$，并有 $64c<2^{10}$，$C^3V/\sqrt X\le1/(K2^u)$。$w\ge2^{H_1}$ 时左边为零。因而 (1368) 末行最后的和中，主项至多
$$
                J_B(E+T(0)/\lambda).
$$
对误差项，固定 $d,\ell$。将 $x=\lg(d\ell^r)\in(u,H_1)$ 上 $(\lg\ell)(10+3h+x)$ 用区间 $[x,x+\lg\ell]$ 上的积分估计。这些区间内部不交，均在 $[u,H_1+B]$。故可用
$$
          (H_1-t)(10+3h+(u+H_1+B)/2)
$$
同时覆盖这一素数的全部次数，并且
$$
    \sum_{d\le2^t}a(d)\le 2^t(.24+1.06/\lambda),\qquad
    \pi(2^B)\le 1.623\cdot 2^B/B .                                     \tag{1371}
$$
第一式中 $g$ 用 (1217)，$W$ 对每颗 $\ell^2\mid d$ 放宽到全部倍数，$G(d)\le g(\ell)$，由 (1216) 的常数得 $\sum_\ell(1+g(\ell))\lg\ell/\ell^2\le1.06$。

第二式在 $B=18$ 直接计得 23000。写 $L_{18}=\sum_{p\le2^{18}}\lfloor 64\lg p\rfloor/64$，$U(k)=2^k(1+.45\cdot2^{-k/4})/.693147$。对 $19\le B\le64$，在 $(2^{k-1},2^k]$ 将 1 放大为 $\lg p/(k-1)$，按 $k$ 求和，由 [DYADIC (121)](DYADIC.md) 第一族 $(1,1,1)$ 的 RH 得
$$
     \pi(2^B)\le23000-L_{18}/18+U(B)/(B-1)+
                         \sum_{k=19}^{B-1}U(k)/(k(k-1)).
$$
程序逐项核验，乘 $B/2^B$ 后最大值向上至 $10^{-12}$ 为 $1.622778431873$。

## 4. 可直接代入的价格

置
$$
 \begin{split}
  Z&= \frac{6.02\cdot1.623}{j B K}
            (H_1-t)(10+3h+(u+H_1+B)/2),\\
  s_0&= M\big(d_LE+T(t)\big)+J_B E+.24 Z,\\
  s_1&= M\big(e_LA_0+(u+L)T(t)\big)+J_B T(0)+1.06 Z .
 \end{split}
$$
由 (1368)–(1371)，在 (1236) 原有的 $A$ 候选以外还可用
$$
        \boxed{\qquad A\ \le\
            P_t+\frac{(u+L)P_t+s_0+s_1/\lambda}{\lambda} .\qquad}       \tag{1372}
$$
这里 $A$ 按实际需要覆盖的 $\sum_{d\le2^u}g(d)Z_d$ 理解。$(P_t,\lambda)$ 来自同一个 $(B,u,K,L)$；没有把一个截断的费用挪到另一个截断。所有额外项按不带符号的上界计价，可把 (1372) 分别用于 $3\mid C$、$3\nmid C$ 和无符号三种情形。对 $j<288$ 仍以 (1315) 前后的原凸组合区分可解零目标与其余目标。$i\ge2$ 部分可独立用 (1365)。

## 5. 如何复算 $A_0,T$

[powerwalk.py](code/powerwalk.py) 用 [EDGEWEIGHT §2](EDGEWEIGHT.md) 的八分之一位长度 $n$ 和 $2^{-120}$ 向上取整的尾和。每个素数的两列形式级数是
$$
    f_\ell(z)=1+\frac{g(\ell)}{\ell-1}\frac{z^n}{1-z^n/\ell},
 \qquad
    b_\ell(z)=\frac{(1+g(\ell))\lg\ell}{\ell(\ell-1)}
                                    \frac{z^{2n}}{1-z^n/\ell}.
$$
$A$ 列取全部 $f_\ell$ 的积，$T$ 列恰好选一颗改用 $b_\ell$，其余仍用 $f_\ell$，因为 $W$ 中是求和。以下的 $A$ 只指这张计算表。$A_0$ 为全长质量，$T(t)$ 取第二列上长度 $\ge8t$ 的尾。小于 256 的奇素数逐个更新为 $(Af_\ell,T f_\ell+A b_\ell)$。

分组从 $\ell\ge256$ 开始。至 $2^{18}$ 同格质量 $a$ 取 $1/(\ell-1)$ 上整之和，$\beta$ 取该格最小素数的倒数，$m_*=n/8$。再往后至 $8B$ 使用 (1210) 第一列的 $a_1(n;8B)$，$\beta=2^{-18},\ m_*=64$。主列的共同上界和第二列的附加项用
$$
 \begin{split}
   f(z)&=1+\frac{a z^n}{1-(\beta+a/2)z^n},\\
   b(z)&=2m_*a\beta\frac{z^{2n}}{1-\beta z^n},\\
             (A,T)&\longmapsto (Af,Tf+Af b).
 \end{split}                                                           \tag{1373}
$$
先对每个格用 $\exp(a z^n/(1-\beta z^n))$ 支配主列，第二列允许选出的素数仍留在主列，另乘 $b$。这是非负上界。在需要累计替换的大素数范围，$\beta,m_*$ 固定，在指数展开的每个坐标和第二列的额外坐标上，给定重数时检验函数是总长度的尾事件，故可用 (1210) 逐坐标替换。最后由 $\exp(x)\preccurlyeq 1+x/(1-x/2)$ 即得 (1373)。这一步仍只用第一族 $(1,1,1)$ 的 RH。**未**把 (1210) 解释为各个内格质量的上界。

整数递推与 INTERVAL §5 相同。形如 $az^{2n}/(1-bz^n)$ 时第一项位移 $2n$，递推项只位移 $n$，负下标仍取 0。计算 $T(t)$ 时只需至 256 个整位，$t>256$ 用末项。其它有理数按以下约定。

* $\lg p,\ \lg v$ 以 $\lceil64\lg p\rceil/64$ 或 $\lceil64\lg v\rceil/64$ 上界，代码在 $v=1$ 也可多付 $1/64$。(1371) 的 $L_{18}$ 例外，取下端。(1369) 的 $J_B$ 各素数向上至 $10^{-15}$ 后相加。$d_L,e_L$ 在所有 1024 个 $v$ 上求和。
* $2^{-k/4}$ 用二进整数根上整，见 [CAPACITY §1.3](CAPACITY.md)。各表再上整至 $2^{-120}$，$s_0,s_1$ 及 $Z$ 的各笔也上整。$\lambda$ 是 $1/120$ 的整数倍，程序以其分子作正分母。
* $P_t$ 只在首项中使用 $t=u-B$，从 [LIFTCREDIT (1332)](LIFTCREDIT.md) 扣除的只含落在这个区间内的整组。没有用 (1372) 给过长项再扣减。

## 6. 对照

~~~sh
python3 -I -B -S code/powerwalk.py | cmp - code/receipts/powerwalk.txt
python3 -I -B -S code/walkcheck.py | cmp - code/receipts/walkcheck.txt
python3 -I -B -S code/rewalk.py | cmp - code/receipts/rewalk.txt
~~~

[walkcheck.py](code/walkcheck.py) 用独立的整数可加权核 (1367)、(1368) 的未取平均版本。979 个样本，185146 个约数项，其中 29412 个有非零越界项。对所有 65536 个小于 $2^{17}$ 的奇整数按实际重数核 $A_0$ 及 18 个尾，另以有理数对照 1758 组参数的 8790 项代入和 762 个素幂区间积分。这里的区间检验也含底数为合数的例子，因为积分只用间距恒定。

[rewalk.py](code/rewalk.py) 复用 JOINTCUT §4 的取值，原列为 (1360) 后的价格，新列同时取 (1365) 与 (1372)。$j=236,\ 2^6<C\le2^{6.25},\ B=22$ 的有符号列从 $.795529$ 降至 $.488681$；$j=320,\ 2^8<C\le2^{8.25},\ B=22$ 从 $.174488$ 降至 $.023452$，均向上至 $10^{-6}$。不限制 top 的部分仅受 (1365) 影响。以上是条带内的归一化分裂和，没有直接减在 (336) 的余量上。
