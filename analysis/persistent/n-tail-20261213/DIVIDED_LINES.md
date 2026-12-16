# 平移幂与直线混合分母的公共消极点式

采用 [FULL_LIFT](FULL_LIFT.md) §2 的全部参数、$H,a_w,j,\Theta,\mathfrak b,s$。记 $N=|\Theta|$，$G,W,\theta_p,\Delta_p$ 按该篇，$x=X-a,\ y=Y-b$。下记 $h(F)=\ln\max(1,\|F\|_1)$ 为在 $X,Y$ 中的系数高度，$h_{xy}$ 则在 $x,y$ 中取。置
$$
       T_0=\lfloor D/(qU^{30})\rfloor,\quad L_0=\lceil K^{10}\rceil ,
            \qquad 1\le r\le U^{90000}=K^{9/10}.
$$
给任意 $r$ 对非负整数 $(i_t,j_t)$，可有重复，可任意大。给下标任意一个分组，允许组内共用同一个 $\lambda$。令
$$
       M_t=X^{i_t}Y^{j_t},\quad R_t=\lambda_t x+y M_t,\quad
                          R=\prod_{t=1}^r R_t .
$$
还可预先给一个非零有理齐次式 $E(x,y)$，次数不超过 $r$。这里只读协作提出在非匹配部分消极点，匹配部分另作进位，并以齐次式减少普通幂理想的额外阶数。以下同时控制不同的幂和所有重数。

## 1. 选择方向并吸收全部额外赋值（P-NTAIL-687 · PROVED）

有整数 $1\le\lambda_t\le L_0$，恰按给定分组相等，且
$$
 E(1,-\lambda_t/(a^{i_t}b^{j_t}))\ne0\quad(1\le t\le r).
$$
存在同一个非零整式 $B(X)$，满足
$$
 \boxed{\begin{gathered}
    \deg B\le 2T_0,\quad h(B)\le D/U^{1800},\quad
         0\le\ln|B(a)|\le D/U^{29},\\
 \text{若 }\mu\in\mathbb Z[X,Y],\qquad
              v_p\mu(\theta_p)\ge re\quad(p^e\Vert G),\\
    (B\mu/R)|_\Theta\in R_*,
         \qquad v_p(B\mu/R)(\theta_p)\ge v_p\mu(\theta_p)-re .
 \end{gathered}}                                                  \tag{DL1}
$$
结论的第二、三行对任意这样的一件 $\mu$ 成立。$B$ 不依赖 $\mu$。此外各 $|R_t(\theta)|>1$，$h(R)\le5qr$。不同组若幂相同仍可取不同切向。

### 1.1 坏方向只按一次原始权重选取

$|\eta-b|\ge b-1>L_0(a+1)+1$，而扭点上的单项式模为 1，故有末两界。每个匹配点的准确阶 $d'$ 满足 $D/(2q)<d'\le D/q$，故 $p\ge1+d'>L_0$ 及 $\ln p>K/2$。写
$$
              e=\min(v_p\Delta_{p,x},v_p\Delta_{p,y}).
$$
第 $t$ 因子在该处赋值 $\ge e$，若更大，因 $\lambda_t$ 是单位，必有 $v_p\Delta_{p,x}=v_p\Delta_{p,y}=e$。除 $p^e$ 约化即知至多一个可选的 $\lambda_t$ 坏。按组逐次选取，每次先排除前组值及使该组某个 $E$ 值为零的整数，至多 $r+r^2<L_0/2$ 个。在剩余中均匀选择，每个因子的每个坏事件概率至多 $2/L_0$，即使此前各组已固定。故可使
$$
 t_p=v_p R(\theta_p)-re,\qquad
     W_*=\sum_{t_p>0}e\ln p\le 2rW/L_0\le6rKD/L_0 .
