# 两条真幂曲线只能有同一个最高权分母

本篇 $D$ 再次表示周期。用 [P887](CONTACT_LENGTH.md) 给出的低次曲线比较两次对数逼近。对小 Mahler 量的关系，把 [P862](MIXED_STRIP.md) 中的次数上限从约 $D^{3/5}/T^{1/5}$ 提到约 $D^{2/3}/T^{1/3}$ 时，出现了一个新的必要条件。每段 $[3^K,3^{2K})$ 至多要查**两个**逼近 $\ln3/\ln5$ 的分数。进一步比较低次曲线在两个周期上的共同原像，能同时限制周期的两个指数。两分母行列式比较由只读研究提出。

## 1. 参数及第二条曲线（P-NTAIL-888 · PROVED）

令 $A=(9,25)$，整数 $K\ge3^{16}$，$3^K\le D<3^{2K}$ 为整数。按 [P843](DEGREE_DESCENT.md) 记
$$
  P_D=\prod_{\substack{p>5,\ p\equiv3\bmod4\\D_p=D}}
          p^{\min_{x\in\{9,25\}}v_p(x^D-1)},\quad
     D_p=[h_p,g_p],\qquad z_D=\frac{\ln P_D}{D\ln25}.
$$
假设 $z_D\ge K^{-3}$，有本原有理不可约整式 $C$ 满足
$$
   C(A^D)=0,\qquad d=\deg C,\qquad
 T=1+h_0(C)+\ln(2d)\le D^{1/4},\qquad
                      d^3 T\le D^2/K^{100}.                      \tag{CD1}
$$
记 $M=(d^2 T)^{1/3}$。则有另一条过 $A^D$ 的本原有理不可约曲线 $S$，满足
$$
 \boxed{\begin{gathered}
  D^{.257}\le d\le D^{2/3},\quad d/T\ge D^{.007},\quad
             M\le D^{17/36},\\
   e=\deg S\le K^4 M<d,\qquad
     D/d<U=1+h_0(S)\le K^8 M,\qquad e,U\le D^{.473}.
 \end{gathered}}                                                  \tag{CD2}
$$
$S$ 还满足 (CL5) 的截断要求。两个支撑差格都为秩二。

**检查范围。** 有 $K^{1000}<3^{K/1000}$，在 $K=3^{16}$ 比较 $16000<3^{16}/1000$，再用 $(\ln K)/K$ 递减。故 $K<D^{.000001}$，$1+\ln D<3K$。[P417 (F39)](FIXED_LOGS.md) 给 $D\le10^{61}d^{32/11} T$，用 $.257\cdot32/11+1/4+9\cdot10^{-6}<1$ 和 $10^{61}<K^9$ 得 $d$ 下界。由 $M\le D^{4/9} T^{1/9}$ 得第一行。若支撑差秩一，沿本原方向的一元式有非零有理根 $9^{aD}25^{bD}$，高度至少 $D\ln9$，见 [P409 §2.1](CURVE_MASS.md)。这排除 $C$ 支撑共线，也适用于下文的 $S$。

用 P887 时取该文的 $L=D$，其对数高度记为 $D'=\ln(25^D-1)>D$。有 $g\ge z_D$。写 $r=\operatorname{ord}_{(1,1)} C$。[P885](SLICE_DISCRIMINANT.md) 给 $\ln\|C\|_1\le h_0(C)+9M(3K)^{1/3}<D/K^3$。因 $P_D\mid C(1,1)$，有 $r\ge1$。由 P432 得 $r\le85M$。可取
$$
             H=1000 KM,\qquad \epsilon=D^{-1/100}
$$
用于 (CL3)。确实 $r(3+\ln(d/r))\le85M(3+3K)$，$4r/g\le340K^3 M<d$，因 $d/M=(d/T)^{1/3}\ge D^{.007/3}$。又
$$
   10^6 rH/g^5\le10^6\cdot 85\cdot 1000 K^{16} M^2
           <K^{20} D^{17/18}< D^{.97}<\epsilon^3 D' .
$$
于是得到 (CD2) 中的 $S$，$e\le340K^3 M,\ U\le1+8000 K^7 M$，满足上界。若 $U\le D/d$，由 [P848 (MB3)](MAHLER_BRANCH.md) 两个不同因子给
$$
             2D\ln9\le4d(T+U)\le4D(1+D^{-1/12})<2D\ln9 ,
$$
用了 $dT\le D^{11/12}$。这证明了高度下界。

## 2. 唯一分数（P-NTAIL-889 · PROVED）

令 $\theta=\ln9/\ln25=\ln3/\ln5$。对整数 $a\ge1$，写
$$
    \mathcal A(a)=
      \{(k,u):1\le u\le k\le2a,\ (k,u)=1,\ |k\theta-u|\le1/(2a)\}.
