# 同阶配对的两个临界增长率

## 1. 原 (12) 的零型可分开检验人数和重合（P-GRH-109 续 · PROVED）

本篇 §§1–4 不需要 GRH。沿用 [DIRECTIONCOUNT §§1–2](DIRECTIONCOUNT.md) 的全部零型记号与原始历史，候选表有限，$0\le v_p\le1$，不要求各个共同阶间的方向独立。这里只上界 (1106)，不改变原 schedule C 和任何门槛。以下 $\log$ 为自然对数，$q$ 是奇素数，$D=r q^i$ 为奇数，$i\ge1,\ q=P^+(D)$。记
$$
 \begin{split}
 t&=\log D,\qquad n_c(t)=\log t+\log\log t+c,\\
 B_{\rho,c}(D)&=\exp\sqrt{\rho\,t\, n_c(t)_+},\\
 c_-&=-2-\log16,\qquad M(D)=B_{1,c_-}(D),\\
 \rho_\alpha&=(1+\alpha)/2,\qquad
 c_\alpha=-2-\log(4/\rho_\alpha),\qquad 0\le\alpha\le1,\\
 R(D,\ell)&=\max_{0\le\alpha\le1}
      B_{\rho_\alpha,c_\alpha}(D)(1+\ell)^{-\alpha/2}.
 \end{split}                                                               \tag{1116}
$$
连续函数在闭区间上取最大值。一颗素因子上可以用一套参数，另一颗上用另一套，同一个 $\ell$ 对不同 $D$ 也可不同。$R$ 还可用一元求导，见 §4。令
$$
 \begin{split}
    X_0&=4\exp(2^{30}),\qquad x=\log q,\\
    \theta_q&=
       \begin{cases}
       1/2-4(\log a_0)/a_0,& x\ge X_0,\quad a_0=\log(x/4),\\
       .49,&x<X_0 .
       \end{cases}
 \end{split}
$$
有 $.49\le \theta_q<1/2$。**检验**如下。给定实数 $X\ge X_0$，只在 $D>\exp(X^4)$ 取正份额。只查同一 $D$ 内的素数对：
$$
      N_D\le M(D),\qquad
      U_D(\ell)=C_D(\ell)-N_D^2/(\ell+1)
           \le 3 R(D,\ell)^2
        \quad (\ell\mid r,\ \ell>q^{\theta_q},\ \ell\ {\rm prime}).          \tag{1117}
$$
则
$$
                \boxed{\displaystyle \mathcal Z(v)\le X^{-8}.}             \tag{1118}
$$
例如 $U_D(\ell)\le B_{1/2,-2-\log8}(D)^2$ 已经足够；允许方向内的异素数对数随人数平方的均匀基准一起增长。未对任何复合 $d$ 提出方向条件。$N_D$ 的指数主项是 $\sqrt{t\log t}$，仅用 (G2) 而无方向时是 $\sqrt{t\log t/2}$。(1117) 还没有在无穷多个真实 $D$ 上得到验证。

### 1.1 精确常数的含义

设 $\mathcal D_q^-$ 为所有奇数 $d$ 中的 1 以及 $1<P^+(d)\le q^{\theta_q}$ 者，$\mathcal D_q^+$ 为 $q^{\theta_q}<P^+(d)<q$ 者。对列 $f_D$ 及数组 $V_{D,\ell}$ 定义
$$
 \begin{split}
 \mathcal K_-(f)&=\sum_{q,\ d\in\mathcal D_q^-}\kappa_q J(d)
       \left(\sum_{D:\ q_D=q,\ d\mid r} z_D f_D\right)^2,\\
 \mathcal K_+(V)&=\sum_{q,\ d\in\mathcal D_q^+}\kappa_q J(d)
       \left(\sum_{D:\ q_D=q,\ d\mid r} z_D V_{D,P^+(d)}\right)^2 .
 \end{split}                                                               \tag{1119}
$$
$J=\mu*(d/I(d))$，$z_D=I(r)/D$，均如 (1104) 前。用 $[X]$ 表示令 $D\le \exp(X^4)$ 的项为零。则
$$
 \max\big\{\mathcal K_-(M[X]),\ \mathcal K_+(R[X])\big\}
                   \le e^{-X^3/8}+X^{-10}.                                 \tag{1120}