$$
并未以此控制 $t_p$ 的大小。对每件因子用所在轨道的整范数，非零且模至多 $\exp(5q\varphi(d'))$。准确根来自模 $p$ 的原始匹配，在 $\mathbb Z_p$ 上赋值为整数。由此
$$
                          0\le t_p\le10r D/K .
$$
这个界允许所有因子在同一处同时坏。

置 $g_0=\exp W_*$。有 $g(x)\in\mathbb Z[x]$，常数为 $g_0$，次数至多 $m=\max_{t_p>0}\lceil t_p/e\rceil\le 10rD/K$（空集用零），其余系数在 $[0,g_0)$，满足
$$
               v_p g(\Delta_{p,x})\ge(m+1)e\qquad(t_p>0).
$$
归纳选 $[x^l]g$ 时，前缀值已被 $p^{le}$ 整除，$\Delta_{p,x}/p^e$ 是单位，故每处只规定模 $p^e$ 的一个剩余类，合并即可。因而 $h(g(X-a))\le W_*+\ln(m+1)+4qm$，不需以 $m$ 乘 $W_*$。

### 1.2 其余有限处一次处理

取有限环 $S=R_*/R R_*$，多项式一律用表值。由乘法行列式，$\ln |S|\le5qrN$。取 $l$ 足够大使 $x^l S=x^{l+1}S$，在此稳定像上 $x$ 可逆。在任一有限局部因子中，$x$ 非单位时，某个 $R_t$ 在剩余域为零，$M_t$ 是单位，故 $y$ 也是非单位，点即约化到 $A$。在 $p\mid Q$ 不可能（3 或 5 整除一个底数），其余情形按 P642 §2.2 正是 $\theta_p$ 的唯一分量。在其上 $x$ 幂零，在所有非匹配分量上 $x$ 可逆。这里也可直接用有限加法群按素数分解，$p\nmid Q$ 时在分根整环逐分量检验，$p\mid Q$ 时任一极大理想中都不可能有 $x$。所以
$$
              x^l f(X)=0\text{ 于 }S
$$
恰要求 $R$ 在全部非匹配分量整除 $f$，且不要求任何匹配分量。

在次数 $\le T_0$ 的整数一元式中，对该映射取各系数从 0 至 $\lfloor\exp(5qrN/(T_0+1))\rfloor$，不同式数严格大于 $|S|$。相撞作差得非零 $f$。若 $f(a)=0$，可逐次约去 $X-a$，因在稳定像上可逆，条件不变。由 $\|(X-a)u\|_1\ge(a-1)\|u\|_1$，范数不增。因此
$$
      f(a)\ne0,\quad h(f)\le5qrN/(T_0+1)+\ln(T_0+1).
$$
用 $N\le D^2/(qK)$、$q\le5U^{8000}$ 有 $5qrN/(T_0+1)\le25D/U^{1970}$，$4qm\le200D/U^{2000}$，$W_*\le6D K^{-8}$，两个长度对数至多 $4K$。取 $B=f(X)g(X-a)$，$m\le T_0$，并在 $a$ 用 $\ln a<3q$，得到 (DL1)。在匹配分量上只要用 $v_p B(\zeta_p)\ge t_p$ 即可。仅由二元抽屉得到的非零式未必在 $A$ 非零，不能直接代替这里的 $B$。

## 2. 所有截面使用同一乘子（P-NTAIL-688 · PROVED）

$C=a_w H B$ 是普通整数式，
$$
  h(C)\le D/U^{74},\quad 0\le\ln |C(A)|\le D/U^{28},\quad
         \deg C\le 3T_0 .
$$
由 P681 (FLI2)、(FS4)、(DL1) 得。任给整数普通式 $\mu$，假定
$$
        v_p\mu(\theta_p)\ge re+m_p[\mathfrak b]\qquad(p^e\Vert G).
                                                                  \tag{DL2}
$$
存在整数 Laurent 式 $P\in S_j$，使得
$$
 \boxed{\begin{split}
          L&=C\mu-RP,\qquad L|_\Theta=0,\qquad P|_\mathcal A=0,\\
      \max\{h(L),h(P)\}&\le\max(c,h(\mu))+D/U^{71}.
 \end{split}}                                                      \tag{DL3}
$$
这里 $P|_\mathcal A=0$ 表示在 $A$ 处模 $\mathfrak b$ 为零，$j=i+d_q$ 沿用 P682。特别地 $L\bmod R=C\mu\bmod R$，保留每个因子的完整重数。$M_t$ 的任意大次数可以影响 $L$ 的支撑，不影响 $P$ 的支撑。证明取 $v=(B\mu/R)|_\Theta$、局部数据为零，用 (DL1) 及 (FLI5)。在复处 $\ln\max(1,\|v\|_\infty)\le h(B)+h(\mu)$。高度再用 $h(R)\le5qr$，这个数小于 $D/U^{1000}$。

可以总取 $\mu=x^{s+r}$，或乘任意整数多项式。若 $W>D/U^{28}$，且 $\mu$ 在全表无零点，则 $P\ne0$。事实上
$$
 \sum_{p^e\Vert G}\min(e,v_p C(\theta_p))\ln p\le\ln|C(A)|
$$
由同余成立，给出至少一个匹配点在 $C$ 上非零。单纯对消极点的二元式作抽屉不能排除它已在全表为零。

## 3. 精确达到分母阶的截面（P-NTAIL-689 · PROVED）

记 $Z=\sum_{p\mid G}m_p[\mathfrak b]\ln p$。可以先取一个整系数非零齐次式 $E$，次数**恰**为 $r$，并在 §1 用它选方向，使 $\mu=E(x,y)$ 满足 (DL2) 及
$$
             h(\mu)\le Z/(r+1)+\ln(r+1)+4qr .                     \tag{DL4}
$$
即使 $Z$ 不小也成立。若 $W>c+D/U^{18}$，则 $L$ 在 $A$ 的最低项**恰为** $C(A)E(x,y)$，沿每一条 $R_t=0$ 的曲线取 $x$ 作参数后都是恰 $r$ 重，$P\ne0$。例外为 $Z$ 太大时，(DL4) 本身不一定给小高度。

### 3.1 证明

每个 $p^e\Vert G$ 用 $(\Delta_{p,x}/p^e,\Delta_{p,y}/p^e)$ 做一次整数系数的线性同余，模 $p^{m_p[\mathfrak b]}$。各系数取 0 至 $\lfloor\exp(Z/(r+1))\rfloor$，作差得 $E$，平移得 (DL4)。$W>c+D/U^{18}$ 时，P667 给 $\mathcal A\ne0$，故 $P(A)=0$，$R$ 的最低次为 $r$。因 $R_t$ 的 $y$ 方向一次系数是 $a^{i_t}b^{j_t}\ne0$，递归解出唯一形式支 $y=-\lambda_t x/(a^{i_t}b^{j_t})+O(x^2)$。由 §1 的选取，代入 $E$ 的首项非零。

任何过 $A$ 的复直线在 $|X|=|Y|=1$ 上至多有两点。竖线不交，其余写 $Y=\gamma X+b-\gamma a$，当 $\gamma\ne0$ 时两个圆重合需 $b=\gamma a$ 及 $|\gamma|=1$，与 $b>a$ 矛盾。常值也不交。$E$ 在复数上至多给 $r$ 条直线，若有一个表点为零，将有全轨道的 $\varphi(d')\ge(8/15)d'>2r$ 个点为零，矛盾。最后用 §2。

### 3.2 普通幂理想情形

若 $W\le 2D/U,\ W>c+D/U^{18}$ 且 $\mathfrak b=\mathfrak m^s$，则 $Z=sW$，局部坐标的行格高度为零。由 (RJ3) 与零比较，
$$
          (c-D/U^{18})s(s+1)/2\le s W,
                  \qquad s\le 5U^9 .
$$
因此只需 $r=\lceil U^{100}\rceil$，(DL4) 已给 $h(\mu)\le D/U^{89}$，(DL3) 给 $h(L)\le c+D/U^{71}$。一般情形不能用 $s(s+1)/2$ 代替局部长度。这里没有从一个齐次式的高精度同余推出该式为零。

## 4. 检查

运行 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/divided_lines.py`。在 60 个小表系统对 $R_*/R R_*$ 直接取乘 $x$ 的稳定像，幂次数取环阶的二进制位数，因每次真下降至少除以二。用独立的 $p$ 进单位根提升计算全部坏重数，98 次坏方向列表、22 处额外整除（其中 12 处多因子同时坏）。非匹配核用逐个行同余的 Smith 与 Hermite 计算，48 次取到非恒定 $f$。60 次人为加 $X-a$ 再移除。普通幂理想 $s=2$ 的两类数据均非零，120 次联合整数提升通过，60 次核验给定方向未消去首项，18 次高阶排除检验。另核 8 组参数端点。小表未满足 (FS0) 的巨大起点，只验独立代数步骤。极大幂指标在幂基计算时按准确阶取余，在真点切向不取余。

以上与各 parity、固定 targets 及此前全部 targets 无关，未改动 P-z0 或使用 P-proj。尚不能把 (DL3) 的小高度传给 $P$ 在真点处的某个既非零又有超过此高度的已知整除量的系数。
