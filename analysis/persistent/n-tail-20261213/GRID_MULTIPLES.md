# 一条曲线限制哪些相邻周期

对 [P862](MIXED_STRIP.md) 的一个有见证周期 $D$，以下排除整段 $M=tD/u$ 上的大质量。$M$ 无须也有见证，甚至无须光滑。证明对同一扭点网格的所有方向扣初阶，再用 [P867](ORBIT_DRAWER.md) 的联合估计。

## 1. 在网格上合并初阶（P-NTAIL-868 · PROVED）

取非零整数式 $G$，总次 $\le3e,\ \ln\|G\|_1\le110T$，$e\ge2,\ T\ge1$。对整数 $t\ge1$ 定义
$$
    r_\theta=\operatorname{ord}_\theta G,\quad
    m_t=\sum_{\theta\in\mu_t^2}r_\theta,\quad
          x=tT/e .
$$
则
$$
 \boxed{\quad
   m_t/(te)\le104 x^{1/3}+110 x,\qquad
          m_t/(te)\le214 x^{1/3}\quad(0<x\le1).\quad}            \tag{GM1}
$$

**证明。** 对 $r=r_\theta>0$，以 $\theta$ 为中心按整圈单位取边长 $\min(1/t,r/(100e))$ 的方形。各内部不交。在方形内沿从中心出发的直线把两个角增量缩放为 $\lambda$ 倍，$0\le\lambda\le1$。每项的频率模至多 $3e\cdot 2\pi r/(200 e)\le r/\exp(2)$。其和在 $\lambda=0$ 至少 $r$ 重为零，Taylor 余项及 $r!\ge(r/\exp(1))^r$ 给
$|G|\le\|G\|_1\exp(-r)$。积分并用 [P402 §5.1](FIXED_LOGS.md) 的整数式 Mahler 对数非负得
$$
 \sum_\theta r_\theta\min(1/t,r_\theta/(100e))^2\le110T .
$$
在 $tr_\theta\le100e$ 的点有 $\sum r_\theta^3\le1.1\cdot10^6 e^2 T$，在余下各点有 $\sum r_\theta\le110 t^2T$。前者用至多 $t^2$ 个点和 Hölder（即三次均值不小于算术均值），再用 $104^3>1.1\cdot10^6$ 即得。

## 2. 同时估计所有倍数（P-NTAIL-869 · PROVED）

设 $L\ge1$ 整数，$A=(9,25)$。$C$ 为本原有理不可约整数式，$C(A^L)=0$，总次 $e\ge2$，令
$$
 J=1+\ln(2e),\qquad T=J+h_0(C),\qquad L\ge10^4 eT,\qquad
        Q=e^5 T/L^3.
$$
令 $g(n)=\gcd(9^n-1,25^n-1)$。精确分组为
$$
  R_t=\prod_{\substack{p\mid g(tL)\\\operatorname{ord}_p(A^L)=t}}
                        p^{v_p(g(tL))},\qquad
               Z_t=\frac{\ln R_t}{tL}.
$$
$\operatorname{ord}_p$ 对一对数取两个阶的 lcm。上式允许所有素数，包含 2，天然排除 3、5。则
$$
 \boxed{\quad\sum_{1\le t\le e/T} t^{2/3}
        \big(Z_t-3\cdot10^6(tT/e)^{1/3}\big)_+^2
              \le \frac{5\cdot10^{10}J e^{5/3}T^{1/3}}{L} .\quad} \tag{GM2}
$$
对任一个 $t$，将 $Z_t$ 换成
$$
           Z'_t=\frac{1}{tL}\ln\prod_{f\mid t}R_f
               \ \ge\ \frac{\ln g(tL)-\ln t}{tL}                \tag{GM3}
$$
后，其**一项**仍满足 (GM2) 的同一上界。特别对任意实数 $v\ge1$ 和任一正整数 $t$，
$$
 \boxed{\quad
      Z'_t\ge1/v\quad\Longrightarrow\quad
     t\le10^{17}v^3 J^{3/2}\sqrt Q
          \quad\text{或}\quad
             t> e/\big((6\cdot10^6 v)^3T\big).\quad}             \tag{GM4}
$$
(GM2) 不能不经分配就把全部 $Z_t$ 都换成 $Z'_t$。

### 2.1 每个素数只领一份

对 $p^\nu\Vert R_t$，$p\nmid t$。在模 $p$ 下取一个本原 $t$ 次根，两坐标写成其 $a,b$ 次幂，有 $(a,b,t)=1$。这里仅用有限乘法子群为循环群，可取各素因子部分的最大阶再相乘，该阶为群的指数，根数界迫使它为群大小。逐位唯一提升本原根，因两坐标模 $p^\nu$ 仍为 $t$ 次根，(OD1) 成立。按共轭轨道相乘，各组的模数两两互素，$t$ 不同也不共用素数。取 P867 的同一个 $G$。

若 $p\mid g(tL)$，写 $f=\operatorname{ord}_p(A^L)\mid t$，则
$$
         v_p(g(tL))=v_p(R_f)+v_p(t/f).
