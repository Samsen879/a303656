# 在小乘子里筛去额外的合数

## 1. 把两个端点的素数条件分别提前（P-GRH-98 续，PROVED）

§1 不用 GRH。以 [PAIREDSIFT (365)–(368)](PAIREDSIFT.md) 为起点，上界 [RADIALCOUNT (3361)](RADIALCOUNT.md) 的各次正权。取 $97<q\le Q,\ R=15015,\ R_0=105$，
$$
             \mathcal L=(17,19,23,29,31),\qquad
             g_\ell=\frac{\ell-1}{\ell-2}\quad(\ell\in\mathcal L).
$$
先写 $M=e q f$。这一次强制 $2M+1$ 也避开 $\mathcal L$ 的素数倍数。将 $f=v w$ 按所有素因子是否至多 97 分为小、大两部分，$a=e q w$。给 $r=R,R_0$ 记
$$
 Y_r(a,v)=\frac{I_{a,r}(v)}v\mathcal M_{s,r}(a v),\quad
 I_{a,r}(v)=\prod_{\ell\mid v,\,\ell\nmid(a,r)} I(\ell).
$$
$\mathcal M_{s,r}$ 是 (365) 前的符号条件与 $(2av+1,r)=1$。其中 $Y_R\le Y_{R_0}$。所有求和中 $v$ 只取奇数，允许 1。取 $b_\ell=\lceil8\lg\ell\rceil$，$L(v)=\sum v_\ell(v)b_\ell,\ 0\le i\le N=320$。对 $d$ 与 $r$ 互素、$x$ 为模 $d$ 单位，定义
$$
 U_{r,d}(i,a;x)=\sum_{\substack{P^+(v)\le97,\ L(v)\ge i\\xv\equiv1\bmod d}}
                  Y_r(a,v),\qquad
 T_i(a)=\sum_{P^+(v)\le97,\ L(v)\ge i}Y_R(a,v).                      \tag{3367}
$$
第一函数只须 $a\bmod r$，第二个只须 $a\bmod R$。取下列任意有证据的非负单侧近似
$$
 \begin{split}
 m_\ell(i,a)&\le\min_x U_{R,\ell}(i,a;x),\\
 B_{\ell t}(i,a)&\ge\max_x U_{R_0,\ell t}(i,a;x)\qquad(\ell<t).
 \end{split}
$$
$x$ 各自取遍相应单位，$B$ 按 $a\bmod R_0$ 读。令 $\mathscr S$ 是空集、各单元素和 $\mathcal L$ 各前段组成的族。定义
$$
 \begin{split}
  \Delta_i(a)&=\max_{\substack{i\le k\le N\\ A\in\mathscr S}}
       \left(\sum_{\ell\in A}m_\ell(k,a)
             -\sum_{\ell<t\text{ in } A} B_{\ell t}(k,a)\right),\\
  G(e)&=\prod_{\ell\mid e,\,\ell\in\mathcal L}g_\ell .
 \end{split}                                                        \tag{3368}
$$
那么对每个 $e,w$ 与上面的 $a=e q w$ 有
$$
 0\le \sum_{\substack{P^+(v)\le97,\,L(v)\ge i\\
                 (2av+1,\,\prod_{\ell\in\mathcal L}\ell)=1}}
                        Y_R(a,v)
       \le G(e)\big(T_i(a)-\Delta_i(a)\big).                         \tag{3369}
$$

**证明。** 任给每个 $\ell$ 一个禁止的非零类 $x_\ell^{-1}$。固定 $k,A$，总质量中落入至少一个所列类者，至少为各单项减去所有两两交的和。确实一项命中 $b$ 类时 $b-\binom b2\le\mathbf1_{b>0}$。两类交用 CRT 再放宽至 $R_0$，得 (3368) 中括号。因 $\{L(v)\ge k\}\subseteq\{L(v)\ge i\}$，可取最大，故避开所有指定类的质量至多 $T_i-\Delta_i$。这也证明 $\Delta_i\le T_i$。没有要求扣款和补款的最坏余类同时达到。

对 $\ell\nmid e$，取 $x_\ell=-2a$，因 $q,w$ 都避开 $\ell$，此时禁止类正好对应 $2av+1\equiv0\bmod\ell$。若 $\ell\mid e$，原筛在这一处什么都不筛，不能直接扣 $m_\ell$。给该处从所有单位中等权独立选一个人工禁止类。每个 $v$ 的通过比例在 $\ell\mid v$ 时为 1，其余时为 $1/g_\ell$。对所有这些人工类的有限直积取平均，原本通过的 $v$ 至少留下 $1/G(e)$，证明 (3369)。这里没有使用素数均匀分布假设。

**嵌入。** 在 (365) 的真实端点上，$I(eqf/q^{v_q(M)})\le I(e)I_{a,R}(v)I(w)$。大乘子的放宽和长度阈值同 (367)。故 (3361) 可将 (365) 的小乘子尾和与共同约数的质量分别按
$$
      \boxed{\quad T_i\ \mapsto\ T_i-\Delta_i
          \quad\text{于加入 97 后、加入 101 以前},\qquad
         W(e)\ \mapsto\ G(e)^2 W(e) .\quad}                           \tag{3370}
$$
这里 $G(e)$ **不在**大乘子递推内另乘。两端各付一次，先分别放宽再平方，两端的人工类无须相同。虽然 $T_i-\Delta_i$ 不要求对 $i$ 单调，大素数组内放大步长是在 (3369) 以前对真实正项做的，之后只用固定新格的非负上界。对额外素数在 $e$ 中的任意正幂只付同一个 $g_\ell^2$，并照 (3363) 只分一次次数。

