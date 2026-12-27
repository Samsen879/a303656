# 判别式与真幂点的短关系

沿用 [DEGREE_DESCENT §1](DEGREE_DESCENT.md)。本篇先把真幂点的光滑、唯一两步对次数的平方依赖拿掉。随后把 [GRAM_MULTIPLE §2](GRAM_MULTIPLE.md) 的分段数值改成一个任意重数、可变参数的界。$A=(9,25)$，$h_0$ 是对数 Mahler 量。Vandermonde 的办法来自只读复核。

## 1. 小 Mahler 量的判别式（P-NTAIL-848 · PROVED）

若 $F\in\mathbb Z[X,Y]$ 关于 $Y$ 次数为 $n\ge1$，在 $\mathbb Q(X)[Y]$ 中无重根，则
$$
  h_0(\operatorname{disc}_Y F)\le n\ln n+(2n-2)h_0(F),\qquad
  h_0(\operatorname{Res}_Y(F,F_Y))\le n\ln n+(2n-1)h_0(F).         \tag{MB1}
$$
在 $|X|=1$ 上除去首项 $a$ 的零点及判别式的零点。对根 $\beta_i$ 作矩阵 $(\beta_i^j)_{1\le i\le n,0\le j<n}$。行长度至多 $\sqrt n \max(1,|\beta_i|)^{n-1}$。行列式模平方乘 $|a|^{2n-2}$ 即判别式模，所以至多 $n^n\mathfrak M_Y(F)^{2n-2}$，其中 $\mathfrak M_Y$ 是未取对数的一元 Mahler 量。取对数平均，用 [P402 §5.1](FIXED_LOGS.md) 得第一式。resultant 与 $a$ 乘判别式只差符号，并且 $h_0(a)\le h_0(F)$。这些恒等式可在有理函数域分解后按根相乘。判别式整性也可由 Sylvester 首列提出 $a$ 得到，允许个别特化降次。

特别地，$C$ 有理不可约、总次 $e$，在 $A^D$ 有阶 $t\ge2$，则
$$
               t(t-1)D\ln9\le e\ln e+(2e-1)h_0(C).               \tag{MB2}
$$
由 [P837 §1](POWER_MULTIPLICITY.md) 有 $(X-9^D)^{t(t-1)}\mid\operatorname{Res}_Y(C,C_Y)$。它对整个 resultant 成立，未把次数全分给判别式。用整数式 Mahler 对数的可加性和非负性得证。

若 $C_1,C_2$ 互不相伴、有理不可约、都过 $A^D$ 且都依赖 $Y$，令 $E=e_1+e_2,\ h_i=h_0(C_i)$，则
$$
            2D\ln9\le E\ln E+2E(h_1+h_2).                        \tag{MB3}
$$
事实上
$\operatorname{disc}(C_1 C_2)=\operatorname{disc}(C_1)\operatorname{disc}(C_2)
\operatorname{Res}(C_1,C_2)^2$，
由两组根的差积直接得出。交叉 resultant 有根 $9^D$。对 $C_1 C_2$ 用 (MB1)。若有一式只依赖 $X$，则其 Mahler 对数已至少 $D\ln9$。所以 (MB3) 的数值结论仍成立。此式用总次数乘总高度，不保证在两次数很不等时优于交叉加权的界。

## 2. 任意重数只付一次对数（P-NTAIL-849 · PROVED）

令 $D,m$ 为正整数，$\rho\ge1$ 实，$P$ 为非零整式，总次 $\le m\rho$，$\operatorname{ord}_{A^D}P\ge m$。写
$$
        H=1+h_0(P)/m,\qquad T=H+\ln(8\rho).
$$
也允许 $H$ 换成更大的数。若
$$
                         D>1000\rho T ,                           \tag{MB4}
$$
则 [P842 (DD2)](DEGREE_DESCENT.md) 的全部结论仍成立。此处没有 $D\gg\rho^2$ 的要求。特别地这样得到的 $C$ 是绝对不可约、过 $A^D$、在那里光滑，$e\le4\rho,\ h=h_0(C)\le4H$，且 $C^{\lceil m/2\rceil}\mid P$。

按该文 §1 加权留下至少 $m/2$ 的总权。若留下的因子阶 $t\ge2$，则 $e/t\le4\rho,\ h/t\le4H$，按 (MB2)，因 $(1-1/t)\ln9>1$，
$$
  D\le (e/t)\big(\ln(e)/t+2h/t\big)\le4\rho(\ln(8\rho)+8H) .