$$
去掉 $[X]$ 后全和也有限，因为剩下有限多个 $D$，开方后可用三角不等式。反向，对每个固定 $\alpha\in[0,1]$，
$$
 \begin{array}{rlll}
   c>c_- &\Longrightarrow&
        \mathcal K_-(\lfloor B_{1,c}\rfloor)=\infty,\\
   c>c_\alpha&\Longrightarrow&
        \mathcal K_+\big(\lfloor B_{\rho_\alpha,c}\rfloor
                                      (1+\ell)^{-\alpha/2}\big)=\infty .
 \end{array}                                                               \tag{1121}
$$
因此两类正核在所给函数族上的分界包含等号。特别取 $w(1)=1,\ w(d)=1/(P^+(d)+1)$ 如 (1113)。因为 $c_-<c_1$，$\mathcal K_w(B_{1,c})$ 的临界常数为 $c_-$。对 $0\le\alpha<1$，$w(d)=(P^+(d)+1)^{-\alpha}$（$d=1$ 仍取 1）时，$\mathcal K_w(B_{\rho_\alpha,c})$ 的临界常数为 $c_\alpha$，这是由于 $\rho_\alpha<1$ 时 $B_{\rho_\alpha,c}\le M$ 对充分大的 $D$ 成立。可明确取 $\log t\ge(1+|c|+|c_-|)/(1-\rho_\alpha)$。这包括 (G3) 的 $\alpha=0$ 端点。这里没有说明 (1117) 是必要的，(1121) 涉及抽象价格，并未找出真实素数上的反例。

由 (1120) 到 (1118)，在负号列用 (1105) 的 $C_D(d)\le N_D^2$。正号列令 $\ell=P^+(d)$，则
$$
 C_D(d)\le C_D(\ell)\le 3R(D,\ell)^2+M(D)^2/(\ell+1)\le4R(D,\ell)^2
$$
因为 $\alpha=1$ 是 (1116) 的可选值。对 (1106) 的方向列在每个 $(q,d)$ 先对 $D$ 取三角，如 (1113)，所得上界为 $\mathcal K_-(M[X])+4\mathcal K_+(R[X])\le X^{-8}$。这两个部分在不同格上，无交叉项。

## 2. 上界

### 2.1 按共同因子上的最大素数分组

先设 $x=\log q\ge X_0$。负号只用一组，取 $y=x\theta_q$。正号先固定 $\alpha$，把 $\log P^+(d)$ 向上取整后与 $x$ 取最小值，记为 $y$，至多 $x+1$ 组。正号一组中代入 $V=B_{\rho_\alpha,c_\alpha}(1+\ell)^{-\alpha/2}$，两端的 $(1+\ell)$ 合计可付上界 $e^{1-\alpha y}$。统一用

|组|$h$|$m$|$\rho$|$v$|$c$|
|---|---:|---:|---:|---:|---:|
|负|1|4|1|$x$|$c_-$|
|正|2|2|$\rho_\alpha$|$(x+\alpha y)/\rho_\alpha$|$c_\alpha$|

这里 $c=-2-\log(m^2/\rho)$，$v\in[x,2x]$，负号取 $\alpha=0$ 仅在含 $\alpha y$ 的式中使用。置
$$
       a=\log(\rho v/m)\ge 2^{30},\qquad
       s=a/v,\qquad t_0=\rho v^2/(2a).
$$
正号时 $2y\le v$ 且 $x/v\le .8$，后者由 $y\ge .49x$ 和 $(1+\alpha)/(2(1+.49\alpha))\le1/1.49$。对任意 $t>1$，
$$
    2\sqrt{\rho\,t\, n_c(t)_+}-2st
        \le \rho v(1-1/a-4/a^2)=:L.                                      \tag{1122}
$$
这是 [GROWTH (G8)](../n-tail-20261213/GROWTH.md) 的支撑线在两种缩放下的版本。事实上
$$
 n_c(t_0)=2a-2+\log(1-(\log a-\log(m^2/(2\rho)))/(2a)).
