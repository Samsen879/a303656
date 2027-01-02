# 在同一批素数上同时使用两条轴的容量

## 1. 范围和付款（P-GRH-141 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [BLEND (336)](BLEND.md) 的原 schedule C，每次固定 parity、每颗预先指定一个目标，新旧全体使用同一历史。本篇新增部分不用 GRH，接回 (336) 时只沿用该处的 GRH 及各次使用点。下面的计算适用于每个有限截断。

取 $p>2^{39}$ 的惰性素数，令 $h,g,D,n,k,C,q,a,Q,r,B,Y,J_p,m_p,\theta_p$ 如 [AXISMASS §1](AXISMASS.md)。特别是 $D=[h,g]$，$q=P^+(D)$，$Q=q^a\Vert D$，$r=D/Q$，$Y=2^B\le D<2Y$。将含完整 $Q$ 的一轴排在前，两轴都含时自选其一。沿用 [LOWPOWER §2](LOWPOWER.md)
$$
  Qx=q^a w\xi,\quad q^{a-b} y=q^{a-b} w\zeta,\qquad
  w=(x,y),\quad r=[x,y]=w\xi\zeta,\quad k=q^b\xi\zeta,
  \quad k_0=\xi\zeta,\qquad s=q^b\xi .
$$

令 $B\ge512$，$Q\ge r$。$C m_p<1$ 的非零型已由 (2087) 付款。其余非零型及零型用
$$
 c_p=\begin{cases}
       \theta_p^{1/4}&\text{非零型},\\
       k_0^{1/4}/(5m_p)&\text{零型}.
     \end{cases}
$$
非零型允许直接取 $c_p=1$。允许在 (336) 删去满足下式的标签，新增范数合计 $<2^{-32}$，与 (2113) 等仍合在原 $.0000011$ 以内。
$$
 \boxed{\qquad
      \left(\frac{B c_p}{J_p}\right)^2\le
      \frac{Q^{\,2-1/a}(a/3)^{17/3}}{2^H B^l Y^{4/3}},
           \qquad (H,l)=(88,8)\ \text{或}\ (100,7).
       \qquad}                                                     \tag{2122}
$$
两次都通过时任选一次。每颗仍只作一次付款。

特别地，$J_p\ge B$，故全部非零型、以及 $5m_p\ge k_0^{1/4}$ 的零型有如下无需 $C$ 上限的充分条件：
$$
 \boxed{\quad Q^{\,2-1/a}(a/3)^{17/3}\ \ge\
         \min(2^{88} B^8,2^{100} B^7) Y^{4/3},\qquad B\ge512 .\quad} \tag{2123}
$$
它自动给 $Q\ge r$，因为 $a<B$。相对于 [AXISMASS (2088)](AXISMASS.md)，主指数相同，对数损失由 $B^{22}$ 降至两项中较小者，还可利用幂次 $a$。零型的补偿因子用的是 $k_0$，不能直接照搬 (2087) 的 $\zeta$。

## 2. 跨多个窗和幂次的两种容量

固定一个 $(H,l)$。把 $B$ 按 $L\le B<2L$ 合在一起，$L=2^j,\ j\ge9$。固定 $q$，记
$$
 A=2L/\lg q,\qquad i=(x,y),\qquad t_i(d)=((w,d)/d)^{1/4}
                       \quad(d\mid r).
$$
非空时 $1\le a<A$，每个 $i$ 允许不同的 $a,b$，亦允许不同轴序。在这一组实际使用的标签上定义
$$
 H_i=\sum_{p:i}\zeta\,\frac{\ln p}{D},\qquad
 L_i=\sum_{p:i}s\,\frac{\ln p}{D}.
$$
这里的下标 $i$ 固定了 $x,y$，没有固定 $s$。有
$$
             \sum_{i:x\ {\rm fixed}} H_i\le12A,\qquad
             \sum_{i:y\ {\rm fixed}} L_i\le12A.                    \tag{2124}
$$
确实，分别固定 $a$、$a-b$ 后，同一实际轴阶 $F$ 为 $q^a x$、$q^{a-b}y$。相应每一项都等于 $(\ln p)/F$。这些互异素数同时落在 $(9^F-1)(25^F-1)$ 的素因子中，每组和小于 $\ln225<6$。后式中 $a-b$ 可为零，但有至多 $A+1\le2A$ 种值。尤其后式无需按 $a$ 再付一遍，轴序也不用另付。

