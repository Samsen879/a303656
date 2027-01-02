# 在双指标未付区按小因子个数放宽表示数门槛

## 1. 无需增加 (543) 的总预算（P-GRH-132 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇只需其中第一族 $(1,1,1)$ 及两族 $(b,u,v)$，各处在下文指明。沿用 [BLEND §2](BLEND.md) 的原 (12)、schedule C、同一个新旧历史与首次达到 $1/25$ 的检验向量。取 [TWOLEVEL (586)](TWOLEVEL.md) 的全范围 $j\ge2048$。只考虑非零型，$R$ 为 (541) 的最大表示数，$d=d_p=[e_1,e_2]=nxy$，$n=(e_1,e_2)$，$\omega(b)$ 为不同素因子个数。以 $i\ge0$ 为满足
$$
                   800\cdot2^i\le \log_2 q<1600\cdot2^i
$$
的唯一整数。表中常数定义为

|$a$|1|2|4|8|16|32|64|
|---:|---:|---:|---:|---:|---:|---:|---:|
|$\lambda_a$|$-8$|$-3$|$-9/8$|$-1/4$|$1/16$|$1/4$|$3/8$|
|$r_a$|108|62|44|36|32|30|30|

**可在 (336) 里另外移出的全部类型**满足
$$
 R\le\sqrt{qd}\max\left\{
     2^{-22+7i/8}\mathbf1_{b=1},
     \ \max_{a\ {\rm 在表中}}\frac{2^{-r_a+\lambda_ai}}{a^{\omega(b)}}\right\}.
                                                                    \tag{598}
$$
允许等号，开方和分数次幂均可用整幂比较。可与 [TWOINDICES (542)](TWOINDICES.md) 已移出类型取并。计算整窗上界时可以包括已在别处付款者，但见证只收一次。特别地，(546) 以外的剩余项除 (548)–(549) 外还须严格超过 (598)。在 $b=1$ 时门槛中的系数随 $i$ 增大，$b>1$ 为素数幂时也至少有 $2^{-36+3i/8}$。使用 $a=1$ 时对 $b$ 无另一个条件。

## 2. 给每个 $b,e_1,e_2$ 的平方和

令 $H_i=800\cdot 2^i\log 2$，所以 $554\cdot2^i<H_i<555.5\cdot2^i$。固定 $\xi=(b,e_1,e_2)$，对 $H_i\le\log q<2H_i$ 取
$$
             S_\xi(q)=\sum_{p\text{ 符合 (586) 及 }\xi,q}1/t,
          \qquad J(b)=b/\varphi(b).
$$
两种轴序合在一起，每个 $t$ 至多一次。令 $u=b/e_1,v=b/e_2$。有
$$
              \sum_{q\text{ 在本段}}\frac{S_\xi(q)^2}{q}
                    \le\frac{19 J(b)^2}{H_i u v}.                  \tag{599}
$$

### 2.1 先筛两条线性式

固定 $q$，$2^{819}\le Y\le q$。取 [HARDY §2](HARDY.md) 的截断 $z=Y^{.47}$，筛 $m,2bqm+1$。对 $\ell\le z$，若 $\ell\mid2b$ 有一个根，否则有两个根，因为 $q>z$。与该处相同的 $\lambda_r$、误差和 $G$，现在可取
$$
                   G\ge(\log z)^2/(4J(b)).
$$
事实上，把 $W(z)=\sum_{m\le z}\tau(m)/m$ 按根基归组，先以全部正次幂系数之和放大局部一次幂系数。双根处该系数不大于 $h(\ell)$。单根处将该系数从 $(2\ell-1)/(\ell-1)^2$ 换成 $h(\ell)=1/(\ell-1)$，整个和至多损失因子 $\ell/(\ell-1)$。这是因为带 $\ell$ 的部分中其它素数的截断是 $z/\ell$，不带时是 $z$，所以同时放宽到后者所给的**局部比值**为上界。连 2 在内共损失至多 $2J(b)$，再用 $W(z)\ge\frac12\log^2 z$。

故素数对人数至多 $19 J(b)Y/\log^2Y$，包含 HARDY 中 $.001$ 的误差。要求 $t>q^{2/3}$ 且 $t\ge2^{819}$，同 (581) 部分求和得
$$
              S_\xi(q)\le19J(b)(1/\log^2 q+1/(2\log q))
                       <9.55 J(b)/H_i .                            \tag{600}
$$

### 2.2 再用一个数域模数

固定 $X$ 和 $\xi$。上述两种轴序均有 $b\mid M,\ u\mid M/h,\ v\mid M/g$。**这里用两族 $(b,u,v)$ 的 Dedekind zeta 的 GRH**，即 [SPLIT (3)](SPLIT.md) 的第二支。因为 $uv\varphi(b)\le X^{.4}$，$V=\log X\ge1419$，人数至多
$$
                      .60 X/(Vuv\varphi(b)).