$$
对两分量分别用二项式展开。指数乘与 $p$ 互素的数时赋值不动，乘 $p$ 时第一项多一位，以后各项至少多两位。$p=2$ 时原两数为 $1\bmod8$，结论仍成立。取最小即得，且所有增加部分的积整除 $t$。这证明 (GM3)。

### 2.2 合并高质量方向

对一个 $t\le e/T$，取其全部已用轨道，或者为证明 (GM3) 的单项改取 $f\mid t$ 的全部已用轨道。两种情况均为 $\mu_t^2$ 内互不交的点集。用 P867 的记号 $W=\ln q_O/(dL),\ \beta=T+r(1+\ln(3e/r))$，零阶加项取零。此组的 $Z$ 是 $\sum dW/t$。零阶点合计至多 $110tT/L$，其余满足 $W\le10^4r/e$ 的合计至多 $10^4 m_t/(te)$。由 (GM1)，两项和至多 $3\cdot10^6 x^{1/3}$，因 $x=tT/e\le1$ 且 $e\le L$。

余下轨道的 $E_t=\sum d W^2/\beta$ 可用 (OD5)，而其 $\sum d\beta$ 不超过 $t^2T+2J m_t$，因为 $1+\ln(3e/r)\le2J$。由 Cauchy，
$$
 \begin{split}
    (Z-3\cdot10^6 x^{1/3})_+^2
       &\le E_t\,(T+2Jm_t/t^2)\\
       &\le 500J(e/t)^{2/3}T^{1/3} E_t .
 \end{split}
$$
最后用了 $T\le(e/t)^{2/3}T^{1/3}$。乘 $t^{2/3}$ 后对准确阶组求和，或只取单个网格，得 (GM2) 及 (GM3) 所述界。若 (GM4) 第二项不成立，则 $3\cdot10^6 x^{1/3}\le1/(2v)$。第一项由 $(2\cdot10^{11})^{3/2}<10^{17}$ 得出。

## 3. 混合周期排除区间（P-NTAIL-870 · PROVED）

取 [P862](MIXED_STRIP.md) §1 的 $K\ge3^{16},\ 0\le\eta\le.001$ 和有见证的 $D$。对任意正整数 $M$，写
$$
                u=D/(D,M),\qquad t=M/(D,M).
$$
则用 [P843](DEGREE_DESCENT.md) 的原生质量，**不要求 $M$ 有见证**，
$$
 \boxed{\quad K^{16}u^3\,3^{\eta K}\le t,\qquad
                      t u^3\le3^{.29K}
                  \quad\Longrightarrow\quad z_M<K^{-3}.\quad}    \tag{GM5}
$$
例如 $u=1$ 时，禁止从 $K^{16}3^{\eta K}$ 到 $3^{.29K}$ 的每一个整数倍同时有这么大的原生质量。对 $t$ 很小或 $u$ 过大的邻居，此式没有结论。

**证明。** 用 P862 的曲线，$L=D$。有 $T\le K^2D^{1/4},\ J<3K$ 及 (MS2)。因此 $eT\le D^{.852}$，满足 §2，又有
$$
       e/T\ge K^{-6}D^{3/5}T^{-6/5}
             \ge K^{-42/5}D^{.3}\ge D^{.299}.
$$
取 $v=uK^3$。若 $z_M\ge K^{-3}$，因 $tD=uM$ 且每个 $p\mid P_M$ 有 $\operatorname{ord}_p(A^D)=t$，故 $P_M\mid R_t$，$Z_t\ge(\ln25)/(u K^3)>1/v$。但
$$
 \begin{split}
      10^{17}v^3 J^{3/2}\sqrt Q
           &\le 10^{17}3^{3/2}u^3 K^{12}\cdot3^{\eta K}
                       < K^{16}u^3\cdot3^{\eta K},\\
      t(6\cdot10^6 v)^3
           &\le 3^{.29K}(6\cdot10^6)^3 K^9
                      <3^{.29K}K^{12}<D^{.299}\le e/T .
 \end{split}
$$
这些比较在 $K=3^{16}$ 已成立，往后用 $\log_3 K/K$ 递减和 $K^3>(6\cdot10^6)^3$。违反 (GM4)。

## 4. 检验与适用范围

本目录运行
```sh
python3 -I -B -S code/grid_multiples.py
```

* 80 个网格、408070 个点。710 个方向用 Ramanujan 行直接取初阶，与二项式分解逐项比较。12 个网格触发弧的截断。
* 285 次真实阶归位，205 次 $D_p\ne tL$。取 $p\le50000$ 的惰性样本，300 组检查 (GM3) 的额外赋值，40 组增加。另核 550 个相对分解。
* 62 个有理模型检查 Cauchy 和对应的三次方界，51 个正部非零。4 个 $K$ 核验起点。小例未假装构造出 (MS1) 的大参数见证。

以上只用真实底数，不要求 targets 不同或非零，对任意固定 targets 和全部先前 targets 都不变。没有使用单块到高位的传递。尚未限制**所有中心均无见证**的情形，也没有估计 (9) 的有序异素数对。
