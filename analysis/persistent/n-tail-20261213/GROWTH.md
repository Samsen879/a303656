# 每个共同阶上可以承担多大的总重数

## 1. 临界量与 T 的入口

本篇**回到原 schedule C、原 $1/H$ 和 (9)**。$\log$ 始终表示自然对数。$D=[h,g]=r q^a>1$ 取奇数，$q=P^+(D)$，$a\ge1$，$r\in\mathcal R_q$，即奇且所有素因子小于 $q$，含 1。$I,\kappa$ 按 TARGET.md，因而 $I(\ell)=2$ 对 $\ell>31$ 成立。写
$$
 A_D(V)=\sum_{\substack{p\in V\\D_p=D}}\frac{D}{H_p},\qquad
 \mathcal E(C)=\sum_q\kappa_q\sum_{r,u\in\mathcal R_q}
  \frac{I([r,u])}{[r,u]}
 \left(\sum_{j\ge1}\frac{C_{rq^j}}{q^j}\right)
 \left(\sum_{j\ge1}\frac{C_{uq^j}}{q^j}\right).                 \tag{G2}
$$
除 $I,\kappa$ 以外与 EXCESS.md §1 相同。由该节证明，$\mathcal E$ 在非负序列上单调，是线性映射后向量的平方范数，(9) 的归一化费用 $B_V\le\mathcal E(A(V))$，而在等阶子阵 $h=g$ 上等号。半正定证明在原 schedule 依旧成立，因为对奇素数 $\ell$ 有 $\ell/I(\ell)>1$。交叉项也逐项被大核的对应交叉项控制。这些比较对对角也成立，已经包括两方向。

令 $t=\log D>1$，定义
$$
 F_c(D)=\exp\sqrt{\tfrac12 t(\log t+\log\log t+c)_+},\qquad
 c_*=-2-3\log 2 .                                               \tag{G3}
$$

**P-NTAIL-33 · PROVED（候选）**　$\mathcal E(F_c)<\infty$ 对 $c\le c_*$ 成立，含等号。设 $X_0=2\exp(2^{30})$，$X\ge X_0$，有显式模数
$$
 \mathcal E\left(F_{c_*}\mathbf1_{D>\exp(X^4)}\right)
   \le e^{-X^3/8}+\frac{100}{X^4}.                              \tag{G4}
$$
若 $B_{\rm near}$ 是前段的真实 (9) 费用，$E_{\rm near}$ 是其 (G2) 费用，那么前后合并的 (9) 上界为 $B_{\rm near}+2\sqrt{E_{\rm near}E_{\rm far}}+E_{\rm far}$，只需 $E_{\rm far}$ 控制后段 (G2)。故在假设 $A_D\le F_{c_*}(D)$ 下，(G4) 的用途也包括交叉项。这个阈值只用于确定最坏逐阶增长率，不建议计算到它。

**P-NTAIL-34 · NEGATIVE STRUCTURAL**　对 $c>c_*$，即便只在 $D$ 无平方因子、$h=g=D$ 的格子放入 $\lfloor F_c(D)\rfloor$ 个形式成员，(9) 的归一化和也无界。允许略去任意有限前缀。这里模型只问每格总重数上界能否保证 (9) 收敛，不要求这些整数重数来自素数。该定理不反驳真实 T，也不同于按余因子光滑性计数的 R03 临界常数。

因此仅就**所有格子共用一个逐阶上限**而言，(G3) 的常数精确。特别是只保留主项 $\exp(c_1\sqrt{\log D\log\log D})$ 时临界正系数是 $1/\sqrt2$，等号收敛。下文 §6 另给可以直接在 $10^7$ 起用的算术输入，避免把收敛误作通过 $0.044$。

## 2. 倾斜的精确 Euler 乘积（P-NTAIL-33 证明）

