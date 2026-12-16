# 混合阶只需一次系数，逐项真值预算的极限

[PHASE_MIN](PHASE_MIN.md) 用系数次数 $d-1$。对于最棘手的混合阶，允许的系数次数可降到 1。这个结果区分两种计算费用的办法。若把整个辅助式在复圆上的最大模作为上界，[PHASE_NORM](PHASE_NORM.md) 给出线性损失。若对不同 $U,V$ 幂分别用**在 4 的值**，甚至只允许一次系数，也可以达到真实 gcd 奇部的极限。这一项是关于辅助式的结论，不是对未算 gcd 的估计。

## 1. 陈述（P-NTAIL-738 · PROVED）

按 (PM3) 的全部定义，固定 $d=3^i5^j>1$，$i,j$ 为非负整数，$u\ge1$ 为整数，$a=(-3)^d,\ b=5^d,\ g=\gcd(a-1,b-1)=4G$（两幂均为 $5\bmod8$）。记
$$
 A=1-X,\quad B=1+X,\quad J=(U-1,V-1),\quad
       \|C\|=\sum |C_{ij}|\,3^{di}5^{dj}\quad(C\in\mathbb Z[U,V]).
$$
使用的表有形式 $C(U,V)+(X-4)L(U,V)$，两件均在 $J^u$ 中。则
$$
                       \lim_{T\to\infty}m_{T,1}=G^u .             \tag{PLN1}
$$
更明确地，对每个整数 $T\ge u$ 可使
$$
  C(a,b)=4^TG^u,\quad
            C(A^d,B^d)\equiv(4-X)L(A^d,B^d)\pmod {X^T},         \tag{PLN2}
$$
同时 $\|C\|/4^T$ 满足 §5 末的完全显式界。$L$ 不需要高度上界。这条自由度非常重要。这里的 $g$ 是实际的两整数 gcd，包含所有奇因子，不限于惰性。它和 $9,25$ 对应的联合积之间还要区分符号与阶。

## 2. 一次项所需的局部检查

固定 $C\in J^u$ 令 $C(a,b)=4^TG^u$。写 $\pi W=W(A^d,B^d)$。整数 $L$ 的存在等价于逐个素数 $p$ 都有 $L_p\in J^u\mathbb Z_p[U,V]$ 解第二同余。确实，只用 $u\le l+k<T$ 的 $(U-1)^l(V-1)^k$ 就够，因为代入后更高次项在 $X^T$ 内。故这是有限整矩阵问题，Smith 形逐项即得等价，包括零对角元。

若 $p\nmid d$，$\pi(U-1)$ 在零点的一次项是 $-dX$，幂 $u,\ldots,T-1$ 张成 $(X^u)/(X^T)$。只须 $\pi C/(4-X)$ 的前 $T$ 项整且低于 $u$ 的项为零。奇 $p$ 直接成立。$p=2$ 时将分子写成 $\pi C-C(a,b)+C(a,b)$。前者可整除 $4-X$，后者除以 $4-X$ 的第 $i$ 项为 $4^TG^u/4^{i+1}$，$i<T$ 时整。低于 $u$ 的项在有理数中已为零，此处 $d$ 必须奇。

## 3. 高次数只付固定精度

以下 $p$ 只遍历 $d$ 的不同素因子。采用 [PHASE_CONDUCTOR](PHASE_CONDUCTOR.md) (PC3)–(PC7) 的 $b_p,c_p,H_p,h_p,Q_p,s_p=d/p^{v_p(d)},R_p=64p^{v_p(d)}s_p^2,N_p=\lceil T/R_p\rceil+b_p-1$。置
$$
 t_p=c_p+\lfloor(T-1)/(p-1)\rfloor,\quad
 W=\prod p^{b_p},\qquad M=\prod p^{t_p}.
$$
本篇 $W$ 只指固定的 CRT 模数。取整数线性式 $\eta=r(U-1)+s(V-1)$ 使 $\eta(a,b)=g$，置 $\Pi=g-\eta$。因此 $\Pi(a,b)=0$，而 $\Pi(1,1)$ 对全部这些 $p$ 都为单位，因为分别有 $3\nmid a-1,\ 5\nmid b-1$。