$$
用 $\log(4dc)\le5+.4V$（这里 $d,c$ 暂按 SPLIT 的定义），$6.4(5+.4V)e^{-.1V}+.5e^{-V}<.01$。由 $1/(qt)\le2b/X$，又
$$
     \tfrac53 H_i\le V<5H_i,\qquad
     \sum_{j\text{ 可用}}\frac1{j\log2}
       \le \frac1{900}+\frac{\log3}{\log2}<1.6 .
$$
两端来自 $q^{5/3}<qtb\le X$ 和 $X<t^{5/2}$。将这个人数界对所涉 $j$ 求和，得 $\sum_q S_\xi(q)/q\le 1.92 J(b)/(uv)$。乘 (600) 即 (599)。这里只对固定的 $\xi$ 求人数，未把 GRH 误差乘以所有可能的小因子后再作逐颗估计。

## 3. 小因子之间的共同部分

先单独用 (598) 表中任一列 $a$，写 $w_\xi=a^{-\omega(b)}$，$K_i=2^{-r_a+\lambda_ai}$。以 $P_q$ 表示 (587) 对该列所选子表的值。对 $\xi$ 的各颗，由 $hg=qt n d$ 有
$$
      \sum_{p:q,\xi} A_p
       \le \frac{K_i}{\sqrt q}\frac{w_\xi I(d)}{n\sqrt d} S_\xi(q).
