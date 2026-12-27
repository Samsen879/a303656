# 素数重数和 Newton 多边形

## 1. 同时比较所有斜率（P-NTAIL-416 · PROVED）

设 $A=(A_1,A_2,A_3)$ 是三坐标皆非零的本原整数向量，$H=\ln\max_i|A_i|>0$。有理不可约的齐次整数式 $F$ 次数 $d\ge1$，$F(A)=0$。记 $h=\ln\|F\|_1,\ B=h+\ln(2d)+1,\ E=\sqrt{dB/H}$。在无穷处用通常绝对值，有限处 $|p|_p=p^{-1}$。写
$$
 s_{v,i}=\ln\frac{\max_j |A_j|_v}{|A_i|_v},
 \qquad \min_i s_{v,i}=0,\quad \sum_v s_{v,i}=H.
$$
对 $(i,j,l)$ 为任意排列、实数 $0\le t\le1$，定义
$$
 \Lambda_{ij}(t)=H^{-1}\sum_v\min(t s_{v,i},s_{v,j}),\qquad
 \rho_{ij}(t)=d^{-1}\min_{u\in\operatorname{supp} F}(u_i+t u_j).
$$
则
$$
        -22 E\le\Lambda_{ij}(t)-\rho_{ij}(t)\le12 E .              \tag{P1}
$$
这里的编号仅属本文。两函数都是连续分段线性的。$F$ 不含任一坐标因子，所以 $t=0$ 时两边函数都为零。下设 $0<t\le1$，两者都在 $[0,t]$ 内。取 $x=A_i/A_l,\ y=A_j/A_l$，令 $f(X,Y)$ 为 $F$ 在第 $l$ 坐标为 1 的仿射图上的多项式。它不可约，次数仍是 $d$，一范数不变。

### 1.1 加权截断给右界

简记 $\Lambda,\rho$。设 $e=d(\Lambda-\rho)>0,\ r=\lceil 8d^2/e\rceil,\ b=\lfloor r(\Lambda-e/(4d))\rfloor$。有 $5d\le b<tr,\ 8d^2\le re\le9d^2$。用权 $w(a,c)=a+tc$，记 $A_*(R)$ 为非负格点中 $w<R$ 的点数，$N(j)=(j+1)(j+2)/2$ 对 $j<0$ 置零。

取 $Q$ 支撑于 $w<tr-\mu$，其中 $\mu=d\rho$。截 $fQ$ 到 $w<tr$ 记 $P$。映射单射，因两个最低权部分相乘非零，且仍在窗口中。要求 $\deg P\le b$ 需 $J=A_*(tr)-N(b)$ 行条件。取 $F$ 中一项满足 $u_i+t u_j=\mu$，按 $(u_i,u_j)$ 平移格点。未覆盖的点在 $u_i$ 列或 $u_j$ 行中，故
$$
 A_*(tr)-A_*(tr-\mu)\le u_i r+u_j\lceil tr\rceil\le \mu r+d .
$$
于是可用维数差
$$
 D=A_*(tr-\mu)-J-N(b-d)
 \ge 3re/4-d^2/2-d\ge re/2 .
$$
$J\le A_*(tr)\le r^2$。各列系数取 $0,\ldots,\lfloor\exp(hJ/D)\rfloor$，如 [CURVE_MASS §1.2](CURVE_MASS.md) (C28)，按行输出计数再排除 $f$ 倍数的平移，取差可得 $f\nmid P$，并且
$$
 h_P\le h+\ln\|Q\|_1\le h+\ln A_*(tr-\mu)+hJ/D\le6rB/e .
$$
最后用 $2\ln r\le 2(r/d)(\ln(2d)+1)$ 和 $e\le d$。

当 $s_{v,i},s_{v,j}$ 同时正时 $s_{v,l}=0$。在此处可把 $P(x,y)$ 代为被截去部分的相反数，每项的 $a s_{v,i}+c s_{v,j}\ge r\min(t s_{v,i},s_{v,j})$。在其余处直接用次数 $b$ 齐次化。令 $M_v=\max_i|A_i|_v$，两类处同时给
$$
 |A_l^b P(x,y)|_v\le M_v^b
    \exp\!\big(\mathbf1_{v=\infty}\,6rB/e-r\min(t s_{v,i},s_{v,j})\big).
$$
若 $e^2H>126d^3B$，右侧之积小于 1，因 $r\Lambda-b\ge re/(4d)$，故 $P(x,y)=0$。对既约分数以分子分母绝对值最大者的对数为高度。由各处 $\max(1,|x|_v,|y|_v)\le\max(1,|x|_v)\max(1,|y|_v)$，$x,y$ 至少一个高度 $\ge H/2$。消去另一变量得非零 resultant，若两式都只含保留的变量则共享有理根，已矛盾。既约根分子分母都被去掉零根后的相应端系数控制。按行一范数得
$$
 H/2\le b h+d h_P\le 7drB/e\le63d^3B/e^2,