## 2. 正权范围（P-GRH-116 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

继承 [RADIALCOUNT §2](RADIALCOUNT.md)，在 $2^{24}$ 以上至 $2^{64}$ 的素数分组以 (370) 使用第一族 $(1,1,1)$ 的 Riemann zeta 零点假设。除此以外 (3370) 的首次应用没有新的零点调用。设 $Q$ 为相应表端点。用 (3370) 计到次数 16，16 代表更高次数一并计入；也能在同一格把 11–16 次相加，再与旧表原来 11 次一格取小。记这些上界为 $\widetilde w^{[j]}$。合并前的正次数可任取，筛法不依赖端点真实方向。

在每个 $\ell\le251$ 更新 (368) 的正增量时，若 $\ell\in\mathcal L$，先上整到 $2^{-44}$ 格，再乘 $(\ell-1)^2/(\ell-2)^2$ 向上取整；所有次数，包括合并格，都这样做。增量按 (3363) 分给两层，大素数组按 (3364) 递推。对 (3361) 仍是上界，因为 (3369) 已经在每一对 $w,w'$ 实际可用的阈值分别成立，$c_j(e)$ 非负，$q$ 分组与 $\mathcal M_s$ 不变。

## 3. 第一段的舍入和短表（P-GRH-84 续，FINITE COMPUTATION）

[radialextra.cpp](code/radialextra.cpp) 以 $j\bmod rd$ 表示 $(a\bmod r,x\bmod d)$。初值只在 $i=0,\ j\equiv1\bmod d$ 且 $\mathcal M_{s,r}(j)=1$ 时非零，单位是 $D_0=2^{28}$ 个整数格。加入奇素数 $p\le97$ 时，$p\mid d$ 则跳过，因为 $xv\equiv1\bmod d$ 已经不允许 $p\mid v$。其余情形令 $T^{\rm old}$ 为此前的列，
$$
 H_i(j)=\big(T^{\rm old}_{(i-b_p)_+}(p j)+H_{(i-b_p)_+}(p j)\big)/p,
 \qquad T^{\rm new}_i(j)=T^{\rm old}_i(j)+I_{j,r}(p)H_i(j).
$$
和 (368) 一样，$i=0$ 的不动点迭代先作。下界从 0 开始，全部除法向下；上界从 $\lceil\max_j T^{\rm old}_0(j)/(p-1)\rceil$ 开始，全部除法向上。各 25 轮，单侧性在每轮都成立。正下标时循环数组保存 $T^{\rm old}_i+H_i$，避免把局部的 $I$ 重复乘入。整数存放为 32 位无符号，每一乘加先提升到 64 位，缩回时以检查或上式中分母 $p\ge3$ 保证范围。末端分别按单位取最小、最大，照 (3368) 先在每格求最大折扣，再从高至低取最大，所读的 $R_0$ 格是 $a\bmod R_0$。转入 (3370) 时，$T_i$ 在 $2^{-44}$ 网格上，扣款正好左移 16 位，逐格核对不出现负数。

短表在 $R=105,R_0=15,\ \mathcal L=(11,13,17)$ 使用分界素数 23，$N=48,\ u_0=4,\ J=12$。先到 23 后扣款，$q$ 仍从 101 起。这里的比较只要求 $P^+(v)\le23$。独立程序 [radialcert.cpp](code/radialcert.cpp) 以显式的 $(a,x)$ 编号，对各 $p$ 直接求 $p^h\le4S_0,\ S_0=2^{54}$ 的所有幂项，分子是旧表乘 3 或 4，分母是 $3p^h$，每个只在此处下整一次。若 $w$ 是枚举的最大 $p^h$，则 $3w(p-1)\ge8 S_0$。按旧真值不超过 16，尾部以格计至多 $16 S_0(4/3)/(w(p-1))\le8$，旧值界来自 $\prod_{3\le p\le23}(1+4/(3(p-1)))<16$。下整不超过 35 次，旧误差至多放大 $5/3$，所以从 0 起，每步 $E\gets 2E+80$ 控制到真值的格数。另在有限状态图上闭合“仍能乘到合法初值”的集合，对不可达的格直接用零。按各自的 $x$ 聚合以后，逐格要求生产表的单项下界不超过独立下端点，交项上界不小于独立上端点。共 52920 格通过，其中 01 的一些格无任何正质量。

[radialfilter.py](code/radialfilter.py) 另核对 15435 个 $\Delta$、1088 个单位平均以及 135602 个端点与约数的组合。直接和取 $1\le u<8192$ 的奇数及附加长乘积，$q=101$ 至 137 的素数，$q>P^+(u)$，分别 $M=q u,q^2u\ge4096$，按 $\mathcal M_{s,105}$ 和三颗额外素数直接筛 $2M+1$。对短 $u$ 取全部 $e>1$，长 $u$ 只取 $e=u$。八种 $(e,11\cdot13\cdot17)$ 均出现，所有三列 17 行都有正的直接下界且不超过相应上界。生产表的三份短输入另由未启用扩展的原程序重算，与 (3363) 的输入逐字一致。

从这里重放，先按 RADIALCOUNT §3 备好前表，再执行
~~~sh
set -euo pipefail
for s in 1 2 3; do
  bash code/radialextra.sh "$s"
  bash code/radialfilter.sh "$s"
done
bash code/radialcert.sh
python3 -I -B -S code/radialfilter.py check | cmp - code/receipts/radialfilter_check.txt
~~~
