# 同时按共同指标和共同阶计重

## 1. 两组都不带低位权（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [ORDTRIM §1](ORDTRIM.md) 的原 (12)、schedule C、固定 parity、逐颗固定目标、同一份新旧全体历史和 (1608) 的记号。有限段仍用 [AXISCOUPON (1875)](AXISCOUPON.md)。整数 $j\ge256$，$X=2^j$，每窗取 (1988) 全部惰性素数，
$$
  X<p\le2X,\quad M=(p-1)/2,\quad D=[h,g],\quad C=M/D,\quad
      P=M^2/(hg),\qquad C^6>X\ \text{或}\ 10000P^2>M .
$$
只读真实指标。给每颗一个非负权 $w_p$，基本版本取 $w_p=C\Gamma_p$。只在本窗内求和，记
$$
  A_c=\sum_{p:C=c} w_p,\qquad B_d=\sum_{p:D=d}w_p,\qquad
  \mathcal M_j(w)=\sum_p w_p \sqrt{A_{C_p}B_{D_p}} .                 \tag{2011}
$$
每颗同时进入两组，各自含自己。$\mathcal M_j$ 不含 $I(D)$ 或分裂计数主项。以每个位置的几何平均计费，若某一组有许多标签、另一组仅一颗，无须对两个组都按较大者收费。更强但不含根的检验可用
$$
           \mathcal M_j(w)^2\le\sum_c A_c^2\cdot\sum_d B_d^2,        \tag{2012}
$$
因为 $\sum_p w_p A_{C_p}=\sum_c A_c^2$，另一组同理。

**定理。** 在上述 GRH 下，以下任意**一整行**输入足以推出 (12)、(N)、LP，再加 A2、V 有 [REPORT §3.1](REPORT.md) 的密度结论。算术命题为
$$
 \boxed{\qquad \mathfrak G_{\rm ax}\le .0081,\qquad
    \mathcal M_j(C\Gamma)\le 2^b X^{3/2}/j^a
                  \quad\text{对每个整数 } j\ge256 .\qquad}          \tag{2013}
$$

|$a$|$b$|由该行推出的无穷端总价上界|
|---:|---:|---:|
|16|68|.003378973765807|
|14|50|.002644647444998|
|12|30|.001536725709836|

没有证明 (2013)。与 [SPLITVARIANCE (1914)](SPLITVARIANCE.md) 的 $X^{3/2}$ 行相比，这里改用了两种不同的分组，并未推出任一假设蕴涵另一假设。下文除继承 [BARE §2.3](BARE.md) 的付款之外无需 GRH。真指标用两族 $(m_a,Ca,Ca)$ 或第一族 $([60,m_a],Ca,Ca)$（$a,m_a$ 依 EXACTSIEVE）。$a_{256}$ 用两族 $(C,C,C),(Ca,C,C)$ 及第一族 $([60,Ca],C,C)$（$a$ 依 PLAINPOWER (1526)）。高幂与补偿用第一族 $(1,1,1)$。

## 2. 一个消去低位权的乘积不等式

置 $L_d=\kappa_q I(d/q^{v_q(d)})$，$q=P^+(d)$，$d$ 为大于 1 的奇数。对 (2011) 中任意非负权有
$$
  \sum_p L_{D_p}w_p
   \le \sqrt{\mathcal M_j(w)}\left(
     X\sum_{c<X,\ c\ {\rm odd}}\frac1c
      \sum_{1<d<X,\ d\ {\rm odd}}\frac{L_d^4}{d}\right)^{1/4} .        \tag{2014}
$$
零权项先去掉。先用 Cauchy 抽出 $\sqrt{\mathcal M_j}$，再把余下因子的平方写成
$$
 \sum_p\frac{L_D^2w_p}{\sqrt{A_C B_D}}
   =\sum_p\sqrt{\frac{w_p}{C A_C}}\sqrt{\frac{C w_p L_D^4}{B_D}}
   \le\left(\sum_{c:A_c>0}\frac1c
                 \sum_{d:B_d>0}\frac{X L_d^4}{d}\right)^{1/2}.
$$
第一组的分母和分子合计恰消。第二组先用 $C<X/D$ 再消。特别是没有把 $C,D$ 当作独立变量，也没有要求不同素数在低位上独立。

### 2.1 第四次矩

写 $V=\log X,\ s=12/V<5/73$。有 $L_d=I(d)/2$ 对 $q>31$；其余 $L_d\le(4/3)^{10}<18$。因此
$$
 \sum_{1<d<X,\ d\ {\rm odd}}\frac{L_d^4}{d}
 \le18^4\prod_{3\le t\le31}\frac{t}{t-1}
   +\frac{\exp(12)}{16}\prod_{t\ge3}\left(1+\frac{I(t)^4}{t^{1+s}-1}\right).
                                                                         \tag{2015}
$$
两个积只过奇素数。令 $x=t^{-1-s}$，取出奇数 zeta 和的 16 次幂后，剩余因子为
$$
    (1+(I(t)^4-1)x)(1-x)^{15}.