$$
均为整数对，由 [P851](SUPPORT_GAP.md) 的抽屉证明非空。沿用 §1 假设，则
$$
 \boxed{\begin{gathered}
    \mathcal A(d)=\mathcal A(e)=\{(k,u)\},\qquad
       |k\theta-u|\le T/(D\ln25),\\
       Q:=\frac{M^5}{k^3D}\ge K^{-34},\qquad
                  k\le K^{12} D^{11/27} T^{5/27}< D^{.455}.
 \end{gathered}}                                                  \tag{CD3}
$$
这还给出一个与 $d$ 无关的检验。对同一 $K$ 下所有这样的 $D,C$，以下两个区间各自至多共用一个分数
$$
        3^K\le D<3^{3K/2},\qquad 3^{3K/2}\le D<3^{2K}.             \tag{CD4}
$$
没有要求每个区间都有这种周期。

**证明。** 两式均满足 [P859 (TL6),(TL9)](THREE_LOG_ROWS.md)，因 $dT\le D^{11/12},\ eU\le D^{.946}$，$10^{20}(1+\ln D)<D^{.001}$。故 P851 的 (SG2) 对任选的 $(k,u)\in\mathcal A(d),(k',u')\in\mathcal A(e)$ 分别给
$$
              |k\theta-u|\le T/(D\ln25),\qquad
              |k'\theta-u'|\le U/(D\ln25).
