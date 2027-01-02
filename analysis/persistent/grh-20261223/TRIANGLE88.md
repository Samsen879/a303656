# 中指标的 88 等分权与局部判别式

## 1. 两条未缩放的权和上界（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [TRIANGLE47 §1](TRIANGLE47.md) 的 $X\ge2$、奇正整数 $m$、$u,v\mid m$，$d=uv\varphi(m)$，$K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$。取 $F=K$ 或 [PARITYEDGE §2](PARITYEDGE.md)、[EXACTSIEVE (1565)](EXACTSIEVE.md) 中满足该处非空且需添加二次根的 $F=K(\sqrt{-b})$，$b=3,5,15$。置 $E=F(i)$，$d'=[F:\mathbb Q]$。按这两处已核的 CRT 分类，$[E:F]=2$。取
$$
 \chi=1\ (F=K),\qquad \chi=\sqrt{20}\ (F\ne K),\qquad
 B_*=\chi\,\mathcal D(m,u,v)
$$
其中 $\mathcal D$ 用 [RADICALDISC (3780)](RADICALDISC.md)。$\mathcal P$ 取 $X<p\le2X$ 的惰性素数中 $p>5$、$m\mid M=(p-1)/2,\ u\mid M/h_p,\ v\mid M/g_p$ 的全体，$F\ne K$ 时再限 $(b/p)=-1$。在 (1565) 的自动列仍按 $F=K$。则
$$
 \boxed{\begin{aligned}
  \sum_{p\in\mathcal P}\log p
       &\le \frac1{2d'}+.505913\,X/d'
          +2.4652\sqrt{2X}\ln(15 B_*),\\
  \sum_{p\in\mathcal P}\frac{X\log p}p
       &\le \frac1{2d'}+.350512\,X/d'
          +2.4652\sqrt X\ln(15 B_*).
 \end{aligned}}                                                       \tag{3792}
$$
第一行的 $h_p$ 指 $\operatorname{ord}_p9$，第二轴 $g_p=\operatorname{ord}_p25$。这里只将 $h$ 无下标用作格宽。普通列与自动列只用开头两族 $(m,u,v)$ 的 Dedekind zeta 的 GRH；需加二次根的列只用第一族 $([60,m],u,v)$ 的 Dedekind zeta 的 GRH，按 (1220) 传给中间域。也可在较宽的 [TRIANGLE47 (3641)](TRIANGLE47.md) 中把对数里的 $b$ 换成此处 $B_*$。没有把旧 (1144) 的任意模数全质量误差判为已证。

## 2. 分母和零点项

用 (3781) 得 $\operatorname{rd}(E)\le2B_*$。若添了二次根，$K(i)$ 上的次数为 2，故用 (3782) 对 $\sqrt{-b}$ 的整二次基，即 $b=3,15$ 取 $(1+\sqrt{-b})/2$，$b=5$ 取 $\sqrt{-5}$，判别式绝对值至多 20。这也是 $3\mid m$ 的 (1565) 列需要的上界。$F=K$ 时用 §1 两族 $(m,u,v)$ 的 GRH 与 SPLIT §2.3，$F\ne K$ 时用 §1 第一族 $([60,m],u,v)$ 的 GRH 与 PARITYEDGE (1220) 两次，故 $F$ 的零点按重数包含在 $E$ 中，后者所有非平凡零点在临界线上。于是 (3646)–(3647) 使用的根判别式上界可以统一换为 $2B_*$，不改次数 $d_E=2d'$。这也证明了 §1 对原 47 等分权的补充。

现在沿用 [TRIANGLE47 (3643)–(3646)](TRIANGLE47.md) 的定义和证明，取
$$
 n=88,\quad h=(\ln2)/88,\quad a=e^h,\quad r=e^{-h/2},\quad
 k=440,\qquad B=2.4652,\quad A=1.00001 .
$$
系数 $t_j$ 取 [整数列](code/triangle88.dat) 除以 $10^{12}$，$0\le j\le440$，$t_{441}=0$。检验
$$
 t_0+2\sum_{j=1}^k t_j\cos(jy)
       \ \ge\ \left|\sum_{\nu=0}^n r^\nu e^{i\nu y}\right|            \tag{3793}
$$
的方法与 (3645) 相同。用 $N=32768$ 和 $R=10^{19}$，分别以 $\cos y=\pm(1-z^2)/(1+z^2),\ \sin y=2z/(1+z^2)$，$z=0,1/N,\ldots,1$ 取 65538 点。$\sum|t_j|<46$，两边的网格计算误差之和至多
$(2k\cdot92+(n+1)(2n+1))/R<10^{-10}$，这里 $r^\nu$ 的整数下界由 176 次幂比较。每点用平方检验得计算差至少 $1/2500$。两边在取复模前二阶导模上界之和小于 489340。相邻弧长至多 $2/N$，而 $489340/(2N^2)+2\cdot10^{-10}<1/2500$，故全圆成立。

对 (3646) 的偶函数写 $F_*(x)=\sum_{|j|\le k}t_{|j|}H(x-jh)$，$H(x)=2\sinh((h-|x|)/2)_+/h$。$\cosh(h/2)<A$，故 $2.4651<t_0\le F_*(0)\le At_0<B$。如 (3647)，先估积分首格 $At_0-t_1<.726$。令 $y=e^{-441h/2},\ j_m=\lfloor\lg(m^{88})\rfloor$。其余各项的上界如下。
$$
 \begin{aligned}
 \sum_{j=1}^{440}(B-\min(t_j,t_{j+1})+.00005)\ln(1+1/j)&<11.06,\\
  2By/(1-y^2)&<.896,\\
 \sum_{j=0}^{440}(2-\mathbf1_{j=0})|t_j|Ah\,e^{(j+1)h/2}&<.81,\\
 \tfrac32\sum_{m=2}^{32}[.00005-\min(t_{j_m},t_{j_m+1})]_+&<.77 .
 \end{aligned}                                                        \tag{3794}
$$
格上与线性插值的误差至多 $(A-1)t_0<.00005$，且 $32^{88}\le2^{441}<33^{88}$，故最后一项包含支撑内全部可能给正贡献的素理想项。由
$$
 .726+11.06+.896-3.79\cdot2.4651+.81+.77
                 =4.919271<B\ln(15/2)
$$
得 $\sum_\gamma\widetilde F_*(i\gamma)/[E:\mathbb Q]\le B\ln(15 B_*)$。两种权 $w,w/t$ 的主项系数分别为
$$
       U=\frac{(2a-1)(1-1/a)}{2h}<.505913,\qquad
       V=\frac{89h}{2}<.350512.                                       \tag{3795}
$$
实域例外 $F=\mathbb Q$ 的 $J$ 用 SPLIT (7) 下的积分，仍在 $[0,1/(2d')]$ 内。结合 (3644) 与两个域的零点包含，即得 (3792)。

## 3. 同一权的容斥

在 [EXACTSIEVE (1565)–(1568)](EXACTSIEVE.md) 的每一列，用以上相应的 §1 两族 $(m_s,Cs,Cs)$ 或第一族 $([60,m_s],Cs,Cs)$ 的 Dedekind zeta 的 GRH。这里以 $s$ 记容斥约数。先合并同一权的主项，联合系数非负，故可用 (3795) 乘联合系数而不改变符号。零点项和 $J$ 按列分别取绝对上界。坏素数上支撑比 $2a^2<4$，倒数权每幂至多 $a$，两幂至多 $2a<2.016$。原 (1566) 的非负性不变。这里没有把不同权的各列上界直接相减。

## 4. 重放

在本目录运行
~~~sh
python3 -I -B -S code/triangle88.py | cmp - code/receipts/triangle88.txt
~~~

与 TRIANGLE47 §5 同样，先由数值线性规划找到候选多项式，常数项上加 $.0005$，只提交用于证明的整数证书和有理数检验。程序中的 Taylor 区间及对数区间沿用该节。$\ln$ 与 $\log$ 均为自然对数。两个主项上端向上取至 $10^{-9}$ 是 $.505912706,.350511927$，用 $1.414214$ 代 $\sqrt2$ 后 $B\sqrt2$ 的上界向上取整为 $3.486320353$。检验不需要线性规划器。