由 (2093) 的证明保留 $v=(w,d)$ 得
$$
        \sqrt{W_p(d)}\le5m_p c_p t_i(d).                           \tag{2125}
$$
零型用 $W_p(d)\le1$ 及 $d/(w,d)\mid k_0$。对非零型这里只用 $C m_p\ge1$ 的部分。置
$$
 M_i=\frac{H_i^{1/3}L_i^{2/3}}{x\zeta^{2/3}},\qquad
 V_i=\sum_{p:i}\frac{5m_p c_p}{D}.
$$
由 (2122) 和 $J_p\le\ln p/.69$，
$$
 V_i\le
      \frac{10}{.69}
      \frac{(A/3)^{17/6}}{2^{H/2}\sqrt q\,L^{1+l/2}}\ M_i.          \tag{2126}
$$
这里 $m_p=(k^2/D)^{1/3}$，$Q=D/r$，$5(D/Y)^{2/3}<10$。剩下的和按 Hölder 为
$$
 \sum_{p:i}\frac{k^{2/3}}r\frac{\ln p}{D}
   =\frac1{x\zeta^{2/3}}\sum_{p:i}
       \left(\zeta\frac{\ln p}{D}\right)^{1/3}
       \left(s\frac{\ln p}{D}\right)^{2/3}
   \le M_i .
$$

## 3. 低位核的行和与两次求和

令 $I(\ell)=4/3$ 对奇素数 $\ell\le31$，否则为 2，乘性扩展到整数根基。写
$$
 K_{ij}=I([r_i,r_j])\,d\,t_i(d)t_j(d),\qquad d=(r_i,r_j).
$$
由 [TOPPAIR (773)](TOPPAIR.md)，当前 $L,q$ 的平方价（含 $\kappa_q$）至多 $(4/3)\sum_{i,j}K_{ij} V_iV_j$。含对角以及一切不同幂次之间的交叉项。

为了估计 $\mathcal E=\sum_{i,j}K_{ij}M_iM_j$，给所有 $i=(x,y)$ 取权
$$
             f_i=\frac1{r_i\xi_i^{1/4}},\qquad
             C_i=\frac1{f_i}\sum_j K_{ij}f_j .
$$
行和可放大到 $x_j,y_j$ 质因子全为奇素数 $<q$ 的一切正整数对。第一步只用 $2M_iM_j\le M_i^2 f_j/f_i+M_j^2 f_i/f_j$。设 $Z(x)=3^{\omega(x)}$，第二步用 Hölder，给出
$$
 \begin{split}
  \mathcal E&\le\sum_i C_i M_i^2\\
   &\le\left(\sum_i H_i Z(x)/x\right)^{2/3}
       \left(\sum_i L_i^4 C_i^3/(r_i^4 Z(x)^2)\right)^{1/3} .       \tag{2127}
 \end{split}
$$
这一步要先消去双和。直接对有序对使用一次三次 Hölder 不会产生 (2127) 的两个单变量容量。

对奇素数 $\ell<q$ 记 $z=1/\ell,\ t=z^{1/4},\ u=v_\ell(x),\ v=v_\ell(y)$，$m=\max(u,v),\ h=\min(u,v)$。定义
$$
 \begin{split}
 F_\ell(m,h)
 &=\sum_{j\ge0} I(\ell)^{\mathbf1_{m+j>0}} z^{(j-m)_+}
      t^{(d-h)_+}
     \sum_{b'=0}^j t^{(d-b')_+}
            (1+\mathbf1_{b'<j}\,t^{j-b'}),\qquad d=\min(m,j),\\
 U_\ell&=\sum_{v\ge0} z^v
       \sup_{u\ge0}
       \frac{F_\ell(\max(u,v),\min(u,v))^3\,t^{(u-v)_+}}
            {9^{\mathbf1_{u>0}}}.                                  \tag{2128}
 \end{split}