$$
这里用了 $t\le2^t$。故只能留下阶 1 的因子。相同估计排除 (DD2) 下任何因子的奇点，(MB3) 由 $E\le8\rho$ 排除不同因子。若过点的有理不可约式在代数闭包上有多个分量，则共轭传递性使它们经过同一有理点，违反光滑性。若支撑共线，[P409 §2.1](CURVE_MASS.md) 的本原单项式论证给 $h\ge D\ln9$，也不可能。故 [P409 (C30)](CURVE_MASS.md) 仍可用，那里的 (C29) 只用于先取得这三项性质。

## 3. 在大 gcd 下对所有低高度关系排除一段次数（P-NTAIL-850 · PROVED）

取整数 $v\ge1$。沿用 §2 $P,D,m,\rho,H,T$，假定
$$
        \ln\gcd(9^D-1,25^D-1)\ge D/v,\qquad
        D>10^{17}v^3\rho T\max(1,\rho/T)^{2/3}
                             (1+\ln^+(\rho/T)).                    \tag{MB5}
$$
则 §2 的唯一因子满足
$$
        e\le10^{11}v^3 T,\qquad h\le4H,\qquad
  \boxed{\quad D\le10^{88} v^{144/17} T^{48/17} H\,\ln^{32/17}(2D).\quad}
                                                                     \tag{MB6}
$$
这里 $\ln^+x=\max(0,\ln x)$。若 $\rho\gg T$，则 (MB5) 中的主要门槛是 $\rho^{5/3}T^{1/3}$ 乘对数和 $v^3$。重数任意增长时该式没有 $\ln m$。用于得出 (MB6) 的形式是一个非零关系，可取有很高阶的乘积。

**证明。** (MB4) 成立。若 $e>10^{11}v^3 T$，置 $M=(e^2 T)^{1/3},\ B=1+\ln(e/T)$。因 $e\le4\rho$，由 (MB5) 有
$$
      D>10^{15}v^3 e M B .
$$
确实 $4^{5/3}<11$ 而 $1+\ln(4\rho/T)<3(1+\ln^+(\rho/T))$。用 [P432 (G1)](GRAM_MULTIPLE.md) 得 $C$ 的整倍式 $G\ne0$，
$$
 \deg G\le3e,\quad \ln\|G\|_1\le440T,\quad
       r=\operatorname{ord}_{(1,1)}G\le140 M .
$$
用了 $h+\ln(2e)\le4T$。$G(A^D)=0$，故共同 gcd 整除 $G(1,1)$，而 $440T<D/v$，只能 $r\ge1$。$140M<e$，令
$$
 H_1=440T+r(3+\ln(3e/r))\le 1000 M B .
$$
函数 $x(3+\ln(3e/x))$ 在 $(0,e]$ 递增，代入 $140M$ 再用 $T\le M$ 和 $\ln(e/M)=\ln(e/T)/3$ 给最后一步。因
$10^5v^3 rH_1\le1.4\cdot10^{10}v^3 M^2 B<D$，
故可对 $G$ 用 [P411 (I26)–(I29)](INVERSE_JETS.md)，$\kappa=1$，两坐标取真点增量。得到过 $A^D$ 的另一候选有理不可约式 $C'$，满足
$$
      e'\le2240 v M,\qquad h'_0\le 2\cdot10^5 v^2 M B .
$$
若 $C,C'$ 不相伴，(MB3) 的右端小于 $10^{15}v^3 e M B$。具体地 $E=e+e'\le2300ve$，$\ln E\le 20 v M B$（用 $\ln e\le 2e^{2/3}$，这里幂的底为次数），$h+h'_0\le 3\cdot10^5v^2 M B$。矛盾。因此 $e\le2240v M$，即 $e\le2240^3 v^3T<10^{11}v^3T$，再次矛盾。得次数界。用 [P402 (F38)](FIXED_LOGS.md) 及 $(5\cdot10^{55})^{17}(10^{11})^{48}<(10^{88})^{17}$ 得最后一式。

## 4. 自检

在本目录执行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/mahler_branch.py
```

837 个有互异有理根的一元式逐个由整数根差核判别式与 (MB1) 的根界。$D=1,2,3,5$ 上 48 个过点奇点例中 24 次在指定横坐标降次，按整个 resultant 检验重数。另验 60 个双曲线乘积的判别式恒等式及真点重数。对 (MB4) 筛选常数验 448 组，(MB5) 后另核 92 组上端点。超大起点靠代数计算而非搜索。

只涉及整数真幂点。整个 gcd 的下界可由任何原生子积提供，未把它当成全部由惰性部分组成。无先前历史、targets 或 parity 限制。未使用 P-z0、P-proj 的反向估计。剩下的问题是如何用大的原生素数质量产生满足 (MB5) 的关系，或在没有这种关系的情形仍能作足够强的消元。
