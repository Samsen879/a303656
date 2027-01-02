# 把算术输入移到互不相交的远端同余类

## 1. 只读两个互逆类（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [FARPRIMES (3540)–(3542)](FARPRIMES.md) 的 $J,X,n,w$，增加奇数 $m$，$n\mid m\le X$，以及模 $m$ 的单位 $a\equiv1\bmod n$。把 (3539) 换为只用第二族
$$
      \mathbb Q(i,\zeta_m,9^{1/t},25^{1/t}),\qquad 1<t\mid n ,
                       \quad\text{即 }(m,t,t).                       \tag{3557}
$$
其它参数仍按 (3541)，其中 $d$ **换成** $\varphi(m)$，$s$ 仍为 $\tau(n)-1$。令
$$
                     \mathcal B=\{a,a^{-1}\}\pmod m .
$$
只给 (3542) 中模 $m$ 落入 $\mathcal B$ 的惰性素数的 $b(r)$；计算 (3544) 时求和也只过这些位置。那么 (3546) 对每个 $5<p\le X$、模 $m$ 落入 $\mathcal B$ 的惰性素数仍成立，误差仍小于 $X^{-8}$。(3556) 同样限于这些类。若 $a=a^{-1}$，只取一份。

**证明。** 在 FARPRIMES §3.1 中，以 $V_t=\ker(U_m\to U_t)$ 代替原核，$k_t=\varphi(m)/\varphi(t)$。在每份差中把系数 $1/(2k_t)$ 换为
$$
            \frac1{2k_t}\sum_{b\in\mathcal B}\overline{\chi(b)} .
                                                                    \tag{3558}
$$
因逆闭，此系数是实数。因此 (3548) 仍是带符号的实测度，负对数处系数仍为正对数处的共轭。在 $p\equiv1\bmod t$ 时，$p\nmid30m$，正交性现在恰留 $\mathcal B$；从而 (3549) 中的 $p\equiv1\bmod n$ 换成 $p\bmod m\in\mathcal B$，平方消去不变。导子界为 $d_t\ln(900mt^3)\le5d_tJ$。局部秩仍用 $2\sum k_t d_t=2ds$，(3552) 不增大常数。其它地方按绝对权计的 $5nJ,n\ln p$、(3553) 首式及 (3551) 每个误差矩阵元上界最多乘 2。$N\le X^{9/4}$，$2^{13}X^{-13+9/4}<X^{-10}$，$8Nn(45J+1)2\cdot4^{-16J+1}<X^{-14}$，$2(5nJ+20nh e^{5h/2})<X^{43}$。坏素数平方至多 $(30m)^2<X^{112}$。故 (3554)–(3556) 原样成立。

## 2. 每个素数最多读一位

给任意整数 $b\ge1$ 和任意起始参数 $H_0\ge1$（整数）。按递增 $p$，同一 $p$ 按递增 $n$，同一 $n$ 先后取两个轴，列出
$$
        p>5\text{ 惰性素数},\qquad
        M_p=(p-1)/2,\qquad n=\ell^a\mid M_p,\ a\ge1,\quad
          w=(1,0),(0,1).
$$
$\ell$ 为素数。令 $i=1,2,\ldots$ 为这一序列的下标。每次从头取满足下式的最小整数 $u_i\ge0$，
$$
 \begin{split}
    m_i&=3^{u_i} M_p
            \prod_{3\le l<p,\ l\ {\rm prime}} l,\qquad
                J_i=\lceil\ln m_i\rceil ,\\
    J_i&\ge\max\{128,\ 2^{2(b+i+36)},\ 2^{2n},\
                      H_{i-1}+\lceil\ln p\rceil+2\}.
 \end{split}                                                        \tag{3559}
$$
以 $J=J_i,\ m=m_i,\ B=12h$ 取 §1 的参数，记 $H_i=NB$。定义 $\mathcal R_i$ 为 (3542) 中惰性且
$r\equiv p$ 或 $p^{-1}\bmod m_i$ 的素数，$\mathcal R=\bigcup_i\mathcal R_i$。**整个集合只用位置，不读阶。** 这些都是有限步指定的整数、区间与素数检验。若要避免比较整数与 $\mathrm e^j$ 是否相等，对 $j\in\mathbb N_{>0}$，积分 $\int_0^j e^t t^k(j-t)^k\,dt/k!$ 严格为正而随 $k$ 趋零。逐次分部后它是 $1,e^j$ 的整系数线性组合，因为两端的各阶导数除以 $k!$ 都是整数。故 $e^j$ 不是有理数。用指数级数上下界逐次比较即停。

**结论。** 集合 $\mathcal R$ 有下列性质。

