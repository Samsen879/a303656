# 用整数短关系的线性秩读取全部方向的平方和

[P597](HIGH_JET_LIFT.md) 给出上确界。本篇把所有短式一起用，得到平方和的双向刻画。先写在临界混合阶窗口只需的一侧，它能直接给出零目标事件预算，且次数只须到阶上限的固定幂。再说明将系数门槛和次数独立调节时，精确读出的算术量是什么。

## 1. 对尾部的一侧（P-NTAIL-604 · PROVED）

取整数 $K\ge3$，$D=3^{2K},\ k=D^2,\ n=k^2$。令 $A=(9,25), I=(X-9,Y-25)$。把分轴次数 $<n$ 的多项式系数放入 $[0,n)^2$。令 $W(k,n,\beta)$ 为实空间
$$
         \left\langle F\in I^k:\ \deg_i F<n,\
                    \ln\|F\|_1\le \beta k,\ F\ne0
            \right\rangle^\perp.                                 \tag{RP1}
$$
这里取所有合格整式，空集的正交补按全空间。记 $C_n$ 为整数方阵 $[\lceil n/4\rceil,\lfloor3n/4\rfloor]^2$，$\pi$ 表坐标限制到此阵。每个扭点 $\theta$ 的阶 $<k$ 的导数行是
$$
      \left(\theta_1^i\theta_2^j\binom iu\binom jv\right)_{(i,j)\in C_n},
                        \qquad 0\le u,v,\quad u+v<k .
$$
这是 Hasse 行乘回坐标幂。对任何有限扭点轨道族 $\mathcal S$，$Z_k(\mathcal S)$ 取这些行的复张成，定义
$$
          R(k,n,\beta;\mathcal S)=
              \dim_{\mathbb C}\big((\pi W)_\mathbb C
                                     \cap Z_k(\mathcal S)\big).
$$
先取 $W$ 再限制，不能先在子盒上重选短式。这个整数有只用幂基和有理零空间的有限算法，枚举系数时可指定整数范数上界。例如 (RP2) 的上界 $e^D$ 可用有理区间确定其整数部。为核对会停机，取 $f=x^r(D-x)^r/r!$，$\int_0^D f(x)e^x dx$ 由分部积分是 $e^D$ 与 1 的整数线性组合（两端各阶导数为整数），正且至多 $D e^D (D^2/4)^r/r!$，若 $e^D$ 为有理数会与固定分母冲突。不必先分解巨大 $q_O$ 才能定义 $R$。

令 $\mathcal S$ 为任何共同阶 $3^K\le d<D$ 的奇阶轨道族。令 $\mathcal P$ 为任意有限个不同惰性素数 $p>5$，它们的准确阶 $D_p=[h_p,g_p]$、方向对应的轨道在 $\mathcal S$ 内。即 (HL1) 的普通匹配，不限制 $h_p,g_p$ 分别也等于 $D_p$。则
$$
 \boxed{\displaystyle
   \sum_{p\in\mathcal P}\frac1{D_p}
    \le \frac1{K^2}\sum_{O\in\mathcal S^\circ}\varphi(d)g_O^2
    \le\frac{800}{k^2} R(k,n,1/D;\mathcal S).}                     \tag{RP2}
$$
有相同方向者均计，每个扭点轨道的 $d$ 取自身准确阶。$\mathcal S^\circ=\{O\in\mathcal S:\exists p\nmid d,\ p\mid q_O\}$ 只去掉没有普通匹配的轨道。

### 1.1 证明和归一化

令 $e=\varphi(d)$。若一个轨道中有 $s$ 颗所选素数，每颗 $p>D_p\ge3^K$，故 $\ln q_O\ge s K$。于是 $e g_O^2\ge s^2 K^2/e\ge s K^2/d$，给出第一式。

对第二式，没有普通匹配的方向可能仅由周期因子的费用组成，不能从 $q_O>1$ 就推得 $g_O\ge K/d$。秩保留全部 $\mathcal S$。对纯 $3,5$ 周期，省去者全为零。对一般 $\mathcal S^\circ$，P594 保证 $g_O\ge K/d\ge2/D$。置 $m_O=\lceil k g_O/(20K)\rceil\le k$。若 $F$ 在 (RP1) 取 $\beta=1/D$ 满足条件，则在 $O$ 上至少有 $m_O$ 重。否则有总阶 $j<m_O$ 的 Hasse 导数非零，按 P598 需满足
$$
                k g_O\le k/D+j\ln(20n).