在 $\mathbb Z[X]/(H_p)$ 取乘 $\pi U,\pi V$ 的两个首一特征式 $\Lambda_{p,U},\Lambda_{p,V}$，均为 $h_p$ 次，代回后均被 $H_p$ 整除。模 $p$ 均为 $(Z-1)^{h_p}$，因为 $H_p\equiv X^{h_p}$。对 $p=3$ 取 $\Lambda_p=\Lambda_{p,U}(U)$，对 $p=5$ 取 $\Lambda_p=\Lambda_{p,V}(V)$，均在 $(a,b)$ 取 $p$ 进单位。选整数 $0\le\gamma_p<p^{b_p}$ 使得
$$
          E_p=\gamma_p\Lambda_p Q_p^{N_p+u},\qquad
              E_p(a,b)\equiv4^TG^u\pmod {p^{b_p}} .
$$
由 (PC6) 可行。此时
$$
       \pi E_p/(4-X)\in\pi(J^u\mathbb Z_p[U,V])+(X^T).          \tag{PLN3}
$$
先保留 $Q_p^u\in J^u$。余下的 $\pi\Lambda_p$ 含整因子 $H_p$，而 $\pi Q_p^{N_p}$ 在 $(p^{b_p},X^T)$ 中。因 $4-X$ 为单位，可直接用 (PC5) 第一行，再乘回保留的因子。

### 3.1 同时保持全部低阶条件和真值

取任一 $C_0\in J^u$ 使 $C_0(a,b)=4^T G^u$。具体选择留到 §5。逐系数选 $0,\ldots,W-1$ 中的 $D$ 对应 $E_p-C_0\bmod p^{b_p}$，支撑只用这些表的并。令
$$
   D'=D-\operatorname{Taylor}_{(1,1),<u}(D),\qquad
   C_1=C_0+D'-\frac{D'(a,b)}{g^u}\eta^u .
$$
所减的 Taylor 式系数全是 $W$ 的倍数，因为每张表属于 $J^u$。又 $D'(a,b)$ 同时被 $W$ 与 $g^u$ 整除，二者互素。于是
$$
           C_1\in J^u,\quad C_1(a,b)=4^TG^u,\qquad
                    C_1\equiv E_p\bmod p^{b_p}.                 \tag{PLN4}
$$
这里的高次项只计 $[0,W)$ 的代表，没有支付 $\Lambda_p Q_p^{N_p+u}$ 的实际系数。

## 4. 只在固定次数上增加精度

由 (PLN4)，可写
$$
   C_1-E_p=p^{b_p}\sum_{\ell=0}^u J_\ell D_{\ell,p},\qquad
    J_\ell=(U-1)^\ell(V-1)^{u-\ell},\quad D_{\ell,p}\in\mathbb Z[U,V].
$$
在移了中心的单项式中除去整数公因数即可。记
$$
 \mathcal A_p=(\mathbb Z/p^{t_p})[U,V]/
                    (\Lambda_{p,U}(U),\Lambda_{p,V}(V)).
$$
在其中 $\Pi$ 可逆，因为模 $p$ 时减去 $g$ 后幂零，再用有限几何和逐层提升。$W/p^{b_p}$ 也可逆。因此逐 $\ell$ 取一个整数式 $Y_\ell$，满足所有
$$
     (W/p^{b_p})\Pi Y_\ell=D_{\ell,p}\quad\text{在 }\mathcal A_p.
$$
先按两个首一式化简各自的商，取两轴次数分别 $<h_p$ 的代表，再补零至 $h=\max h_p$，按 CRT 分别取系数于 $[0,M)$。设
$$
                  C=C_1-W\Pi\sum_{\ell=0}^u J_\ell Y_\ell .       \tag{PLN5}
$$
这样仍属 $J^u$，且 $C(a,b)=4^TG^u$。具体地，将 $C-E_p$ 按 $J_\ell$ 展开后，每个乘子代入 $\pi$ 都落入
$$
           p^{b_p}(H_p(X),p^{t_p})\,\mathbb Z_p[X].