$$
$\log a-\log(m^2/(2\rho))\ge 27\log2>16$。$t\le t_0$ 时用 $n_c(t)_+\le n_c(t_0)$ 及平方配方，上界为 $\rho n_c(t_0)/(2s)\le L$。$t\ge t_0$ 时写 $g(t)=t n_c(t)$，$b=1+1/\log t$，$g'=n_c+b,\ t g''\le b$，故 $2gg''<(g')^2$。在 $t_0$ 有 $n=n_c(t_0)\ge a,\ b\le1+1/a$，于是
$$
     n/2+b+b^2/(2n)\le a-4/a+2/a<a=2s^2 t_0/\rho .
$$
因此根式项的导数已经小于 $2s$，以后仍小于它。

对本组取出 $e^L (DD')^s$，放宽到 $P^+(d)\le e^y$ 的全部 $d\mid(r,r')$（含 1）。当 $\ell\le e^y$ 时，用 $\sum_{i=0}^k J(\ell^i)=\ell^k/I(\ell^k)$。当 $\ell>e^y$ 时只留本地指数 0。于是组价至多
$$
   \frac{\kappa_q}{(q^{1-s}-1)^2}
            \exp(L+1-\alpha y)\,P,\qquad
   \log P\le 2\!\!\!\sum_{\substack{\ell<q\\\log\ell\le y}}\ell^{-1+2s}
             +4\sum_{\ell<q}\ell^{-1+s}+72 .                               \tag{1123}
$$
素数和只取奇素数。第一类局部上界是 (G5)–(G6) 将参数换成 $2s$。第二类局部为 $(1+\gamma_\ell b_\ell/(1-b_\ell))^2$，其中 $b_\ell=\ell^{-1+s}$，对数至多 $4b_\ell+8b_\ell^2$。两类余项合计仍可用 $36\sum_{n\ge2}n^{-3/2}\le72$，因 $s<1/8$。top 各自取全部正次幂。

### 2.2 两个主项不能同时取到最大值

现在证明
$$
                  \log P\le \rho v(1/a+3/a^2).                              \tag{1124}
$$
只用 [GROWTH §2](../n-tail-20261213/GROWTH.md) 已自证的 $|\sum_{3\le\ell\le e^z}\log(\ell)/\ell-z|\le6$（$z\ge1$），从而奇素数倒数和至 $e^z$ 不超过 $\log z+12$。把 (1123) 的系数为 $m$ 的和延到 $\exp(v/h)$，其指数为 $-1+hs$。由该节分部求和，取 $b=a$、上端 $v/h$，因 $e^a/(v/h)\le1$、下端权 $<2$，有
$$
   m\sum_{3\le\ell\le\exp(v/h)}\ell^{-1+hs}
       \le m\big(40+ e^{a/2}\log(v/h)\big)
                  +\frac{\rho v}{a}(1+2/a).
$$
另一个和，负号时 $2sy=a-8\log a$，正号时 $sx\le .8a$，所以含系数至多 $4(\log v+12)(e^a/a^8+e^{.8a})$。与 72 及前式的第一项相加至多 $\rho v/a^2$。可用 $\log v\le a+2,\ e^{a/5}\ge (a/5)^{16}/16!\ge a^{10}$ 和 $\rho v=m e^a$ 直接核对。这说明即使在接近半次幂处分组，也只须一个主系数。

由 (1122)–(1124)，$\rho v=x+\alpha y$，且 $\kappa_q/(q^{1-s}-1)^2\le4q^{-2}e^{2a}$，故固定参数的一组至多
$$
    4e\,q^{-1}\exp(2a-\rho v/a^2)\le 1/(q x^{40}) .                        \tag{1125}
$$
后一步用 $\rho v/a^2\ge100a$ 及 $\log x\le a+2$。正号还须对每端逐 $D,\ell$ 取最大值。用网格 $\alpha=k/\lceil x\rceil$，$0\le k\le\lceil x\rceil$。任意 $\alpha$ 向上移到网点时，$B_{\rho_\alpha,c_\alpha}$ 不减，而 $(1+\ell)^{-\alpha/2}$ 下降至多因子 $e^{1/2}$，因为 $\ell<q$。故逐项最大值不超过整张网格求和再乘 $e^{1/2}$。在每一组用平方根的三角不等式，各组再加平方价。总价至多
$$
    e(x+1)(x+2)^2/(q x^{40})\le 1/(q x^{12})
