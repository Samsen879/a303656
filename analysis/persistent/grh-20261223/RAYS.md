# 将零和非零目标放进同一个方向平方和

## 1. 一个共同的正系数上界（P-GRH-38 · PROVED）

本篇无 GRH 输入。仍用 [ANGLES](ANGLES.md) 的真实两轴和 [MOMENTS (8a)](MOMENTS.md) 的实际历史，原 schedule C，任意有限惰性面板及任一 parity。每颗素数的目标在全部低位和行上固定。以 $r_p=D_p/q^{v_q(D_p)}$ 表示低位模数，$n=(h,g),\ k=D/n$。设
$$
      a_p=\frac{I(r_p)}{D_p},\qquad
      j(e)=\sum_{l\mid e}\mu(e/l)\frac{l}{I(l)} .
$$
此处 $\mu$ 在整数上为 Möbius 函数。$j(e)$ 是 [P26 (L3)](../n-tail-20261213/PROJECTIVE.md) 和 [P209 (W2)](../n-tail-20261213/WEIGHTED.md) 的同一个系数。只用奇数 $e$。在 $\ell,\ell^b\ (b\ge2)$ 处分别为 $(\ell-I(\ell))/I(\ell)$ 和 $\varphi(\ell^b)/I(\ell)$。故
$$
               0< j(e)\le\varphi(e)/I(e),\qquad j(1)=1 .
$$

### 1.1 只由原生算术决定的输入

对 $e\mid r_p$，用 $\mathcal R_e$ 表示模 $e$ 的原始二元向量 $(u,v)$ 对共同单位乘法取商。原始指 $(u,v,e)=1$，$e=1$ 仅有 $(0,0)$。令
$$
 \begin{split}
 \mathcal R_{p,e}
     &=\{(u,v)\in\mathcal R_e:\ e\mid u h_p,\ e\mid v g_p\},\\
 \xi_{p,e}&=\{(u,v)\in\mathcal R_e:
                      9^{vD_p/e}=25^{-uD_p/e}\pmod p\}.
 \end{split}
$$
第二行取出的类唯一，以下把它当作元素。由 P26 (L1) 的生成元证明，$(v,-u)$ 正好生成 $\theta_p(e)$，所以 $\xi_{p,e}$ 是这条线的零化方向，且属于 $\mathcal R_{p,e}$。也可用线包含 $(h,0),(0,g)$ 得到后一点。交非空的判别只需两个 gcd，
$$
  \mathcal R_{p,e}\cap\mathcal R_{t,e}\ne\varnothing
           \quad\Longleftrightarrow\quad e\mid[(h_p,h_t),(g_p,g_t)] .
                                                                    \tag{160}
$$
事实上每个素数幂有一个坐标为单位；逆向按各素数幂选取相应的单位坐标和另一个零坐标，再用 CRT。

