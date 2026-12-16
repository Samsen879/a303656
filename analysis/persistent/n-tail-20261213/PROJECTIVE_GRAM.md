# 在全部权重上用 Mahler 量比较真实点和支撑

[P416](PROJECTIVE_CURVE.md) 原来使用多项式的一范数。这里把它替换成 Mahler 量，误差中的 $d^2$ 可减到 $d(1+\ln(2d)+h_0)$。先证明完整倍式空间能保住截断后仍看得见的维数，再沿不同方向做消元。只读分析提出在整数抽屉后用一个因子的 Mahler 量消元。

## 1. 方盒内选择整列（P-NTAIL-871 · PROVED）

设 $f\in\mathbb Z[X,Y]$ 有理不可约，非坐标因子，总次数 $d\ge1$，$T=1+h_0(f)+\ln(2d)$。给整数 $r\ge d$。把
$$
      \mathcal V=\{fQ:\ Q\in\mathbb Q[X,Y],
                              \ \deg_X Q,\deg_Y Q\le r\}
$$
视作边长 $r+d+1$ 的系数方盒内的有理空间。给输出坐标子集 $S$，坐标投影为 $\pi_S$。再指定坐标子集 $J$，要求 $G\in\mathcal V$ 在 $J$ 上为零。若该解空间在 $S$ 上投影的秩至少 $D>0$，则有这样的整式 $G$ 满足
$$
     \pi_S G\ne0,\qquad
     \boxed{\quad \ln\|G\|_1\le2\ln(2r+1)+100r^2 T/D.\quad}       \tag{PG1}
$$
$G$ 的所有系数都受控，含 $S$ 外的各项。可先把 $f$ 除掉内容，$T$ 只会变小。

### 1.1 高度上界

取 $X^iY^j f,\ 0\le i,j\le r$ 的全部整数移位格，体积 $V$。用 [P432 §§1.1–1.2](GRAM_MULTIPLE.md) 的方盒证明，写明改变的参数。交换轴使 $d_y=\deg_Y f\ge d/2$，$d_x=\deg_X f$。取
$$
    q=20r+1,\quad N=(q+1)r+1,\quad
    f_Z(t)=t^{-l} f(t,Zt^q),\quad n=\deg_t f_Z
$$
其中 $l$ 取最低幂。由 $Y\nmid f$ 有 $l\le d$，所以
$$
        4rd<q d/2-d\le n\le22rd,\qquad N+n\le45r^2 .
$$
仍取 $N$ 个一元移位，选行号 $i+qj$，用 $0\le i,j\le r$。相应列集满足 $k+l=i'+qj'$，$i'\le r+d_x,j'\le r+d_y$，均非负指数。选行在 $|Z|=1$ 时等距于所需方盒。余行投影至列集外满行秩，因为若有余行的非零组合支撑在列集内，则还原出的 $F$ 双次数 $\le r+d_x,r+d_y$，消元次数 $\le d_x(r+d_y)+d_y(r+d_x)\le4rd<n$，与 $f_Z$ 的 $n$ 个不同非零根矛盾，除非 $f\mid F$。后一种情形商双次数至多 $r$，只能用选行。这里不可约、无重根及从 $\mathbb Q(Z)$ 还原的步骤都与 P432 相同。

因此 (G2) 和判别式积分给
$$
 \ln V\le (N+n-1)h_0(f)+\tfrac n2\ln n+\tfrac{N+n}2\ln2
         \le100r^2 T .
$$
末步用 $(d/r)\ln(22rd)\le\ln(22d^2)+1$ 及 $45(\ln2)/2<16$。

### 1.2 丢掉核而保留两端

对 $\mathcal V$ 内 $J$ 坐标为零的空间，取 $\pi_S$ 的核，选若干坐标，使它们在该核上恰给一组对偶基。再令这些坐标为零，所余空间仍有原来的投影秩，且 $\pi_S$ 单射。确实每个向量可用唯一的核向量调成上述样子。