1. 各 $\mathcal R_i$ 两两不交。$r\in\mathcal R_i$ 时 $n\le\ln\ln r$，并且
$$
               M_r=M_p L,\qquad
                l\mid L,\ l\text{ 素数}\ \Longrightarrow\ l\ge p .  \tag{3560}
$$
2. 有确定的稀疏度
$$
 \boxed{\qquad
       \sum_{r\in\mathcal R}\frac{\ln r}{r(\ln\ln r)^3}<2^{-b},
       \qquad
       \#\{r\in\mathcal R:r\le x\}
           \le 2^{32}\frac{x(\ln\ln x)^3}{(\ln x)^2}
                      \quad (x\ge e^{128}) .
       \qquad}                                                      \tag{3561}
$$
特别地倒数和也小于 $2^{-b}$。这两项不需 GRH。
3. 在 (3557) 对 (3559) 给出的各组参数的 GRH 下，只给每个 $r\in\mathcal R_i$ 这一个位
$$
                \mathbf1_{\{n\mid M_r/\operatorname{ord}_r(9)\}}
           \quad\text{或}\quad
                \mathbf1_{\{n\mid M_r/\operatorname{ord}_r(25)\}}
                                                                    \tag{3562}
$$
（按该 $i$ 的轴取其一），就可恢复每个 $p>5$ 的惰性素数的两个真阶。输入条件 $n\le\ln\ln r$ 是对**所问的分母**；不要求 $r$ 处的实际指标也这么小。

**第 1 项。** $112J_i\le\ln r<H_i$ 且 $J_{i+1}\ge H_i+2$，故没有重复，$n\le\ln J_i$。$p$ 为模 $m_i$ 的单位，$p,p^{-1}$ 均为模 $M_p$ 的 1，对每个奇素数 $l<p$ 都不是模 $lM_p$ 的 1，因为 $lM_p\mid m_i$ 且 $p-1=2M_p$。$M_r$ 为奇数，得 (3560)。

**第 3 项。** 设 $Y_i(p)$ 是 §1 的 (3546) 以位 (3562) 得到的预测。$p$ 落在指定的类中，$p\nmid30m_i$。每个 $p$、每个轴，置
$$
    \widehat e_p(\ell,w)=\sum_{1\le a\le v_\ell(M_p)}
                 \left\lfloor\frac{Y_i(p)+1}{\ell^a}+\frac12\right\rfloor ,
       \qquad
    \widehat h_p(w)= M_p\prod_{\ell\mid M_p}\ell^{-\widehat e_p(\ell,w)}.
                                                                    \tag{3563}
$$
这里 $i$ 随 $p,\ell^a,w$ 改变。由 §1 及奇数 $n$ 下 (3540) 的平方不变性，逐个被加项都精确等于对应的指标整除位。故 $\widehat h_p(1,0)=\operatorname{ord}_p9,\ \widehat h_p(0,1)=\operatorname{ord}_p25$。

## 3. 稀疏度的显式界

已查 [基线 P135，WINDOWS §2.1](../n-tail-20261213/WINDOWS.md)、[CUBICREAD (3503)](CUBICREAD.md)。先对 $Y\ge e^{100J}$ 的 $[Y,2Y)$，同一组 $J,m$ 和任一模 $m$ 的单位类，素数数目至多
$$
                         \frac{9Y}{\varphi(m)\ln Y}.                \tag{3564}
$$
用 $z=Y^{1/8}$，在等差数列坐标上筛 $l\le z,\ l\nmid m$，每颗 $l$ 禁一类。由 (3503) 的平方展开（$k=1$，原始区间长 $Y/m$）上界为 $Y/(mG)+z^4$，其中
$$
 G=\sum_{\substack{a\le z,\ (a,m)=1\\ a\ {\rm squarefree}}}
                  \frac1{\varphi(a)}
     \ \ge\ \sum_{\substack{v\le z\\(v,m)=1}}\frac1v
     \ \ge\ \frac{\varphi(m)}m\ln z .
$$
第一个不等式把 $v$ 按根基分组再放开幂次，第二个按 $v$ 中支撑在 $m$ 的部分放开几何级数，使用 $\sum_{v\le z}1/v\ge\ln z$。$m\le e^J\le Y^{1/100}$，故 $\sqrt Y\le Y/(\varphi(m)\ln Y)$，得 (3564)。

每个对数区间长 $10h$，可从左端起用至多 $16h$ 个二进区间覆盖。在每个二进区间，由 (3564) 计两类，$\sum \ln r/r\le36/\varphi(m)$。因此对第 $i$ 组全部 $u$，
$$
     \sum_{r\in\mathcal R_i}\frac{\ln r}r
                     \le576h N/\varphi(m)<2^{26}sJ^2 .              \tag{3565}