$$
逐个乘子除以 $4-X$，再以 (PC5) **两行**同时使用，即可在模 $X^T$ 下改写成 $\mathbb Z_p[A^d,B^d]$ 中的元。乘回 $J_\ell$ 保留全部联合重数。连同 (PLN3) 和 §2，这证明了 (PLN2)。在这里只用两轴首一商到实际局部环的映射，不假设该映射单射。

## 5. 显式的逼近速度

取 $l=\lfloor\sqrt T\rfloor,\ n=4^TG^u,\ J_*=(U^l-1)^u,\ v=(a^l-1)^u,\ k=\lfloor n/v\rfloor$，置
$$
    C_0=kJ_*+\frac{n-kv}{g^u}\eta^u.
$$
因 $T\ge u,\ g=4G$，系数整，$(a,b)$ 的值正确。记
$$
 \begin{gathered}
    \beta=1+\|\eta\|^u/g^u,\qquad
    B_0= n\left(\frac{3^{dl}+1}{3^{dl}-1}\right)^u
                         +\beta(3^{dl}+1)^u,\\
    m=\max\{ul,\ \max_p[h_p+66s_p(N_p+u)]\},\\
    \omega=\max\left\{dul\ln5,\
      \max_p\left[d h_p\ln5+\tfrac54 T+
                      (b_p+u)d s_p(65\ln3+\ln5)\right]\right\}.
 \end{gathered}
$$
用 $|n-kv|<|v|$ 有 $\|C_0\|\le B_0$。由 (PC6)–(PC7)，$D$ 的总次至多 $m$，单个单项式权至多 $\exp\omega$。截掉 $<u$ 阶的 Taylor 和改写为普通幂，单项式所付的一范数至多 $u(1+2m)^u$，这些项权至多 $5^{du}$。最后 $Y_\ell$ 有至多 $h^2$ 个系数且各自小于 $M$。故
$$
 \boxed{\begin{split}
  4^T m_{T,1}\le\|C\|\le B_0
     &+\beta W(m+1)^2\{\exp\omega+5^{du}u(1+2m)^u\}\\
     &+ W\|\Pi\|(u+1)(1+5^d)^u h^2 M\,5^{2dh}.
 \end{split}}                                                       \tag{PLN6}
$$
第二行的 $M\le3^{c_3}5^{c_5}(\sqrt3\,5^{1/4})^T$，无该素因子时取 $c_p=0$。随 $T$ 变化的两类指数分别有 $5/4<\ln4$ 以及 $\sqrt3\,5^{1/4}<4$，而 $m$ 只线性增长。由 (PM3) 下界及此式得 (PLN1)。全部参数对每个 $T$ 可算，未主张这些巨大常数足以把无穷预算接到 $10^7$。

## 6. 复核

在本目录运行 `python3 -I -B code/phase_linear.py`。用 [code/phase_conductor.py](code/phase_conductor.py) 的局部多项式、整字典的两次修正与 SymPy。独立检验时对 $X^u,\ldots,X^{T-1}$ 直接取 $\pi J^u$ 的整像格，抽取 $\pi C/(4-X)$ 每一位检查整性，再用 Hermite 判别。给算法的整行列式倍数是 $d^{u+(u+1)+\cdots+(T-1)}$，来自只取 $(U-1)^k$ 的三角列。$d=3,5,9,15$ 的 14 组表最终含 86626 个非零项，7 组 $G>1$，5 组 $u\ge2$，4 组同时需要两处。最后一步前只有 8 组在整像内，修正后 14 组全过。另核 $C\in J^u$ 与 $(a,b)$ 上的精确值。有限样本没有当作极限误差证明。

只读研究贡献了逆元取零真值的线性式、固定精度代表和局部首一商的建议。此结论只刻画上界方法的强度。其输入需要已知 $g$，没有估计未知素因子或顺次揭示的概率。对全部 targets、parity、先前历史相同，不用 P-z0、P-proj 的任何放宽。