令 $s_p$ 为 ANGLES 的零目标活跃标志，上界可以一律取 1 以免使用 parity。若某子族只估非零目标，可置 $s_p=0$。另取 $b_p$ 为所有允许的非零目标整体命中数 $E_p/n$ 的上界，$v_p(e)$ 为其 [CENTER (106)](CENTER.md) 中 $V_p(e)$ 的上界。仅估零目标时二者可置 0。可直接取
$$
 \begin{split}
 b_p&=\min\{A/C,\ 1/(2C)+\sqrt p/n,\ Z'_1/C\},\\
 v_p(e)&=\min\{b_p (e,n)/n+k/e,\ p(e,n)/n^2,\ Z'_1 J_1/C^2\}.
 \end{split}
$$
这里 $Z'_1,J_1$ 见 [PAIRS (101)](PAIRS.md) 和 [PRICE §1](PRICE.md)，末项由 (46) 的均值与上确界直接给出。亦可取 [PROJECT (128)](PROJECT.md) 更小的上界。设
$$
   c_p(1)=b_p,\qquad
   c_p(e)=\frac{\sqrt{e\varphi(e)v_p(e)}}{I(e)j(e)}\qquad(e>1).     \tag{161}
$$
允许再放大。实际计算上端时可先将 $c_p(e)$ 取成有理上界。

### 1.2 合并一格

固定 $(q,e)$，只对 $q_p=q,\ e\mid r_p$ 的标签求和，允许各颗给非负份额 $\beta_p$。对 $\theta\in\mathcal R_e$ 令
$$
  R_p=\beta_p a_p c_p(e),\qquad
  L_\theta=\sum_{p:\xi_{p,e}=\theta}\beta_p a_p(s_p-c_p(e))_+ .
$$
定义一个数
$$
 \begin{split}
   M(q,e)^2={}&\sum_\theta L_\theta^2
     +2\sum_p R_p\sqrt{\sum_{\theta\in\mathcal R_{p,e}}L_\theta^2}\\
     &+\sum_{\mathcal R_{p,e}\cap\mathcal R_{t,e}\ne\varnothing}R_pR_t .
 \end{split}                                                       \tag{162}
$$
末项为有序且含自项，$e=1$ 时 $M$ 就是 $\sum\beta_p a_p\max(s_p,b_p)$。还可用
$$
      M(q,e)\le\big(\sum_\theta L_\theta^2\big)^{1/2}
                  +\sum_p R_p
              \le\sum_p\beta_p a_p\max(s_p,c_p(e)).
$$
**结论为**
$$
 \boxed{\quad
   \sum_q\kappa_q\,\mathbb E_{P_{q^-}}
            \Big(\sum_{p:q_p=q}\beta_p\tau_p\Big)^2
      \le\sum_{q,e}\kappa_q j(e) M(q,e)^2 .
 \quad}                                                           \tag{163}
$$
因此 $\beta_p=1$ 也给出真实并集的 $\mathcal N^2$ 上界。若只取零目标、令 $s_p=1$，则正是 P26 (L3)。在非零端保留不同投影上的方差让两类可以**共用**这份平方和。混合项用到了非零端在全部兼容方向上的同一个平方和，并未给每条零线各付一次该端的总方差。

## 2. 证明

### 2.1 原历史先放大，随后才作 Fourier 分解

同轮一对 $p,t$ 令 $d=(r_p,r_t)$。保留原来的非负乘积，D-CRIT (4) 和两端各自的高位平均给
$$
  \mathbb E_{P_{q^-}}\tau_p\tau_t
       \le\frac{a_p a_t}{I(d)}\int f_p f_t\,d\mu,\qquad
                             f_p=D_p\tau_p .
$$
这里 $\mu$ 指低位 Haar。此后只在 Haar 上工作。把两轴补满，$f_p$ 是模 $r_p$ 的函数；投影到模 $e\mid r_p$ 正是 $D_p\eta_{p,e}$。所有操作仅用完整周期的占比。相同标签也成立。

在每个有限环面上按 Haar 归一化。分母恰为 $e$ 的两个坐标频率可按方向分为
$$
      (wu/e,wv/e)\pmod1,\qquad (w,e)=1,\quad
                     (u,v)=\theta\in\mathcal R_e .
$$
$e=1$ 为常数。两个字符之积取一方共轭，平均后按各坐标的有限几何和给出相同频率时 1，其余 0。字符个数等于环面基数，故可用它们作正交基。于是只在 $e\mid d$ 有共同分量。以 $F_p(e,\theta)$ 记该方向 $\varphi(e)$ 个系数的 Euclidean 范数。沿坐标按 $h_p,g_p$ 平移不改变函数，故只有 $\theta\in\mathcal R_{p,e}$ 才可能非零。由模 $e$ 投影的中心化平方和，
$$
    F_p(1,0)=E_p/n\quad(z_p\ne0),\qquad
    \sum_\theta F_p(e,\theta)^2\le e V_p(e)\quad(e>1,\ z_p\ne0).
$$
第二行仅从真方差中取分母**恰为** $e$ 的一部分，方向上不再重复计。

零目标活跃时，P26 (L1) 给 $f_p=r_p\mathbf1_{\mathcal L_p}$，在两坐标的同一平移和乘 2 后为一条核线。故每个 $e\mid r_p$ 仅有方向 $\xi_{p,e}$ 的 $\varphi(e)$ 个系数，模均为 1。这里也可直接在直线上求字符的有限和。若不活跃则全零。

### 2.2 为同一个 $j(e)$ 计三种配对

定义非负向量 $U_{p,e}$，坐标为 $\mathcal R_e$。对零目标取真活跃标志乘 $\xi_{p,e}$ 处的单位向量。对非零目标取
$$
      U_{p,e}(\theta)
            =\frac{\sqrt{\varphi(e)}}{I(e)j(e)} F_p(e,\theta).
$$
其范数不超过 $c_p(e)$，$e=1$ 同样成立。断言
$$
   \frac1{I(d)}\int f_p f_t\,d\mu
       \le\sum_{e\mid d} j(e)\langle U_{p,e},U_{t,e}\rangle .       \tag{164}
$$

* 两个零目标正是 [P26 (L2)–(L3)](../n-tail-20261213/PROJECTIVE.md) 的逐对证明。两线的相合分母为某个 $c\mid d$ 的全部约数。左边为真标志乘 $c/I(d)$，右边为同一标志乘 $c/I(c)$。这里先跨分母相加，不能声称每个分母单独被 $j(e)$ 控制。
* 混合时对每个 $(e,\theta)$ 用 Cauchy。零端给出的 $\sqrt{\varphi(e)}$ 恰好由非零端的系数吸收，用 $I(e)\le I(d)$ 即得。
* 两个非零目标时同样先用 Cauchy。右侧两个系数之积再乘 $j(e)$ 为 $\varphi(e)/(I(e)^2 j(e))\ge1/I(e)\ge1/I(d)$。可能为负的分量无需抵消。

### 2.3 同时消去 targets

若零端活跃，把 $\beta_p a_p U_{p,e}$ 中的 $\beta_p a_p(1-c_p(e))_+$ 留在真实方向，其余向量范数至多 $R_p$。对不活跃或非零情形只需留下范数至多 $R_p$ 的向量。所有余向量都非负且支撑在 $\mathcal R_{p,e}$。固定方向的和逐坐标不超过 $L$，故展开平方后分别用支撑上的 Cauchy 以及 (160)，恰得 (162)。对 (164) 求和即证 (163)。使用 $s_p$ 的上界只会增大 $L$，不需要把同一个 $z_p$ 改成随 $e$ 变化的值。

## 3. 重放

本目录运行 `python3 -I -B -S code/rays.py`。对 $7\le p\le600,\ r\le30$ 的真实惰性素数，遍历四个 parity，取目标 0、1 和 $(D-1,0)$ 处的值，去重并删空。按完整 $D\times D$ 网格计解集。对同轮有序配对以
$$
      \sum_{(w,e)=1}\exp(2\pi i w x/e)
                         =\sum_{l\mid(e,x)}l\mu(e/l)
$$
核内积，该式将互素指示函数展开再作几何和即得。528 个非空表、3884 次完整配对、20084 个方向内积，2228 项严格负，424 个混合配对有 $d>1$。逐次核准 Parseval、(106) 的方差界、(164) 的三个分支与原低位直接计数。另对 $1\le e<50$ 奇、各自 lcm 为 $e$ 的两套约数核 (160) 共 881 组，其中 336 组无共同方向。两方向四标签的 30000 个人工选择核对 (162) 放掉支撑限制后的合并。