$$
在同一段 $q$ 上用 Cauchy、(599) 及 $n\sqrt{d}\sqrt{uv}=b\sqrt n$。对 (587) 的两个选择都用逐局部较大者，得到
$$
\begin{split}
 \sum_{q\text{ 在本段}} P_q^2
 &\le \frac{19 K_i^2}{H_i}
 \sum_{\xi,\xi'}
 \frac{w_\xi I(d)J(b)}{b\sqrt n}
 \frac{w_{\xi'} I(d')J(b')}{b'\sqrt{n'}}
 \prod_{\ell\mid(d,d')}
  \max\left(1,\frac{\ell^{v_\ell((e_1,e'_1)(e_2,e'_2))}}{I(\ell)}\right)\\
 &\le \frac{19 K_i^2}{H_i}
             \prod_{3\le\ell\le e^{H_i}}\mathcal L_\ell(a).
\end{split}                                                        \tag{601}
$$
取 $\xi$ 时有 $e_1,e_2\mid b<\sqrt t<e^{H_i}$，所以可将各奇素数的指数分别放宽至无穷，仅留 $v_\ell(b)\ge\max(v_\ell(e_1),v_\ell(e_2))$。乘积及以下局部和均只取素数。

### 3.1 局部级数

写 $z=\ell^{-1/2},\ J=(1-z^2)^{-1},\ I=I(\ell)$。$x=(x_1,x_2)$ 表示 $e_1,e_2$ 的 $\ell$ 指数向量，$D_x=\max(x_1,x_2),\ N_x=\min(x_1,x_2)$，对第二个向量 $y$ 记 $k(x,y)=\min(x_1,y_1)+\min(x_2,y_2)$。置
$$
 \begin{split}
 W&=\sum_{x\ne0}z^{2D_x+N_x},\\
 Y_j&=\sum_{\substack{x,y\ne0\\\mathbf1_{k(x,y)>0}=j}}
      z^{2\max(x_1,y_1)+2\max(x_2,y_2)-N_x-N_y}\quad(j=0,1),\\
 A&=z^2 J^2,\qquad B=J^2 I W,\\
 \mathcal L_\ell(a)&=1+\frac{2(A+B)}a+
       \frac{A^2+2AB+J^4 I^2(Y_0+Y_1/I)}{a^2}.
 \end{split}                                                       \tag{602}
$$
当 $x=0$ 时，和去 $v_\ell(b)$ 的贡献为 $1+A/a$。当 $x\ne0$ 时，$\sum_{r\ge D_x}J\ell^{-r}/a=J^2 z^{2D_x}/a$。两边非零的乘积中，$k=0$ 用 1，$k>0$ 用 $\ell^k/I$。由 $D_x+N_x=x_1+x_2$ 即得到所列幂次。尤其不能在两个不同轴共享一个素数的情形直接把共同 inflation 除去。

在 $\ell>31$ 有 $I=2$，$W$ 的二次项为 $2z^2$，$Y_1$ 为 $3z^2$，$Y_0$ 无二次项。于是
$$
                \rho_a=[z^2]\mathcal L_\ell(a)=10/a+6/a^2.           \tag{603}
$$
小素数 $\ell\le31$ 在下段另取 $I=4/3$。

### 3.2 有理数的全乘积界

用 [layershape.py](code/layershape.py) 作下列有限求和，检查方式见 §5。对 $W,Y_0,Y_1$ 均保留 $D_x,D_y\le20$。幂次总是至少 $2\max(D_x,D_y)$，单向量时至少 $2D_x$。这里 $\max(x_1,y_1)+\max(x_2,y_2)\ge\max(D_x,D_y)+\max(N_x,N_y)$。故截断后 $W$ 和 $Y_0+Y_1/I$ 可分别增加
$$
                         2\cdot22^4 z^{42}.
$$
因为 $s=\max(D_x,D_y)$ 的非负系数数目至多 $(s+1)^4$，从 $s\ge21$ 起连续上界比至多 $(23/22)^4/3<1/2$。将这两个上界代入 (602)，得 $1+U/a+V'/a^2$。$z\le1/100$ 时由幂级数系数非负，在右端点核得
$$
              U\le10z^2+5z^3,\qquad V'\le6z^2+9z^3\quad (I=2).
$$
因此对 $\ell>10000$，$\log\mathcal L_\ell(a)+\rho_a\log(1-1/\ell)$ 的和在任意截断下均至多 $(5/a+9/a^2)/50$，这里 $\sum_{n>10000}n^{-3/2}\le1/50$。加上所有不超过 10000 的奇素数，并在 [ANGLEMEAN §4.1](ANGLEMEAN.md) 使用 $\prod_{3\le\ell\le y}(1-1/\ell)^{-1}\le2\log y$，得
$$
       \prod_{3\le\ell\le e^{H_i}}\mathcal L_\ell(a)
                                \le e^{s_a}(2H_i)^{\rho_a},
 \qquad
\begin{array}{c|rrrrrrr}
 a&1&2&4&8&16&32&64\\\hline
 1000s_a&0&1227&1556&1034&560&279&136
\end{array}                                                        \tag{604}
$$
所有上整均同向。特别地，$s_1=0$ 是把已核的非正和放宽至 0，此处小素数不能任意略去。

## 4. 价格相加

令 $\Delta_a=1-2\lambda_a-\rho_a$，依次是 $1,1/2,3/8,5/32,29/128,93/512,189/2048$。由 (601) 及 (604)，每列合计
$$
        P^2\le
        2^{-2r_a}\frac{19}{554}
          \frac{e^{s_a}1111^{\rho_a}}{1-2^{-\Delta_a}}
          \le 2^{-56}.                                             \tag{605}
$$
第二步可用 $19/554<2^{-4},\ 1111<2^{81/8}$ 及几何因子上界 $1+1/(.69\Delta_a)$，按整数次幂向上取整。对每列用 (588) 即至多 $2^{-27}+2^{-80}$。

$b=1$ 的特别一行另取 [HARDY (578)](HARDY.md) 的上界。由 (581)，$\sum 1/t\le6.53/H_i$。这里仅用第一族 $(1,1,1)$ 的 Dedekind zeta 的 RH，由 [DYADIC (121)](DYADIC.md) 对 $k=800\cdot2^i,\ldots,1600\cdot2^i-1$ 求和，得每段 $\sum1/q\le1.01(\log2+1/800)<.71$。故
$$
      \|M\|_2^2\le 2^{-44}(.71)(6.53/554)^2\sum_{i\ge0}2^{-i/4}
                    <2^{-54}
$$
（几何和小于 7）。在首次到达时只付 $2^{-27}+2^{-167}$。

从 (542) 及上述八种检验依次选取尚未收费者，在同一个 $f$ 上相加。对原 (543) 保留其取整前的界：
$$
        \frac{1.415}{2\cdot2047^2}
           +8\cdot2^{-27}+7\cdot2^{-80}+2^{-167}
                            <2^{-22}.                              \tag{606}
$$
所以 [FRONT (550a)](FRONT.md) 的所有额度均保持不变。

## 5. 核验与重放

~~~sh
python3 -I -B -S code/layershape.py | cmp - code/receipts/layershape.txt
~~~

[收据](code/receipts/layershape.txt) 逐项核 $D_x,D_y\le20$ 的 193600 个非零向量对，其中 800 个 $k=0$。对奇素数至 10000，$z$ 取 $10^{-9}$ 单位的严格上端，$U,V'$ 各上整至 $10^{-10}$。每个局部对数用 $1\le t<2$ 上 $2\operatorname{atanh}((t-1)/(t+1))$ 的前十二项，加已去掉的 $\lfloor\log_2\mathcal L\rfloor$ 个 $\log2$，总舍入与尾项上补 $10^{-8}$，因 $t$ 的自变量至多 $1/3$，去掉的二次幂指数至多 10。负项用 $\log(1-1/\ell)\le-1/\ell-1/(2\ell^2)$。局部对数差再上整至 $10^{-8}$。另对 $b\le39$ 的 159 个奇三元组逐对核 (601) 的两个分支，共 25281 组，其中 1324 组第一种权更大。实际真素数前缀的形状检查同 [TWOINDICES §4](TWOINDICES.md)，不从空样本推频率。