$$
矛盾。故右界成立。

### 1.2 互补斜率给左界

只需证有理 $t=k/n$，$1\le k\le n,\ (k,n)=1$。写
$$
 R_0=A_i^k A_l^{n-k}/A_j^n,\quad
 g=\Lambda_{ij}(t)+\Lambda_{lj}(1-t),\qquad
 m=d(\rho_{ij}(t)+\rho_{lj}(1-t)).
$$
有
$$
 h(R_0)=nH(1-g),\qquad
 \max_{u}(nu_i+ku_j)-\min_{u}(nu_i+ku_j)=n(d-m) .
$$
第一式在每处把 $\min(k s_{v,i}+(n-k)s_{v,l},n s_{v,j})$ 拆成两项，下标 $j$ 的量非零时另两量至少一个为零。第二式来自 $nu_l+(n-k)u_j=nd-(nu_i+ku_j)$。

设 $e=m-dg>0$，仍取 $r=\lceil 8d^2/e\rceil$，令 $N=N(r), R=N-N(r-d)-1\ge dr-d^2/2$。如 (C27)，有整数式 $G$，次数 $\le r$，$G(x,y)=0,\ f\nmid G$ 且
$$
 h_G\le\ln N+(rH+\ln N)/R .
$$
此处用齐次到 $r$ 的整数输出，系数取 $0,\ldots,M$ 时输出所在区间长至多 $MN\exp(rH)$，负号不增加长度。

代换 $X=Z T^n,\ Y=T^k$，分别除去 $T,Z$ 的公共单项式因子（即每一式内所有项的最大公单项式）。所得两式互素。事实上原二式在复环面只有有限公共点，由一元消元及不存在共同竖线可见，代换在环面上每个纤维只有 $k$ 点。若有共同非单项式因子，它有无穷多个环面零点，矛盾。消 $T$ 得非零整数多项式 $R_*(Z)$，如两式都不含 $T$ 则共享下面的根，已与互素矛盾。$T^k=y$ 的全部 $k$ 个根给出 $k$ 个不同的 $Z=x/T^n$，因 $(k,n)=1$。这些恰是 $Z^k=R_0$ 的全部根。清分母后的本原二项式整除 $R_*$（先在有理数上整除，再按每个素数模约化排除乘子分母）。比较首项和最低非零项得
$$
 nH(1-g)\le\ln\|R_*\|_1\le nrh+n(d-m)h_G .
$$
除以 $n$，如 [CURVE_MASS §1.1](CURVE_MASS.md) 得
$$
 15eH/(16d)\le (1-g-(d-m)r/R)H\le rh+2d\ln N\le5rB.
$$
所以 $e^2 H\le48d^3B$。两斜率的差之和 $\ge-10E$，减去互补一项的右界即得 (P1)。

### 1.3 对本题的两个应用和限制

取 $A=(9^L,25^L,1)$，$\theta=\ln9/\ln25$。仅 $(1,3)$ 这对坐标在同一处有两个正的 $s$，发生于无穷处。于是 $\Lambda_{31}(t)=\min(t,1-\theta)$，从 $t=1-\theta$ 和 $t=1$ 分别得到
$$
  -22E\le\max_{u}(\theta u_1+u_2)/d-\theta\le12E,\qquad
  -22E\le\deg_Y f/d-\theta\le12E .
$$
$\Lambda_{23}(1)=\Lambda_{12}(1)=0$ 给出 $\deg_X f/d\ge1-22E$ 和 $\operatorname{ord}_0 f/d\le22E$，这里 $f=F(X,Y,1)$。

改取 $A=(9^L-1,25^L-1,1)$，$U=9^L-1,\ V=25^L-1$。$\Lambda_{12}(t)$ 恰为
$$
        \frac1{\ln V}\sum_p\min(t v_p(U),v_p(V))\ln p .
$$
若从上一点的多项式平移而来，$h$ 最多增加 $d\ln2$。此式能分辨两底重数的比例，但没有按惯性或准确阶分桶。尤其不能把 $\Lambda$ 直接当作惰性素数的个数。这是纯算术结论，与 targets、先前历史和投影都无关。

### 1.4 数值自检

`python3 -I -B -S code/projective_curve.py`。精确格点计数 2496 次，参数与秩差 2868 组。对有正负号的二项式曲线和两种双底点做 12096 次比较，核了高度分拆、宽度恒等式及上下界，7393 次差值区间含零。未据此推测其余斜率。