$$
若只取 $u\le\sqrt N$，右边还可除以 $\sqrt N$。奇数 $m$ 有 $\varphi(m)\ge\sqrt m$，逐素数看 $(l-1)^2\ge l$ 即得。于是 $\ln N\ge(J-1)/2$。在 $u>\sqrt N$ 时 $\ln\ln r\ge(\ln N)/2\ge J/5$。用 $s\le n\le\ln J\le\sqrt J$、$1/\sqrt N\le1/J^3$，第 $i$ 组的 (3561) 左和小于
$$
            2^{26}sJ^2(1+125)/J^3\le 2^{33}/\sqrt J <2^{-b-i}.
$$
又 $\ln r/(\ln\ln r)^3>1$，这证明第一式及倒数和的界。

若 $[Y,2Y)$ 命中某个组，则仅此一个组，$Y\ge e^{100J}$，$y=\ln Y\le H<2^{20}\varphi(m)sJ^2$。用 $y/(\ln y)^3$ 的递增性和 $\ln H\ge J/3$，得到
$$
         y/(\ln y)^3\le H/(\ln H)^3 < 2^{25}\varphi(m).
$$
故 (3564) 计两类后，$[Y,2Y)$ 中至多 $2^{30}Y(\ln\ln Y)^3/(\ln Y)^2$ 颗。在 $r>\sqrt x$ 的连续二进区间取 $Y=x/2,x/4,\ldots$，最末一次可越过 $\sqrt x$，此时 $\ln Y\ge(\ln x)/2-\ln 2$。下面用直接留量：两类的系数实际可取 $18\cdot 27\cdot2^{20}<2^{29}$，且 $(1/2-\ln2/128)^{-2}<5$。所有 $Y$ 之和至多 $x$。连同 $r\le\sqrt x$ 的至多 $\sqrt x$ 颗，及 $r=x$ 可能单独一颗，仍小于 (3561) 的第二式。

## 4. 单一算术输入的稀疏版本（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用 [REPORT §§2–4](REPORT.md) 与 [USEFIELDS](USEFIELDS.md) 对 (3507) 全部列出的调用，另用 §1 的第二族 (3557) 在 (3559) 的 $m_i$ 和每个 $1<t\mid n$。参数 $b,H_0$ 任取一次。用 (3562) 作为**全部**需知的阶信息。取
$$
   \widehat h_p=\widehat h_p(1,0),\qquad
   \widehat g_p=\widehat h_p(0,1)
$$
并从 REPORT §3.1.1 开始，在 $\mathfrak G_{\rm ax},\mathfrak R_{\rm cut}$ 和减项的 $q,r,\kappa_q,I(r),C,L_j(C)$ 中都用这两个数代入。$p,M,j,X=2^j$ 等位置数据沿用 REPORT（此处 $X$ 不指 §1 的 $e^J$）。用上帽表示代入后的量。要求
$$
  \boxed{\qquad
     \mathbf S_{\rm thin}:\qquad
       \sqrt{\widehat{\mathfrak G}_{\rm ax}}+
        \left(\widehat{\mathfrak R}_{\rm cut}-
          5\sum_{p>2^{256}}\frac{\widehat\kappa_{\widehat q}
               I(\widehat r)L_j(\widehat C)}{M}\right)
                           \le .101495495339 .
       \qquad}                                                      \tag{3566}
$$
括号按逐项合并的非负和解释。由 (3563)，在所述 GRH 下此条件与 (3507) **等价**。一旦有一组 $b,H_0$ 的真输入满足 (3566)，即得 (12)、(N)、LP，再加 A2、V 得 REPORT §3.1 的密度结论。没有另加固定密度证书或更换 schedule。只用 (3562) 即可，桥段与远段不另读各 $p$ 上的真阶。有限截断涉及的每一个 $i$ 都只要求有限项。

**仍未证。** (3561) 的少量输入也足以有很大影响。对一个 $r$，(3544) 乘的是 $\ln r/\sqrt r$，并且要取整个矩阵的中间特征值。把稀疏集合的倒数和当作 (3566) 左边的上界没有根据。这种改写不缩短实际计算。

## 5. 有限核验

~~~bash
python3 -I -B -S code/thinread.py | cmp - code/receipts/thinread.txt
~~~

程序核对 (3558) 中角色限制的代表、逆类的实性和正交性。14 个奇模数、13778 项投影，其中选类时单元集合 102 次、双元集合 470 次。对 $p<120$ 用基础模数验 388 处 (3560) 同余；$5<p\le25000$ 的全部惰性素数以 7214 个分裂位核对 (3563) 的 2776 个轴阶，和 fibrekit 一致。另以有理数核 (3564) 的两个调和和不等式 64 组及 (3561) 的常数。并未枚举 (3559) 的大素数表。