在整移位格逐个置相应坐标为零，格体积不增。若一个坐标非恒零，整格在此坐标的像为 $g\mathbb Z$，$g\ge1$。核基添上在该处取 $g$ 的原像是一组基，添入列与核的正交距离至少 $g$。维数都可在有理数上算，因为清分母保持这些等式。最后秩 $l'\ge D$，体积至多 $V$。按 [P432 §1.3](GRAM_MULTIPLE.md) 的正交立方体取余，得非零格向量长至多 $\sqrt{l'} V^{1/l'}$，故一范数至多 $(2r+1)^2 V^{1/D}$。这就证明了 (PG1)。若只在投影像中挑短系数，实处使用被截去的一端时会缺少高度界。

## 2. 双向的支撑估计（P-NTAIL-872 · PROVED）

令 $A=(A_1,A_2,A_3)$ 是三个非零整数、$\gcd(A_1,A_2,A_3)=1$，$H=\ln\max|A_i|>0$。设 $F$ 是 $d\ge1$ 次有理不可约齐次整式，$F(A)=0$。取
$$
 T=1+\ln(2d)+h_0(F),\qquad E=\sqrt{dT/H}.
$$
多元对数 Mahler 量在任一坐标去齐次时相同，因在单位圆各轴同除第三坐标的旋转不改变另两轴的平均，齐次因子模为 1。按 P416 记 $s_{v,i}=\ln(\max_j|A_j|_v/|A_i|_v)$，包括无穷处和普通 $|p|_p=p^{-1}$ 的有限处。对每个排列 $(i,j,l)$ 和全部实数 $0\le t\le1$，
$$
 \Lambda_{ij}(t)=H^{-1}\sum_v\min(t s_{v,i},s_{v,j}),\qquad
 \rho_{ij}(t)=d^{-1}\min_{u\in\operatorname{supp}F}(u_i+t u_j).
$$
则
$$
 \boxed{\qquad -138 E\le\Lambda_{ij}(t)-\rho_{ij}(t)\le128 E .\qquad} \tag{PG2}
$$

### 2.1 混合 resultant 界

对两件非零整式 $f,g$ 和非零 $R=\operatorname{Res}_Y(f,g)$，
$$
    h_0(R)\le(\deg_Y g)h_0(f)+(\deg_Y f)\ln\|g\|_1 .             \tag{PG3}
$$
在 $|X|=1$ 处，除有限多个取值外，令 $a$ 是 $f$ 的首系数，$\alpha$ 遍历其根计重。由 resultant 的根乘积公式及
$|g(X,\alpha)|\le\|g\|_1\max(1,|\alpha|)^{\deg_Y g}$，对数上界为 $(\deg_Y g)(\ln|a|+\sum\ln^+|\alpha|)+(\deg_Y f)\ln\|g\|_1$。积分用 [P402 §5.1](FIXED_LOGS.md)，也包括某一式不含 $Y$ 的情形。

### 2.2 权重截断

$t=0$ 两边为零，以下 $t>0$。在 $A_l$ 图取 $x=A_i/A_l,\ y=A_j/A_l$，$f$ 为 $F$ 去齐次，有理不可约、次数 $d$，无坐标因子。记 $\Lambda=\Lambda_{ij}(t),\mu=d\rho_{ij}(t),\ \Delta=d\Lambda-\mu$。设 $\Delta>0$，取
$$
    r=\lceil8d^2/\Delta\rceil,\quad
        b=\lfloor r(\Lambda-\Delta/(4d))\rfloor,\qquad
        S=\{(a,c)\ge0:\ a+tc<tr\}.
$$
均取非负整数格点。$8d\le r\le9d^2/\Delta$，$5d\le b<tr$，每个总次 $\le b$ 的单项式均在 $S$。由最低权齐次部分相乘，$\pi_S\mathcal V$ 的维数是 $a+tc<tr-\mu$ 的格点数。相对 $|S|$ 的损失至多 $\mu r+d$，因可搬移一个最低权支撑项 $(u,v)$，遗漏点只在前 $u$ 列或前 $v$ 行，数量至多 $ur+v\lceil tr\rceil$。

记 $P=\pi_S G$，要求 $P$ 在总次 $>b$ 的坐标为零，再将确定所有次数 $\le b$ 的 $f$ 倍式的一组坐标置零。取 $N(j)=(j+1)(j+2)/2$，共至多 $|S|-N(b)+N(b-d)$ 个坐标条件。余下投影秩至少
$$
 D=N(b)-N(b-d)-\mu r-d
     \ge 3r\Delta/4-d^2/2-d/2\ge r\Delta/2 .
$$
用了 $N(b)-N(b-d)=db+(3d-d^2)/2$。由 (PG1) 有 $G$ 使 $0\ne P,\ f\nmid P$，且
$$
         \ln\|G\|_1\le210 rT/\Delta .
$$
这里 $2\ln(2r+1)\le10(r/d)(1+\ln(2d))$，$\Delta\le d$。

在 $s_{v,i},s_{v,j}$ 同时为正的处，$s_{v,l}=0$，由 $G(x,y)=0$ 将 $P$ 换作 $P-G$，各项衰减至少 $r\min(t s_{v,i},s_{v,j})$。在其余处直接用 $P$ 的总次上界。乘遍各处得
$$
 \prod_v |A_l^b P(x,y)|_v\le\exp\{(b-r\Lambda)H+210 rT/\Delta\}.
$$
若 $\Delta^2H>128^2 d^3 T$，右侧小于 1，故 $P(x,y)=0$。由于 $H=h([x:y:1])\le h(x)+h(y)$，保留两坐标中高度较大者，消去另一坐标。$f\nmid P$ 保证 resultant 非零，且两式不可能都只含保留的变量而有共同根。按 (PG3)，
$$
     H/2\le b h_0(f)+d\ln\|P\|_1\le211drT/\Delta
                    \le 1899 d^3 T/\Delta^2 ,
$$
矛盾。第一步用有理根的高度至多整式的 Mahler 对数。这给出 (PG2) 的右界。

### 2.3 互补斜率

先取 $t=k/n$，$1\le k\le n,\ (k,n)=1$，记
$$
 R_0=A_i^k A_l^{n-k}/A_j^n,\quad
 g=\Lambda_{ij}(t)+\Lambda_{lj}(1-t),\quad
 m=d(\rho_{ij}(t)+\rho_{lj}(1-t)).
$$
由各处 $\min_i s_{v,i}=0$，
$h(R_0)=nH(1-g)$，因把 $\min(k s_{v,i}+(n-k)s_{v,l},n s_{v,j})$ 拆成两项恰给 $ng$ 对应的两份。$nu_i+ku_j$ 在支撑上的极差是 $n(d-m)$，用 $nu_l+(n-k)u_j=nd-(nu_i+ku_j)$ 即见。

若 $\Delta=m-dg>0$，改取 $r=\lceil8d^2/\Delta\rceil$。按 [P416 §1.2](PROJECTIVE_CURVE.md) 的齐次抽屉，有 $G$，总次至多 $r,\ G(x,y)=0,\ f\nmid G$，且
$$
 \ln\|G\|_1\le\ln N(r)+(rH+\ln N(r))/R,\qquad
 R=N(r)-N(r-d)-1\ge dr-d^2/2 .
$$
在 $X=Z W^n,\ Y=W^k$ 代入两式，各自去掉 $Z,W$ 的最大公共单项式。$f$ 的 Mahler 量不变，因 $|W|=1$ 时先旋转 $Z$，再将 $W$ 绕 $k$ 圈。$G$ 的一范数不增加。环面映射的纤维有限，原来无公共分量，故代入后仍互素。消去 $W$，所有 $W^k=y,\ Z=x/W^n$ 都给出根，恰是 $Z^k=R_0$ 的 $k$ 个不同根。其本原二项式因子所付 Mahler 对数是 $h(R_0)$。因此 (PG3) 给
$$
 nH(1-g)\le nr h_0(f)+n(d-m)\ln\|G\|_1 .
$$
用 $R/r\ge d-\Delta/16$，如 P416 §1.2，
$$
   \frac{15\Delta}{16d}H\le
       \left(1-g-\frac{(d-m)r}{R}\right)H
       \le r h_0(f)+2d\ln N(r)\le5r T.
$$
最后用 $\ln N(r)\le2\ln(r+2)\le2(\ln(2d)+r/d)$。故 $\Delta^2H\le48d^3 T$，两份差之和至少 $-10E$。由右界删去互补项得左界。连续性给全区间。

## 3. 真幂点的三角形（P-NTAIL-873 · PROVED）

取 $A=(9^L,25^L,1)$，$L\ge1$ 整数，$F$ 为经过该点的 $d$ 次有理不可约齐次整式。令 $\theta=\ln9/\ln25,\ H=L\ln25$，$E,T$ 如 §2，$C(X,Y)=F(X,Y,1)$。令 $P$ 为 $C$ 的 Newton 多边形，$P_0$ 为顶点 $(0,0),(d,0),(0,\theta d)$ 的三角形。则
$$
 \boxed{\quad d_{\mathrm H,\infty}(P,P_0)\le500d E .\quad}         \tag{PG4}
$$
这里是按 $\ell^\infty$ 距离的双侧 Hausdorff 距离。允许 $P$ 退化为一条线段。

事实上 $\Lambda_{31}(t)=\min(t,1-\theta)$，而 $\Lambda_{23}(1)=\Lambda_{12}(1)=0$，因为两底数互素，且无穷处第二坐标取最大。分别用 $t=1-\theta,1$ 和其余两式，由 (PG2) 得
$$
   -138E\le \max_{(a,c)\in P}(\theta a+c)/d-\theta\le128E,\quad
   \deg_Y C\ge(\theta-138E)d,\quad
   \deg_X C\ge(1-138E)d,\quad
   \min_{(a,c)\in P}(a+c)\le138Ed .
$$
从 $P$ 到 $P_0$ 只需纵坐标往下减至多 $128dE$，因为 $a\le d$。反向找近顶点。达到最大 $a$ 时 $c\le138Ed$，达到最大 $c$ 时 $a\le266Ed/\theta<400Ed$，最小总次项靠近原点。取凸组合给 (PG4)。

此处需要区分两种使用。对真点的**原坐标**直接付 $h_0(C)$，没有平移代价。若要在 $(1,1)$ 取初阶，则直接使用 (PG2) 需要 $h_0(C(1+X,1+Y))$，尚不能用原高度替掉。对本题的作用是限制假设中的小曲线形状，尚未从 (PG4) 排除大 gcd。

## 4. 反查

```sh
python3 -I -B -S code/projective_gram.py
python3 -I -B -S code/projective_curve.py
```

前者 90 个嵌入测试，60 个坐标截断，用整数辗转相除删掉 1212 维核。48 组非零投影均保有高次部分。30 组有理与区间常数测试。后者复验格点计数 2496 次、秩差 2868 次、各处恒等与宽度 12096 次。这里只检验共享的有限代数和原 (P1) 数值例，(PG2) 的 Mahler 积分由证明给出。结论与 parity、固定 targets 和全部先前 targets 无关，不用 P-z0、P-proj 意义下的删线或传递。