$$
在 $F_\ell$ 中 $j$ 是第二个周期的局部指数，$b'$ 是第二个 $w$ 的指数。若 $b'<j$，余下指数全给第二个 $\zeta$ 或全给第二个 $\xi$，两项权重分别是 $1,t^{j-b'}$。因此
$$
 C_i\le r_i\xi_i^{1/4}\prod_{\ell<q,\ \ell>2}F_\ell(m,h),\qquad
 \sum_y\sup_x\frac{C_i^3}{r_i^4 Z(x)^2}\le\prod_{\ell<q,\ \ell>2} U_\ell .
$$
这些以及后文的局部乘积都只取素数。后一不等式的 $\ell$ 因子使用
$\ell^{3(u-v)_+/4-m}=z^v t^{(u-v)_+}$，各个 $u$ 独立放大。由 (2124)，固定 $y$ 时 $\sum L_i^4\le(12A)^4$，固定 $x$ 时 $\sum H_i\le12A$。令 $P(q)=\prod_{2<\ell<q}(1-1/\ell)^{-1}$。由 $\sum_x Z(x)/x\le P(q)^3$ 得
$$
       \mathcal E\le (12A)^2 P(q)^2
                    \left(\prod_{2<\ell<q} U_\ell\right)^{1/3}
             \le (12A)^2 2^{13}(1.1\lg q)^{26/3}.                  \tag{2129}
$$
末步用下节的乘积上界及 $P(q)\le1.1\lg q$。后者对 $q\ge149$ 由 [EARLY (66) 后](EARLY.md) 的 $\exp(.30)\ln q$ 界，对更小的 $q$ 用脚本逐素数核到 $1.1\lfloor\lg q\rfloor$。

## 4. 三次乘积的显式余项

要证
$$
                \prod_{2<\ell<q} U_\ell\le 2^{39}P(q)^{20}.         \tag{2130}
$$
以下所有幂级数都用非负项。定义
$$
 \begin{gathered}
 J_j=1+\sum_{b'=1}^j(t^{b'}+t^{2b'}),\quad
 G=\frac1{1-t}+\frac{t^2}{1-t^2},\quad
 T=\frac z{1-z}\left(\frac1{1-z}+1+\frac{2t}{1-t}\right),\\
 P_v=I(\ell)\,[G(v+1/(1-t))+T].
 \end{gathered}
$$
由 (2128) 直接得
$$
 \begin{split}
 F_\ell(0,0)&=1+I(\ell)\frac z{1-z}
                 \left(1+\frac1{1-z}+\frac t{1-zt}\right),\\
 F_\ell(m,h)&\le I(\ell)\left(
          \sum_{j=0}^m t^{(j-h)_+}J_j+t^{m-h}T\right)
                           \quad(m>0),\\
 F_\ell(m,h)&\le P_h\quad(m\ge0).                                  \tag{2131}
 \end{split}
$$
确实 $j\le m$ 时内和为 $J_j\le G$，$j>m$ 时至多 $j-m+1+2t/(1-t)$。最后一式对 $m=0$ 也可由把首项放大到 $I(\ell)$ 看出。

对 $\ell\le4096$ 取 $k=24,8,4$，分界依次在 $\ell\le31,\ 31<\ell\le100,\ \ell>100$。对 $v<k$，(2128) 的上确界按 $0\le u<k$ 逐个用 (2131) 上界，其余只用 $P_v^3t^{k-v}/9$。$v\ge k$ 的合计至多
$$
        z^k P_k^3\left(1-z((k+2)/(k+1))^3\right)^{-1}
$$
因 $P_v$ 是仿射式，截距不小于斜率。[cubicmass.py](code/cubicmass.py) 把 $t$ 上整到 $2^{-32}$ 的网格，其后用有理数。逐素数把上述 $U_\ell$ 上界乘 $(1-z)^{20}$，若小于 1 则取 1。累乘每步向上取整到 $2^{-64}$ 的网格。结果乘 $2^{64}$ 为 $132094272715769422316808<2^{77}$，同时控制每个部分积。

对 $\ell>4096$，$t<1/8$。用 (2131) 得
$$
 G\le1+2t,\quad P_v\le2+6t+(2+4t)v,\qquad
 F_\ell(0,0)^3\le (1+z(4+3t))^3\le 1+z(12+10t).
$$
所有系数余项的界都可先去掉常数项、除以第一个 $t$ 或 $z$ 的幂，再在 $t=1/8$ 代入非负幂级数。$v=0,\ u>0$ 项至多 $t(2+6t)^3/9<1$。$v=1$ 的上确界至多
$\max((2+6t)^3,(4+10t)^3/9)\le8+103t$。其余 $v\ge2$ 总共至多 $2z^2(6+14t)^3\le1024z^2\le2tz$。因此 $U_\ell(1-z)^{20}\le1+128tz$。按 (2101) 证明中的二进窗对每个 $j\ge12$ 用 $\sum_{2^j<\ell\le2^{j+1}}1/\ell\le2/j$，尾积的自然对数至多
$$
             \frac{128}{6\cdot8}\frac{1}{1-.85}<26\cdot .69 .
$$
这里 $2^{-1/4}<.85$。结合小素数得 (2130)。

## 5. 合回原历史

把 (2129) 代入 (2126) 的平方价，按不同的 $q$ 直接相加。由于 $A=2L/\lg q$，
$$
 \sum_{q\le 2^{2L}} A^{2+17/3}(\lg q)^{26/3}/q
       \le (2L)^{23/3}\sum_{q\le 2^{2L}}(\lg q)/q
       \le (2L)^{23/3}\cdot 2.01L .
$$
末式为 [EARLY (65)](EARLY.md)，含 2 只会增大。故本带平方价
$$
 E_L\le \tfrac43(10/.69)^2\,12^2\,2^{13}(1.1)^{26/3}
       2^2(2/3)^{17/3}\cdot 2.01\cdot 2^{-H} L^{20/3-l}
       \le 2^{30-H} L^{20/3-l}.                                    \tag{2132}
$$
这里按 $q$ 加的是平方价，只有按 $L$、按两种标签合并时用范数三角不等式。由 $2^{-1/6}<.9$ 和 $2^{-2/3}<2/3$，总范数
$$
       \le 2^{-35}\,10/\sqrt8+2^{-29}\,3/64
       <2^{-32}.
$$
而 $.000001096261885+2\cdot2^{-34}+3\cdot2^{-40}+2^{-42}+2^{-32}<.0000011$，仍在 (336) 原价之内。所有估计对先选的实际目标和其任何子表有效。

## 6. 起点与重放

若 $B\ge2^j,\ j\ge9$，对所有 $a\ge a_0$ 及下表给出的 $a_0$，(2123) 的一个充分条件是 $Q\ge D^\lambda$，其中
$$
 \lambda=
   \frac{4/3+2^{-j}
     \big(\min(88+8j,100+7j)-\tfrac{17}3\lfloor\lg(a_0/3)\rfloor\big)}
        {2-1/a_0} .                                                 \tag{2133}
$$
这是代入 $D\ge Y$，并使用对表内 $a_0$ 有 $(H+l\lg t-(17/3)\lfloor\lg(a_0/3)\rfloor)/t$ 在 $t\ge512$ 递减。表中取向上六位。与 (2114) 可取较小的充分指数。

|$a_0$ 与 $j$|9|10|12|16|20|24|
|---|---:|---:|---:|---:|---:|---:|
|3|.987500|.898438|.826954|.801941|.800138|.800010|
|4|.940477|.855655|.787575|.763754|.762036|.761914|
|5|.914352|.831887|.765698|.742538|.740868|.740750|
|6|.891691|.813743|.751021|.728991|.727395|.727282|
|8|.871875|.795660|.734332|.712791|.711231|.711120|
|16|.838038|.767138|.709930|.689753|.688285|.688180|
|32|.819114|.752150|.697959|.678761|.677357|.677257|
|64|.807087|.743439|.691766|.673372|.672021|.671924|

~~~sh
python3 -I -B -S code/cubicmass.py | cmp - code/receipts/cubicmass.txt
~~~

除 (2130)、(2132)、(2133) 的计算，程序另对七个素数的共 315 个局部行，直接求和到第二个指数 22，核 (2131) 上界。对 $7\le p\le400000$ 的 13040 颗 $Q\ge r$ 的惰性素数检查两轴阶分解并用 $.69\lfloor\lg p\rfloor$ 代 $\ln p$ 核 (2124) 的实际下整样本，含 12582 个第一轴组和 12552 个第二轴组。其中 407 个第二轴组同时有不同的 $(a,x)$。这些有限检查不控制 (2122) 未通过的标签。