$$
（负号亦然）。$q>e^X$ 计全部整数，用首项加积分得 $\le X^{-10}$。

### 2.3 top 较小的部分

$q\le e^X$，两列均可去掉方向限制、各自用 $B_{1,c_1}$，其中 $c_1=-2-\log4$。当 $t>X^4$，$n_{c_1}(t)\le2\log t$，从而 $2\sqrt{t n_{c_1}(t)_+}/t\le1/(4X)$。因此
$$
                B_{1,c_1}(D)^2\le D^{1/(2X)} e^{-X^3/4}.
$$
在 (G5) 取 $1/(2X)$，按 (G4) 的小 top 估计 $\log P\le100X^2$，含 $\kappa_q$ 的 top 因子小于 2，合计 $2\exp(X+100X^2-X^3/4)<e^{-X^3/8}$。这证明 (1120)。

## 3. 两个临界点的反向界

沿用 (G10) 的倾斜方法，改动有两处。负号只用 $d=1$，所以须对低位加权和**整体平方**。正号只用同阶项，但要把不含大素因子的 $d$ 全部扣掉。令 $\eta=\min(1,c-c_{\rm crit})>0$，只需取 $c=c_{\rm crit}+\eta$。负号 $c_{\rm crit}=c_-$，正号取 $c_\alpha$，并仍用 §2 的 $h,\rho$。置
$$
 \begin{split}
 P_0&=\rho h^2/2,\qquad b=2/h,\qquad
     a=\log(P_0 x/2),\qquad s=a/x,\qquad t_0=P_0 x^2/a,\\
     a&\ge\max(2^{30},(128/\eta)^2),\qquad x=\log q .
 \end{split}
$$
此节 $s$ 为低位乘积的倾斜参数。$1/2\le P_0\le2$，$e^a\le x\le4e^a$。令 $r$ 遍历 $(e^{x/2},q)$ 中素数的无平方因子乘积，
$$
 \mathcal L=\sum_{r>1}\frac{2^{\omega(r)}}r
     \exp\!\left(h\sqrt{\rho (x+\log r)n_c(x+\log r)_+}\right).
$$
两种核在该 $q$ 的下界分别为
$$
             \frac{\mathcal L^2}{4q^2},\qquad
             \frac{\mathcal L}{16 q^{2+\alpha}}.                            \tag{1126}
$$
负号取 $D=rq$，用 $d=1$ 项和 $\lfloor z\rfloor\ge z/2$ 对 $z\ge1$。正号也取 $D=rq$，只留 $D'=D$。对 $d\mid r,\ d>1$ 都有 $P^+(d)>q^{\theta_q}$，权至少 $q^{-\alpha}/2$。由 $\sum_{d\mid r,\ d>1} J(d)=g(r)-1\ge g(r)/2$，而 $z_D^2g(r)=2^{\omega(r)}/(r q^2)$，再用取整下界即得第二式。

独立选择各个 $\ell\in(e^{x/2},q)$，赔率 $2\ell^{-1+s}$，归一化因子 $Z=\prod(1+2\ell^{-1+s})$，令 $T=\log r$。则
$$
 \log Z\ge \frac{P_0 x}{a}(1-1/a),\quad
 |\mathbf E T-t_0(1-e^{-a/2})|\le40x,\quad
 \operatorname{Var} T\le2x t_0 .
$$
对均值，用 (GROWTH §2) 的 $e^{s v}$ 分部求和，乘 2 后误差至多 $24 e^a$，将赔率换成概率损失 $\le4x\sum_{n\ge2}n^{-3/2}\le8x$。方差用单颗 $\log\ell\le x$。对 $\log Z$，因 $\log(1+2z)\ge2z-2z^2$，可直接用 $\sum2\ell^{-1+s}\ge\sum2\ell^{-1+s}\log\ell/x$，得到 $\log Z\ge P_0 x(1-e^{-a/2})/a-28$。上述常数范围使得均值距 $t_0$ 不超过 $t_0/(3a)$，二阶矩给 $|T-t_0|\le t_0/a$ 的概率至少 $1-18a^3/x>1/2$，此时自动 $r>1$。