给定 $0<s\le1/4$，本轮令 $C_D=D^{s/2}$。按每个低位素数 $\ell<q$ 设 $a_\ell=\ell^{-1+s},\ b_\ell=\ell^{-1+s/2}$。在 $r,u$ 上同提取最小指数，再从一边取非空剩余，得到
$$
 P(q,s)=\prod_{3\le\ell<q}
 \left[1+I(\ell)\left(\frac{1+2b_\ell/(1-b_\ell)}{1-a_\ell}-1\right)\right],\qquad
 \mathcal E_q(C)=\frac{\kappa_q P(q,s)}{(q^{1-s/2}-1)^2} .         \tag{G5}
$$
下标 $q$ 表示只取该 top。乘积只过素数。$b_\ell\le a_\ell<1/2$ 给出
$$
 \log P(q,s)\le\sum_{3\le\ell<q}(2a_\ell+4b_\ell)+72 .           \tag{G6}
$$
事实上 $a/(1-a)\le a+2a^2$，$2b/((1-b)(1-a))\le 2b+16a^2$。余项用 $36\sum_{n\ge2} n^{-3/2}\le72$。

**初等素数和。** 在 EXCESS.md §3 的阶乘证明中，对任意实数 $v\ge1$，令
$$ L(v)=\sum_{3\le\ell\le e^v}\frac{\log\ell}{\ell} . $$
则 $|L(v)-v|\le 6$，在端点取严格小于号也成立。上界用 $\log n!\le n\log n$ 和 $\theta(n)\le8n/5$，下界用该节的 $-2.5$，从实数下取整再损失 $\le\log2$，去掉 2 和可能的端点各损失不到 1。以下若在 $[u,v]\subset[1,\infty)$ 对 $L$ 用非负可微权 $w$，与 $\int_u^v w(y)\,dy$ 的误差至多
$$
 6\left(w(u)+w(v)+\int_u^v|w'(y)|\,dy\right).
$$
这是对 $L(y)-y$ 作分部求和，边界左右极限任选。

现在固定 $x=\log q,\ a=\log(x/2)\ge2^{30}$（本节起 $a$ 改指这个实数），$s=a/x$。对 $b=a,a/2$ 和 $w(v)=e^{bv/x}/v$，在 $[1,x]$ 及 $[x/2,x]$ 上，$w$ 至多先减后增，两端分别 $\le2$ 和 $\le1/2$，所以误差绝对值小于 40。特别有
$$
 \sum_{3\le\ell<q}\ell^{-1+b/x}
 \le 40+e^{b/2}\log x+\frac{e^b}{b}(1+2/b).
$$
这是把积分从 $x/2$ 断开，在后一半以 $z=1-v/x$ 使用 $1/(1-z)\le1+2z$ 再扩至无穷的结果。代入 (G6) 得
$$                  \log P(q,s)\le x/a+3x/a^2 .                \tag{G7} $$
细节为第一主项 $2e^a(1+2/a)/a=x/a+2x/a^2$，其余合计至多 $(20a+320)e^{a/2}\le x/a^2$。这里 $x=2e^a$，$e^{a/2}\ge(a/2)^{12}/12!\ge a^8$。下文同范围内的粗数值比较均可用此式。

## 3. 端点和显式模数（P-NTAIL-33 证明）

记
$$ n(t)=\log t+\log\log t+c_*,\quad f(t)=\sqrt{2t\,n(t)_+},\quad t_0=x^2/a . $$
这里 $f(t)=\log F_{c_*}(e^t)^2$，可直接按实 $t>1$ 使用同一表达式。计算
$$
 n(t_0)=2a-2+\log\left(1-\frac{\log a-\log4}{2a}\right).
$$
对 $t\le t_0$，因为 $n$ 递增且 $2\sqrt{uv}\le u+v$，
$$ f(t)-st \le \frac{n(t_0)}{2s}
 \le x-\frac xa-\frac{x(\log a-\log4)}{4a^2}
 \le x-x/a-4x/a^2=:M .                                       \tag{G8} $$
对 $t\ge t_0$，$n>0$，$b=1+1/\log t$，有 $f'(t)=(n+b)/f(t)$，它递减。因为若 $g=t n(t)$，则 $g'=n+b$，$t g''\le b$，且 $2g g''-(g')^2<0$。在 $t_0$，$n\ge a,\ b\le 1+1/a$，所以
$$ \frac{n}2+b+\frac{b^2}{2n}
 \le a-\frac{\log a-\log4}{4a}+\frac{2}{a}<a=s^2 t_0. $$
即 $f'(t_0)<s$，故 (G8) 对所有 $t>1$ 成立。这里最后的 $\log a$ 节省决定等号的方向。

由 (G5)、(G7)、(G8)，$q\ge e^{X_0}$ 的每轮
$$
 \mathcal E_q(F_{c_*})\le 4\exp(M+\log P-2x+a)
 \le 2 x q^{-1}\exp(-x/a^2)
 \le \frac{64}{q(\log q)^5} .                                  \tag{G9}
$$
用 $x/a^2\ge100a$，所以最后一步大有余量。对 $q>e^X$ 甚至计所有整数，按首项加积分，合计 $\le100/X^4$。

对 $q\le e^X$，统一取 $s=1/(2X)$。由 (G6)，$\log P\le 100 X^2$，例如 $a_\ell\le e^{1/2}/\ell$，按所有整数的调和和界即可。$t>X^4$ 时 $n(t)\le2\log t$，且 $f(t)/t\le2\sqrt{(\log t)/t}\le 1/(4X)$。于是 $F_{c_*}(D)^2\le D^s\exp(-X^3/4)$。到 $e^X$ 为止至多 $e^X$ 个 top，在 (G5) 中 $\kappa_q/(q^{1-s/2}-1)^2<2$，故
$$ 2e^{X+100X^2-X^3/4}<e^{-X^3/8} . $$
相加即 (G4)。有限前段无需有效素数分布定理，只涉及有限个 $D$。这也是下面正反两向的共同常数范围。

## 4. 反向的无平方因子构造（P-NTAIL-34 证明）

取 $\eta=\min(1,c-c_*)>0$。因 $F_c$ 对 $c$ 单调，只须处理 $c=c_*+\eta$。对每个满足
$$
 x=\log q,\qquad a=\log(x/2)\ge \max(2^{30},(64/\eta)^2)
$$
的奇素数 $q$，令 $s=a/x,\ t_0=x^2/a$，仍用 §2 的 $a_\ell$。设 $r$ 在 $(e^{x/2},q)$ 内素数的无平方因子乘积中变动，允许 1。对每个 $D=rq$ 置 $h=g=D$。只收每一格内部的全部平方，含自配对。因 $I(r)=2^{\omega(r)}$，$\kappa_q=1$，$\lfloor z\rfloor\ge z/2$ 对 $z\ge1$ 成立，故该轮至少收
$$
 \frac1{4q^2}\sum_r \frac{2^{\omega(r)}}r \exp f_c(x+\log r),
 \qquad f_c(t)=\sqrt{2t(\log t+\log\log t+c)_+}.                   \tag{G10}
$$

**倾斜后的集中。** 令 $Z=\prod_{e^{x/2}<\ell<q}(1+2 a_\ell)$。依概率 $2a_\ell/(1+2a_\ell)$ 独立选入每个 $\ell$，则 $r$ 的概率恰为 $2^{\omega(r)} r^{-1+s}/Z$。记 $T=\log r$。由 §2 的积分误差和 $\log(1+2z)\ge2z-2z^2$，
$$
 \log Z\ge\frac{x}a(1-e^{-a/2})-84\ge x/a-x/a^2 .
$$
这里对 $[x/2,x]$ 只用了 $1/v\ge1/x$。对均值改用 $w(v)=e^{av/x}$，它递增，积分误差乘 2 后 $\le24 e^a=12x$。将 $2a_\ell$ 换成概率的损失 $\le4x\sum a_\ell^2\le8x$。所以
$$
 \left|\mathbb E T-\frac{x^2}a(1-e^{-a/2})\right|\le20x,\qquad
 \operatorname{Var} T\le x\,\mathbb E T\le2x t_0 .
$$
均值离 $t_0$ 不超过 $t_0/(3a)$。用二阶矩，$|T-t_0|\le t_0/a$ 的概率至少 $1-8a^3/x>1/2$。

在这个窗口中 $\lambda=(T+x)/t_0$ 满足 $|\lambda-1|\le2/a$。令 $t=\lambda t_0$。由 $\log\lambda\ge-4/a$ 及 $\log(1-u)\ge-2u$（$0\le u\le1/2$），
$$
 \frac{\log t+\log\log t+c}{2a}\ge
 1-\frac1a+\frac{\eta}{2a}-\frac{2\log a}{a^2}=:v_* .
$$
具体地，$\log t=2a+\log4-\log a+\log\lambda$，取第二次对数时在 $\log(2a)$ 后的损失小于 $2\log a/a$，再计第一次的 $4/a$ 即足。$1-2/a\le v_*\le 1$，故
$$ f_c(t)-s t \ \ge\ x\left(v_*-(\sqrt{\lambda}-\sqrt{v_*})^2\right)
 \ \ge\ x\left(v_*-16/a^2\right). $$
将 (G10) 的和换成 $Z\mathbb E\exp(f_c(x+T)-s T)$。用上式、窗口概率、$\log Z$ 下界和 $2\log a+17<4\sqrt a\le\eta a/4$，得到每轮费用至少
$$                 \frac1{8q}\exp\left(\frac{\eta x}{4a}\right).    \tag{G11} $$
奇素数倒数和发散可直接由有限 Euler 乘积看出。若它收敛，则 $\prod_{\ell\le y}(1-1/\ell)^{-1}$ 连 2 也有界，因为 $-\log(1-z)\le2z$ 对 $z\le1/2$ 成立。该乘积却包含 $\sum_{n\le y}1/n$。故 (G11) 的和无界。这个构造只用无平方因子 $D$、相等阶、最大素因子指数恰为 1，不靠 $3^k$ 的重复，也没有用到异格交叉项。

## 5. 一条全范围的显式容许量（P-NTAIL-35 · PROVED）

对每一奇素数 $q$ 置
$$
 x=\log q,\quad
 s_q=\begin{cases}1/4&q\le97,\\ \log(x/2)/x&q>97,\end{cases}
 \quad
 U(D)=\frac{(q^{1-s_q/2}-1)D^{s_q/2}}{64\,x\sqrt{\kappa_q\,q\,P(q,s_q)}}
 \quad(P^+(D)=q).                                                \tag{G12}
$$
这是原 schedule 的显式实数容许量，和 EXCESS.md 的 $U_D$ 不同。$0<s_q\le1/4$，因为 $\max_{x>0}\log(x/2)/x=1/(2e)$。用 (G5)，**不需数值最优化**，
$$
 \mathcal E_q(U)=\frac1{64^2 q\log^2q},\qquad
 \sqrt{\mathcal E(U)}<1/64 .                                    \tag{G13}
$$
最后按所有奇整数估计，和至多 $1/(3\log^2 3)+1/(2\log3)<1$。

虽然前面阈值很大，(G12) 对每一个 $D$ 都有定义。它在所有 $D$ 足够大时能同时吸收临界函数及指数计数的一个对数因子。精确地，
$$
 (1+\log D)F_{c_*}(D)\le U(D)\quad
       (\log D\ge X_0^4).                                       \tag{G14}
$$

**证明。** 先令 $x\ge X_0$。对 $1<t\le x^3$，(G8) 给
$$ f(t)+2\log(1+t)-s_q t\le M+8\log x. $$
对 $t>x^3$，$2\sqrt{\log t/t}\le s_q/2$，且 $2\log(1+t)/t\le s_q/2$。这是由两边左侧随 $t$ 递减并代 $t=x^3,\ x=2e^a$ 得到。故相同上界也成立。现在逐个 $D$，将 $(1+t)^2F_{c_*}(D)^2/D^{s_q}$ 的上界 $e^M x^8$ 乘 $\kappa_q P(q,s_q)/(q^{1-s_q/2}-1)^2$。沿 (G9) 第二个不等号，结果至多 $2x^9 e^{-x/a^2}/q \le 1/(64^2 q x^2)$，用 $x/a^2\ge100a$。即 (G14)。

若 $x<X_0$，令 $X=X_0$。这时 $s_q\ge1/(2X)$，且 $e^{s_q x}\le X$，所以 $\log P(q,s_q)\le100 X^2$，由 (G6) 直接以 $\sum_{n\le e^X}1/n\le1+X$ 估计。对 $t\ge X^4$，如 §3 有 $f(t)\le t/(4X)$，另有 $2\log(1+t)\le t/(8X)$。故
$$
 \frac{(1+t)^2F_{c_*}(D)^2}{D^{s_q}}\frac{\kappa_q P(q,s_q)}{(q^{1-s_q/2}-1)^2}
 \le 2 e^{100X^2-X^3/8}
 \le \frac{1}{64^2 e^X X^2}.
$$
两种情况穷尽，证毕。

**对真实指数的含义。** 设 $J_p=(p-1)/(2H_p)$，$m_p=(p-1)/(2D_p)$，后者在本篇这个段落里是余因子。固定 $D$ 后，$m_p$ 是互异奇正整数且 $D_p/H_p=J_p/m_p$。任何 $J_p\le j,\ j\ge1$ 的部分有
$$ \sum_{p:D_p=D,\ J_p\le j} D/H_p\le j\sum_{\substack{m\le j\\m\ {\rm odd}}}\frac1m
 \le j(1+\tfrac12\log j).                                       \tag{G15} $$
所以 (G12) 对每个 $D$ 都能完全扣除 $J_p\le U(D)/(1+\tfrac12\log^+ U(D))$ 的全部素数。若 $\log D\ge X_0^4$，由 (G14)–(G15) 甚至能扣除 $J_p\le F_{c_*}(D)$ 的全部素数，因 $\log F_{c_*}(D)<t$。此为随 $D$ 无界增长的完整参照，不预设真实高指数异常的频率。

## 6. 将一个剩余平方和接回 T（P-NTAIL-36 · CONDITIONAL）

**后续检验。** P-NTAIL-43 给出真实有限反例，见 [COARSE.md](COARSE.md) 的 (C1)。本节 (G16) 已被否定，保留其充分性推导用于定位放宽损失。(G12) 的无条件参照仍有效，可改用 [STAIRCAP.md](STAIRCAP.md) 的 (S8)。

**唯一新增假设 $S_{\rm high}$ 逐字。** 对每个整数 $M\ge1$，令 $V_M$ 为所有 $p>400000000,\ p\equiv3\bmod4,\ D_p\le M$ 的素数。用 (G2)、(G12) 置
$$
 R_D(M)=\big(A_D(V_M)-U(D)\big)_+,\qquad
                \mathcal E(R(M))\le (97/1000)^2 .                \tag{G16}
$$
$S_{\rm high}$ 要求最后的不等式对上述每个 $M$ 成立。为避免涉及 prime pairs，可以逐字换成同一个量的正展开
$$
 \sum_q\kappa_q\!\!\sum_{d\in\mathcal R_q}
 \left(\sum_{j\mid d}\mu(d/j)\frac{j}{I(j)}\right)
 \left(\sum_{\substack{r\in\mathcal R_q\\d\mid r}}
  \frac{I(r)}r\sum_{a\ge1}\frac{R_{rq^a}(M)}{q^a}\right)^2 .
$$
只需给出 (H1) 的原生整数的不同惰性因子计数，按 $D/H$ 计权。$D>M$ 时正部为零，所以该展开在每个 $M$ 只用有限个非零项。保留整格计数再扣除 $U$，可以更充分地利用某些格中低指数素数的缺失。

**充分性。** 任意有限后段包含在某个 $V_M$ 中。由 $A(V_M)\le U+R(M)$ 和 (G13)，后段在原大核的范数小于 $x_*=1/64+97/1000$。对前缀 $V_0=(10^7,4\cdot10^8]$ 的惰性素数，P-NTAIL-13 的整数表给出
$$ B_{V_0}<0.002790843004144,\qquad \mathcal E(A(V_0))<0.015614493234376 .$$
第二式是同一表中 `extra` 列加每项一个 $10^{-19}$ 格点后，按原 schedule 乘支撑 inflation、对角一次、无序 pair 两次再归一化。由 §1 的交叉项比较，一切 $V$ 的 (9) 费用小于
$$ B_{V_0}+2\sqrt{\mathcal E(A(V_0))}\,x_*+x_*^2<0.043622015441369<0.044 . \tag{G17} $$
所以 $S_{\rm high}\Rightarrow\mathrm T$，再代入 RESERVE.md 的重放输入可推 (N)。对这一算术输入的反例见 P-NTAIL-43。无须独立假设 (G3) 的逐阶上限，(G12) 也没有对任何实际的 $A_D$ 作虚构性截断。所有这些估计保留了 (9) 中全零目标的整线价格。P-proj 仅使用原 (7) 的公共同余条件下全部 lift 的结论，先前全部 targets 均允许任意固定。

**不加假设可直接读出的范围。** 如果后段的所有成员都满足 (G15) 后的逐个 $J_p$ 准入条件，在对应子面板上 $R=0$，故 (G17) 同样适用，无须 (G16) 的未证输入。一般面板超过 $U$ 的余项即使仅有很少格子也不能略去。特别地，$A_D\le F_{c_*}(D)$ 从某个未知位置开始这样一句话不能通过 (G17)。

## 7. 数值与自检

```sh
python3 -I -B code/growth.py code/receipts/ex400.txt code/receipts/native200.csv
```

只用 Python 标准库和本目录同级脚本、原 fibrekit。对 10 个低位素数，在 $s=1/4$ 的八次根下格点和 $s=0$ 下，将局部指数逐对列到 11，余者拆成两个条带及平移后的无限原表，核对 (G5) 的局部式和 (G6) 的上界。另取 $3,5,7$ 的指数均至 2，$q=11$，枚举全部 $27^2$ 项。形式等阶格子在 $q=3,5,7,11$ 核对原 (9) 和 (G2) 的等式及格内平方下界。对 $q=17,31,59,73$ 在 §4 的素数范围再加 $\ell>31$，用有理局部权直接枚举全部子集，核对倾斜概率、均值和方差公式。前两例为空乘积边界。

对 $a=2^{30},2^{31},10^{12},10^{20}$，核对 (G7)–(G11) 数值比较中用的有理常数和对数区间。大尺度只用 $a$ 检查不等式，没枚举 $q=\exp(2e^a)$ 这样大的数。小 $q$ 的 $10^{16} U(D)D^{-1/8}$ 下取整如下，每个上界为所给数加 1。

| $q$ | 3 | 5 | 7 | 11 | 19 | 31 | 37 | 59 | 97 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|下整|114850616921035|52024962991515|31578460337693|22070796601962|11635039835246|7927044123478|8347756373065|4752766755950|2602171627802|

最后直接用前缀整数桶核对 (G17)。在 $D\le200001$ 时，P-NTAIL-13 的后段只有 $D=93987,178215$ 两项，top 不同，即使**不扣** (G12)，(G16) 左侧也小于 $0.000000004914983956$。这部分为有限对照，未宣称验证一般逐阶界。