$$
但 $\ln(20n)=\ln20+8K\ln3\le10K$，所以右边严格小于 $k g_O$，矛盾。

所有由此强迫的导数行在原盒内都属于 $W_\mathbb C$，故在 $C_n$ 中都属于交集。每轴至多 $\sum_{d<D} d=D(D-1)/2$ 个不同根，每根用阶 $<k$，所需总长度 $<k^2/2$。$n$ 为奇数，$C_n$ 边长至少 $(n-1)/2$，完全足够。各轴用 P600 §3.1 的一元独立性，两轴取张量积，即使有相同坐标也只保留对应不同的行。故
$$
          R\ge\sum_{O\in\mathcal S^\circ} e\binom{m_O+1}2
             \ge \frac{k^2}{800K^2}
                       \sum_{O\in\mathcal S^\circ}e g_O^2 .
$$
同一推导对 $0\le\beta\le1/D$ 也成立。例如只取整系数一范数至多 $2^D$ 就可使用。以上是可核算的上界方向，不声称 $R$ 已小。

### 1.2 对原链的意义

若 $\mathcal S$ 取 $d=3^a5^b$ 的全部轨道，在 $K=2^j$ 各窗取得可和的 $R/k^2$ 界，则得到该族的 $\sum_p1/D_p$ 有效尾模数。具体地从 $j_0$ 起的上界为 $800\sum_{j\ge j_0} R/k^2$，参数逐窗取。零目标在 Haar 下每颗的整条线至多付 $1/D_p$，因为核的指数为所生成群阶。而对于每一块边际密度相对均匀至多 2 的任意自适应历史，$3,5$ 两块上的并至多用此界的 4 倍，先后条件积分即可。因 $p\equiv3\bmod4$，两阶为奇数，中心化指数的乘 2 可逆，四类 parity 均可；不对原始目标作新的选择。这里没有删去整线。没有由低位投影推出高位解的单射。非零目标须另计，以上也没有控制原 (9) 的全体有序 pair。

## 2. 更大盒中读出精确的各轨道平方和（P-NTAIL-605 · PROVED）

用 [P600 (JP6)](JET_PROPAGATION.md) 的 $H,m,B,J,L,k,n,l$。再要求
$$
               l\ge10^4 H^2 L^3,\qquad \beta\ge5/H,\qquad
                         s=\ln(n/k).
$$
令 $\mathcal S$ 为任一阶至多 $J$ 的奇阶轨道族，记
$$
                 B_\lambda(\mathcal S)
                    =\sum_{O\in\mathcal S}\varphi(d)(g_O-\lambda)_+^2 .
$$
此处 $g_O$ 连周期因子一起计。则
$$
 \boxed{\displaystyle
 B_{\beta+1/H}(\mathcal S)\le
      2(s/k)^2 R(k,n,\beta;\mathcal S)
                       \le B_{\beta-5/H}(\mathcal S).}             \tag{RP3}
$$
对任意固定 $\beta>0$，取 $n=k^4$，则 $2(s/k)^2 R$ 一致趋于 $B_\beta$，这里可取无限族但在秩中只计阶 $\le J$ 的部分。准确说，每个 $H\ge\max(10^6,10/\beta)$ 从上述显式起点起有 (RP3)，由 (JP3) 同时在算术和中截去 $d>J$ 不改上下界。$g_O>\beta/2$ 只涉及有效可列的有限多个 $O$，故两端差对任意族一致趋于零。给定精度可用 $d\le 4\lceil\max(10^6,10/\beta)\rceil^{12040}$ 的全部 $d^2$ 个点各付 $12\ln(10)/H$。

### 2.1 所有短式必须消失的阶

记 $a=(g_O-\beta-1/H)_+$，$r_-=\lceil ka/s\rceil$。当 $a>0$，对 $0<j<r_-$ 的 Hasse 导数，将一范数乘子改用 $\binom{2n}{j}\le(2en/j)^j$，因为单项式的两个二项系数乘积至多其总次选 $j$ 的二项系数。阶乘下界由 $\sum_{u=1}^j\ln u\ge\int_1^j\ln x\,dx$。有
$$
  j\big(\ln(2en/j)+g_O\big)
       \le sj+j\ln(20e k/j)<ka+k/H\le k(g_O-\beta).