$$
它在 $[0,1]$ 非增，因 $1<I(t)^4\le16$。只保留 $t\le4096$，以 $t^{-78/73}$ 的有理下界代 $x$，乘积小于 $.000000757$。奇数和用凸函数的中点积分，
$$
   \sum_{d\ {\rm odd}}d^{-1-s}\le 1+\frac{2^{-s}}{2s}
          \le \frac1{2s}+1-\frac{\log 2}2+\frac{s\log^2 2}4
          < \frac{V}{24}+.67 .
$$
再用 $\sum_{c<X,\ c\ {\rm odd}}1/c\le 1+V/2$。取 (2015) 右侧已界定的表达式乘这一项，得到 $V$ 的至多 17 次非负系数多项式。在 $V=256\log2$ 检查常数即可，故
$$
   \left(\sum_{c<X,\ c\ {\rm odd}}\frac1c
            \sum_{1<d<X,\ d\ {\rm odd}}\frac{L_d^4}{d}\right)^{1/4}
                    \le3856(j/256)^{17/4}.                            \tag{2016}
$$
这里只用正实轴收敛级数。

### 2.2 加总

由 (1989) 和 $M\ge X/2$，在首次越线检验时该窗贡献至多
$$
     \sum_p b_p\le\frac{10}{X}\sum_p L_D C\Gamma_p
       \le38560 (j/256)^{17/4} X^{-3/4}\sqrt{\mathcal M_j(C\Gamma)} . \tag{2017}
$$
在 (2013) 下置 $\nu=a/2-17/4>1$。对 $j\ge256$ 将 $(256/j)^\nu$ 用首项加从 256 起的积分界，合计
$$
               38560\cdot2^{(b-8a)/2}
                              (1+256/(\nu-1)).
$$
这是 §1 末列的取整来源。每一行合并有限段的 $.09$ 后都小于 $.0943$。按 [ORDTRIM §3](ORDTRIM.md) 取 $s=z=0$ 即得结论。

### 2.3 一致取权与两个削减

(2014) 适用于任意非负权。由 (1989)、(2017) 可将 (2013) 的所有 $C\Gamma$ 换成 $X\gamma_p/(2D)$，这个数在 $[0,C\Gamma]$ 内。还可先扣除 (1990) 的份额，计
$$
       w_p=\frac{X}{10 L_D}(1-v_p)(b_p-zU_p)_+,\qquad
         0\le v_p\le1,\quad \sum_{p:D=d}v_p\Gamma_p\le sH(d).       \tag{2018}
$$
最后一个条件**仍在全体窗同时计算**，$s,z$ 固定，而 (2011) 仍按单窗计算。此时把 (2013) 第一条换成
$\sqrt{\mathfrak G_{\rm ax}}+.003376s+u_0 z\le .09$。用 ORDTRIM §§2–3 向两种份额分别收费，再用 (2017) 即证。这里只在 $s>0$ 另沿用第一族 $(1,1,1)$ 的 (370)、(648)；$z>0$ 另沿用两族 $([d',e'],d',e')$ 的 (1144)，$d'\mid M/h,e'\mid M/g$，由 (1943) 计入 $u_0$。

## 3. 需要怎样的联合信息（P-GRH-142 续，CONDITIONAL）

在 [ORDTRIM §6](ORDTRIM.md) 的同一改表 $E_1$ 上，记 $n_c=\#\{p\in E_1:C=c\}$。由 (1882)、(1890)，共同指标是一个固定整数乘 $\ell$，故 $n_c\ne0$ 的 $c$ 不超过 $2X^{.455}$ 个；每个共同阶有 $n_q=\lfloor q/V^{1000}\rfloor\ge X^{.0452}/(2V^{1000})$ 颗。这里 $n_q$ 只表示这一份人数，与按指标分组的 $n_c$ 无关。每颗 $C>X^{.455},\Gamma=1$。在每个 $c$ 先求和，再按凸性估 $\sum n_c^{3/2}$，得
$$
 \begin{split}
   \mathcal M_j(C\Gamma)
       &\ge X^{.910}\left(\frac{X^{.0452}}{2V^{1000}}\right)^{1/2}
                          \frac{|E_1|^{3/2}}{(2X^{.455})^{1/2}}\\
       &\ge\frac{X^{1.5226}}{2^{5/2}V^{2000}}> X^{1.522}.          \tag{2019}
 \end{split}
$$
因此一张改表可以让三行同时失败。$E_1$ 的两轴都很长，且均匀质量小，仍能同时具有指标的重复和共同阶的重复。这只检验 ORDTRIM §6.2 逐项列出的真域 GRH 在 (1881)–(1905) 的使用所得的**数值性质**。本节不增加调用点，也未证明对固定的真 $9,25$ 会发生这种情况。

## 4. 常数核验

~~~sh
python3 -I -B -S code/crosscounts.py | cmp - code/receipts/crosscounts.txt
~~~

[收据](code/receipts/crosscounts.txt) 核 563 个奇素数的 Euler 因子，用 73 次整数根给 $t^{-78/73}$ 下界，乘积逐次上整至 $2^{-160}$。取 $\exp(1)<2.718282$，用前 16 项和首个余项乘 $17/16$ 验证。另取 $25\le cd<50$ 的一个 11 边小表，正整数权全体 2047 个非空子表核 (2012)、(2014)，包括 148 个等号的 (2012)。设成比例的两向量时，开根和可为无理数，等号用比例核，未以浮点数判定相等。此处还验了 (2019) 的指数。未将 (2013) 标为已证。