$$
若不同，$1\le|ku'-k'u|\le(kU+k'T)/(D\ln25)$，$k'T\le2dT<D$，故 $k>D/U$。但由 (TL9) 对 $C$ 的第二项（权距及格距均至少 1）
$$
       D^4 < 9\cdot 10^{54}K^2 d^4 T U^3
          \le9\cdot10^{54} K^{26} d^6 T^2
          \le9\cdot10^{54} K^{-174}D^4<D^4 .
$$
所以必为同一对。此时 (TL9) 对 $S$ 给
$$
       k^3 D\le9\cdot10^{54} K^2 e^4 U
           \le9\cdot10^{54} K^{26} M^5\le K^{34}M^5 .
$$
用 $M\le D^{4/9} T^{1/9}$ 及 $(11+5/4)/27+12\cdot10^{-6}<.455$，得 (CD3)。

最后，在区间 $3^{vK}\le D<3^{wK}$ 中不论 $(d,T)$ 怎样变化，均有 $k<3^{.455wK}$ 和 $|k\theta-u|<3^{-.75vK}/3$。对 (CD4) 的两组端点，$.455w<.75v$，故两个不同分数的交叉整数模会小于 1。

这项限制在实际对数比出现很长的逼近区间时仍可能相容。例如若 $T$ 接近 $D^{1/4}$，由 (CD3) 能要求误差小于 $D^{-.75}$，而 [P851 (SG0)](SUPPORT_GAP.md) 允许小分母出现更深的逼近。此处不把某种连分数的典型行为当成该对数比的有效定理。

## 3. 同时限制两个指数（P-NTAIL-890 · PROVED）

取 §1 同一 $K$ 内任意两个这样的**奇数** $D_i$ 及其见证。令
$$
     L=(D_1,D_2),\quad t_i=D_i/L,\qquad t_i\le3^{K/100}\quad (i=1,2).
$$
各自有 (CD3) 的 $k_i,Q_i$，则
$$
              \boxed{\quad k_1=k_2,\qquad t_i^5\le K^{70}Q_i.\quad} \tag{CD5}
$$
此处必须限制的是两个约去公因子后的倍率。只限制 $D_1/D_2$ 会容许两个指数反向变化。

**证明。** 对 $S_i$ 应用 [P843–844](DEGREE_DESCENT.md)。(DD3) 成立，因为 $e_i(h_0(S_i)+e_i)\le 2D_i^{.946}<D_i/K^{100}$。又 $L\ge3^{.99K},\ D_i\le L^{100/99}$。故 $a_i=t_i e_i\le L^{.489}$，$B_i=h_0(S_i)+2a_i\le L^{.49}$，$a_1 B_2+a_2 B_1<L$。设共同分量为 $S_*$，次数 $e_*$，$U_*=1+h_0(S_*)$，由 (DD6) 有
$$
    e_*=\frac{s_i e_i}{t_i},\qquad U_*=1+\frac{s_i(U_i-1)}{t_i^2}
                     \le\frac{2s_i U_i}{t_i^2},\qquad 1\le s_i\le8K^6 .
$$
这里 $U_i>D_i/d_i\ge D_i^{1/3}>t_i^2$。另由分量的次数和 Mahler 量，$e_*\le a_i,\ U_*\le U_i$。因此 $S_*$ 通过 $A^L$，$e_*,U_*\le L^{.49}$，支撑差秩二且可用 P851、P859。取 $(k_*,u_*)\in\mathcal A(e_*)$。有
$$
     |k_*u_i-k_i u_*|\le
        \frac{2e_*T_i}{D_i\ln25}+\frac{k_i U_*}{L\ln25}<1 ,
$$
其中 $k_i\le D_i^{.455}\le L^{.46}$，故三者为同一既约分数。由 (TL9) 在 $S_*$ 上的第二项再得
$$
  k_i^3 D_i\le9\cdot10^{54} K^2 e_*^4 U_* t_i
       \le 18\cdot10^{54} K^2 s_i^5 e_i^4 U_i/t_i^5
       \le K^{70} M_i^5/t_i^5 .
$$
最后用了 $2\cdot9\cdot10^{54}\cdot8^5<K^{10}$，各 $K$ 次幂为 $2+30+16+8+10=66\le70$。

## 4. 对数比未经假设的可求和部分（P-NTAIL-891 · PROVED）

设 $b=\log_3 K$，$0\le\eta\le1/200$。$\mathcal N_{K,\eta}$ 为所有 $D=3^a5^c,\ a,c\ge0$，满足 §1 假设且存在一件相应 $C$ 使 $Q\le D^\eta$ 的周期。则
$$
 \boxed{\begin{split}
    \#\mathcal N_{K,\eta}&\le10^8(b+\eta K)^2,\\
   \sum_{\substack{p>5,\ p\equiv3\bmod4\\ D_p\in\mathcal N_{K,\eta}}}
                            \frac1{D_p}
          &\le 5\cdot10^8 (b/K+\eta).
 \end{split}}                                                     \tag{CD6}
$$
对 $J_0\ge26$，置 $b_j=\log_3(2^j)$。有
$$
  \sum_{j\ge J_0}
    \sum_{\substack{p>5,\ p\equiv3\bmod4\\D_p\in\mathcal N_{2^j,b_j^{-2}}}}
                       \frac1{D_p}\le\frac{4\cdot10^9}{J_0-1}.     \tag{CD7}
$$
所以除这份费用外，满足 §1 假设的全部关系须有
$$
                 d>D^{3/10+3/(10 b_j^2)} k^{9/10}/\sqrt T .
$$
直接由 $Q=(d^2T)^{5/3}/(k^3 D)$ 得出。在 $k>(DT)^{1/3}$ 时这对原来的 $D^{3/5}T^{-1/5}$ 尺度有增益。未保证实际 $k$ 总是这样大。

**证明。** 按 [P864](MIXED_STRIP.md) 在 $[0,2K]^2$ 内用边长 $K/300$ 的半开正方形，至多 $601^2$ 个。每个入选周期任选满足条件的一件 $C$。同格内任意两周期满足 §3 的倍率上界，故由 (CD5)
$$
           \log_3 t_i\le 14 b+ 2\eta K/5 .
$$
$3^{|a_1-a_2|}$ 整除两倍率之一，$5^{|c_1-c_2|}$ 也如此。所以每格至多 $(1+14b+2\eta K/5)^2$ 对。乘总格数即得第一式。[P457 (U6)](ANGULAR_RANK.md) 取 $m=s=2$、方向模 1，按 [P846](DEGREE_DESCENT.md) 对原生素数幂有 $\sum z_D^2<13000^2$。因 $p>D_p$，第二式由 $3/K$ 乘 $\sum z_D$ 后作 Cauchy 得到。最后 $j\ge26$ 有 $16<b_j<j,\ b_j>j/2,\ b_j^3<2^j$，由 $26^3<2^{26}$ 和相邻比值即知。取 $\eta=b_j^{-2}<1/200$，每段至多 $4\cdot10^9/j^2$，积分得 (CD7)。

## 5. 验证与局限

在本目录运行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/common_denominator.py
```

对次数 1 至 114 通过整数幂不等式列出允许的逼近对。48 个次数有多解，9011 对不同分数均核交叉整数，3982 对相同。以真幂点和次数 $1,3,5,7,9$ 的像核 90 对共同拉回。给定模拟高度和分母的 450 个有理比较核了 $t_i^5$。另外核五个起点及 395 个二进尺度的常数。没有用小样本中某个逼近唯一来代替 (CD3) 的证明。

所有结论只用阶和底数，适用于任意固定 targets、全部先前历史和四个 parity，不使用 P-z0 或 P-proj 的逆向推断。本篇只在 (CD1) 的曲线存在时给出限制。即使排除了所有这种曲线，也还要说明大质量必能给出所需的曲线，或在没有这种曲线时另行计费。(CD7) 是一阶质量结论，不是 T。