$$
这里 $e$ 是自然常数。因 $j\le3k/s$，末个附加项至多 $3k\ln(20e s)/s<k/H$，用 $s\ge3l/4\ge7500H^2L^3$ 和对数单调性，在端点可用 $\ln(20e s)\le2\sqrt s$。$j=0$ 用严格 $g_O>\beta$。所以全部 (RP1) 整式在轨道上都至少 $r_-$ 重。所需行独立，因为每轴至多 $J^2$ 个不同根，每根用至多 $k$ 个下标，$kJ^2+ k<n/4$。故 $2R\ge\sum_{O\in\mathcal S}\varphi(d)r_-(r_-+1)$，给左界。

### 2.2 从一个极小空间夹住全部短式

对 P600 取参数 $\beta_0=\beta-5/H\ge0$，使 $c=k(\beta-1/H)$。由 (SS6)，$V^\perp$ 由对数一范数 $\le c+\ln(16n^3)\le k\beta$ 的整式张成，皆属于 $I^k$，故 $W\subseteq V$。取 P600 中张成 $V$ 所用的每个 $w$，即使没有指定 $y_\theta$，(JP8) 的每个非零频率同样满足 (JP7)、(JP13)。记其重数为 $t_\eta$。则
$$
 \frac{(Kt)_\eta}{k}\le\frac{1056 H L^3}{d_\eta l}
                     <\frac1{5H},\qquad t_\eta\le6 k/l ,
$$
后式由 $g_\eta\le\ln10$。用 (JP11) 的第一步保留 $h=\lfloor n/(100Bk)\rfloor$，则 $\ln(h/2)\ge s-\ln(400B)$。重作积公式即得
$$
 t_\eta s\le k(g_\eta-\beta+1/H)+(Kt)_\eta+
      \ln16+2l+k/(10H)+s+(t_\eta-1)\ln(400B)
                  \le k(g_\eta-\beta+4/H).
$$
用 $\ln(400B)\le L$，$6L/l<1/H,\ l\le k/(1000H)$。所以对所有 $w$，各频率重数均至多
$$
             r_+(\eta)=\left\lfloor\frac{k}{s}
                                      (g_\eta-\beta+4/H)_+\right\rfloor<k .
$$

### 2.3 限制到内窗不产生新的高次项

为避免把 $z_u$ 的秩误作原来 $w$ 的秩，取 (JP8) 的 $z_k$。在每个频率上以 $D_k(S)$ 的逆作用于该分量，得一个指数乘多项式 $R_\eta$，多项式总次 $<r_+(\eta)$，因为只用可逆的常数项及降低次数的差分。由 P600 的相容式 $D_u(S)R_\eta$ 正是 $z_u$ 的同一分量。于是
$$
                   w-\sum R_\eta
$$
在 $C_n$ 内的全部 $D_u$ 递推为零，即只要移位涉及的下标都在 $C_n$ 中便可用。除去 $9^i25^j$，全部总阶 $k$ 的普通混合差分为零，所得表为总次 $<k$ 的多项式。具体地按两轴二项式基从左下角展开，总阶 $\ge k$ 项的差分必可先取某个总阶 $k$ 再取其余差分，且不越界。故余项恰在 $\pi E$ 内。

由此 $\pi W$ 只含在真点行与共同阶 $\le J$ 的各频率的 $<r_+$ 阶行张成的总空间中。不同下标的全部行连同真点行仍独立，按 §2.1 每轴再多 $k$ 个即可。与 $Z_k(\mathcal S)$ 取交集，得
$$
 2R\le\sum_{O\in\mathcal S}\varphi(d)r_+(r_++1).
$$
若 $r_+>0$，则 $(r_++1)s\le k(g_O-\beta+5/H)$，因为 $s<k/H$。故得到右界。全程只对有限内窗取秩，不以投影保留原维数为假设。

## 3. 反查与差距

本目录 `python3 -I -B -S code/rank_profile.py`。在 $\mathbb F_{1009}$ 上取 $3,7,9$ 次根与真点的混合下标，18 个样例用行消元核对总秩及截片交维，72 次差分核对真点消去及其余频率秩不变。另有 111 次二项式、3 组大参数、69741 次归一化整数不等式和 fibrekit 的 45 个 $3,5$ 混合支撑实例（含单素数支撑，$p\le10^5$，$K=1,\ldots,7$，小 $K$ 仅测整数归一化）。没有穷举 (RP1) 的巨大系数网格。

(RP3) 在 $\beta$ 固定时读出的是全部正超额的平方和，而非某一个最高方向。它也说明用秩时只估一个极小格的高度并不足以自动得到所需的估计。沿着 $\beta$ 改变，需控制极小空间额外维数的变化。在 (RP2) 实际要用的 $n=k^2,\beta=1/D$ 上没有 (RP3) 的反向，尚无所需的小秩上界。