记 $t=x+T,\ \lambda=t/t_0$。在此事件中 $|\lambda-1|\le2/a$。由 $\log t=2a-\log a+\log(4/P_0)+\log\lambda$，$\log(4/P_0)+\log 2+c_{\rm crit}=-2$，故
$$
 \frac{n_c(t)}{2a}
   \ge 1-\frac1a+\frac{\eta}{2a}-\frac{2\log a}{a^2}=u,\qquad
 1-2/a\le u\le1 .
$$
这里 $\log\lambda\ge-4/a$，且 $\log\log t\ge\log(2a)-2\log a/a$。于是
$$
 h\sqrt{\rho t n_c(t)}-st
     \ge P_0 x(2\sqrt{\lambda u}-\lambda)
     \ge P_0 x (u-16/a^2).
$$
将和还原为 $Z$ 乘期望，指数中只须扣 $sT\le st$。由 $2\log a+17\le 4\sqrt a\le\eta a/4$ 得
$$
                   \mathcal L\ge\tfrac12
                \exp(P_0 x(1+\eta/(4a))).
$$
负号 $bP_0=1$，正号 $bP_0=1+\alpha$。所以 (1126) 在两种情形都至少是 $\exp(\eta x/(4a))/(32q)$。所有达到所写下限的奇素数的倒数和发散，见 [GROWTH §4](../n-tail-20261213/GROWTH.md) 末段的有限 Euler 乘积证明。这证明 (1121)。

## 4. 可检验形式及与 (336) 的关系

当 $t>X^4$，$N=\log t+\log\log t-2-\log4$ 有 $N>\log2$。取 $u\in[1/2,1]$，置 $g(u)=\sqrt{t u (N+\log u)}$，$L=\log(1+\ell)$。则
$$
 \log R(D,\ell)=\max_u \{g(u)-(u-1/2)L\},\qquad
 g'(u)=\frac{\sqrt t(N+\log u+1)}{2\sqrt{u(N+\log u)}}.
$$
$g'$ 严格递减，因为 $g''(u)=-\sqrt t((N+\log u)^2+1)/(4u^{3/2}(N+\log u)^{3/2})<0$。当 $L\ge g'(1/2)$ 用 $1/2$，当 $L\le g'(1)$ 用 1，其余只解一个单调方程 $g'=L$。只取其中一个试值也给 (1117) 的充分条件。这样可以直接按大素因子大小改变允许的重合量，不需要知道每个 $d\mid r$ 上的方向。

(1117) 可以从 [REPORT §3.2](REPORT.md) 的零型中先切出一份，在同一真实历史中令剩余零型标志减去此有理份额，非零型不动。由 (1118)，只须把所选 $t_c$ 降低 $X^{-4}$，即在 (336) 左端另计这一范数。任何子面板保持 (1106) 的单调性，故不能因子面板的 $U_D(\ell)$ 有增大而要求重验中心化条件。此处对每个 $c,n$ 在该截断内联合检验 (1117)，无任何额外 GRH 使用。所得推论若接入 (N)，所用 GRH 为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

具体使用点与所取 (336) 的原证明完全相同，基础部分用 [REPORT §4.1](REPORT.md) 的两族 $(Cd,C,C),(m,u,w),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,w],u,w),(\ell d,\ell,1),(u,u,1)$ 及交换两根指数，另用第一族 $(1,1,1)$，可选删除照原文。这种切分比只用 (380) 收人数的主系数大，但要求额外的素因子方向上界，起点仍极远。不能从 (1121) 得出对原 (12) 或真实 $3,5$ 的不可行性。

## 5. 重放

在本目录运行

~~~sh
python3 -I -B -S code/primemean.py | cmp - code/receipts/primemean.txt
~~~

用 $a=2^{30},2^{31},10^{12},10^{18}$ 的有理下界及上界核查常数余量，$0\le\alpha\le1$ 每 .001 取一点，核对两类归一化。对所有不超过 251 的奇素数、两个局部权，直接检验 (1123) 局部上界和有限次幂展开，共 5724 项。对 11 个 top 枚举两个核的 37184 个有序对，比对先按 $d$ 再平方、先按双阶再取 $d$ 的两种次序。对五组小素数、660 个子集用有理赔率核倾斜还原、矩和 (1126) 的正号对角下界。没有枚举巨大 $q$，从 $X_0$ 起的有效性只用 §2–3 的证明。
