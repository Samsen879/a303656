# 后置任意多位的障碍所需的真实素数

## 1. 同一个筛对全部后置集合有效（P-NTAIL-134 · PROVED）

目标是允许 [DELAY.md (R15)](DELAY.md) 的 $H$ 增长。在选定真实素数和固定 targets 后，树可以按看到的值挑出要留到标记轮以后的数字。为处理这种选择，需要下列同时估计。这里只用 [NORM.md](NORM.md) 的固定环和 [HIGH.md §2](HIGH.md) 的局部解析证明，不假定 GRH，不引用未经核实的素数分布结果。

取 $r\in\{3,5\},k\ge2,D=r^k$，$M=60D$。$m_0$ 取模 30 的解 $m_0=1\bmod 2r,\ 2Dm_0=1\bmod(15/r)$。$a=1+2Dm_0$ 是模 $M$ 的单位。以下整数参数统一为
$$
     4\mid J,\quad J\ge 2^{170000},\quad D\le J,\quad T=2^J,\quad
      T\le t<2T,\qquad y=2^t,\quad N=2^{16}T,\quad Q=t^2 .
$$
下标 $t$ 是尺度号。给正权
$$
 W_t(p)=\frac{\mathbf1_{\,2^y<p\le 2^{y t^3}}}{pN!}
              \int_{\log p/y}^{2\log p/y} v^N e^{-v}\,dv .
$$
因为各 $t$ 的积分区间内部不交，且 $N$ 固定，分部积分得 $\sum_t W_t(p)\le1/p$。这避免逐块支付 $N$ 倍损失。

令 $A$ 为整数环或 $\mathbb Z[\zeta_r,w^{1/r}]$，$w=3,5$，次数 $n_A=1$ 或 $r(r-1)$，用 $r_A=1$ 或 $r$。$S_A(p)$ 对整数环恒为 1，另两环为 $p=1\bmod r,\ w^{(p-1)/r}=1\bmod p$ 的指示数。$d$ 下文只取与 30 互素、不超过 $L=2^{\lfloor y/t^6\rfloor}$ 的正整数。

**统一估计。** 每个 $(A,t)$ 有 $|v_A|\le1$ 和与 30 互素的无平方因子整数 $f_A$，$\prod_{q\mid f_A}(q-2)>1000$（$q$ 表示素数）。对全部 $d$ 同时有
$$
 \sum_{\substack{p\equiv a\bmod M\\p\equiv1\bmod d}} S_A(p)W_t(p)
   =\frac{\log2}{r_A\varphi(Md)}(1-v_A\mathbf1_{f_A\mid d})+R_A(d),\qquad
       \sum_d|R_A(d)|\le y^{-50}.                                \tag{A1}
$$
这里模数极大，只能对误差的**和**使用下文给出的范围。指数约取宽以令每步都在同一起点成立。所有截断参数只作有限存在与构造之用，不建议生成这些整数。

### 1.1 小导子和唯一的实例外

用模 $Md$ 的全部乘法字符作正交平均。按每个素数幂上字符可从中诱导的最小幂定义导子 $f$，相应模 $f$ 字符称本原。若 $f$ 中与 30 互素的部分不超过 $y^{4096}$，称为小导子部分，此时 $f\le y^{4100}$。在权的支撑上 $p>Md$，故可对本原字符改用模 $B=[60,f]$ 的诱导。$\log B\le Q$。

**零点。** 此处准确使用 [HIGH.md (L10)](HIGH.md) 的证明，$x=1+Q^{-3}$，在 $|s-x|\le1/400$ 有
$$
 -Z_A'/Z_A(s,\chi)=b(\chi)/(s-1)-
             \sum_{|\rho-x|\le1/200}1/(s-\rho)+E(s),\qquad
       |E|\le10^5 Q,\qquad \#\rho\le102 Q .                       \tag{A2}
$$
$n_A$ 和 $b$ 的约定见 [NORM.md §1](NORM.md)。为明确这里的统一范围，(L10) 只用 $Q\ge \exp(8\cdot 2^{160000})$ 和 $\log B\le2Q$，后一个界也适用于任意两模数的最小公倍数。这里 $t\ge2^J$ 保证前者。HIGH.md §2.2 的三条正性不等式原样适用。即使 $d$ 有平方因子，模奇素数幂降至素数的核仍有奇阶，故实代表在 $q\ge7$ 处只见一次幂。于是 $|\rho-1|\le Q^{-3}/10$ 内，平凡类无零点，非平凡类至多**一个**类有**一个**单实零点 $\beta$，其余全部排除。实代表可以写成模 60 的 $\theta_0$ 乘模各 $q\mid f_A$ 的非主二次字符，$f_A$ 是与 30 互素的无平方因子数。若 $\prod(q-2)\le1000$，则 $f_A\le10^6$，由 (N3) 排除。没有例外时置 $v_A=0,\ f_A=7\cdot11\cdot13\cdot17$。这些论断对每个环分别成立。

**取权。** 在 $s=1+\epsilon,\ 1/y\le\epsilon\le 2/y$ 取 (A2) 的第 $N$ 个 Taylor 系数乘 $(-1)^N\epsilon^{N+1}$，再对 $d\epsilon/\epsilon$ 积分。极点贡献 $b(\chi)\log 2$，可能的例外类贡献
$$
             -\int_{1/y}^{2/y}\left(\frac{\epsilon}{1+\epsilon-\beta}\right)^{N+1}
                                      \frac{d\epsilon}{\epsilon}.
$$
其它零点离展开点至少 $1/(11Q^3)$，解析项在半径 $1/800$ 的圆用上界。绝对收敛 Euler 积分的一次项恰为 $n_A\sum S_A(p)\chi(p) W_t(p)$，暂未截断。高次项用 HIGH.md §2.3 的求和，将该处 Taylor 阶换成 $N$，用 $(\log b)^N/N!\le4^N b^{1/4}$。

依次对其余零点、解析项、高次项、截去的一次项低端和高端，有如下五个误差上界：
$$
 \begin{gathered}
  102Q(22Q^3/y)^{N+1},\qquad (2\cdot10^5 Q/y)(1600/y)^N,\qquad
  (960/y)(8/y)^N,\\
  40(1+y)(6/N)^N,\qquad
  80\cdot 2^{N+1}y\exp(-t^3/4).
 \end{gathered}
$$
低端用 $v\le2,\ N!\ge(N/e)^N$，高端将 $e^{-v/2}$ 提出，余积分除 $N!$ 为 $2^{N+1}$，对 $p>2^{yt^3}$ 的全部整数用 $p^{-1-1/(2y)}$ 的积分上界。每项 $<y^{-50000}$。例如 $22Q^3+1600<\sqrt y,\ 2^{15}t<N\le2^{16}t$，$\log_2(N/6)\ge4$；$t^3/4>(N+50003t+10)\log2$。前一比较用 $2^{t/2}>2^{11}t^6$，从 $t=1024$ 逐次比较即可。

**回到余类。** 平凡类中 $n_A/r_A$ 个字符在指定单位处为 1。例外若存在，则其全部扭转的与 30 互素部分导子相同，均在小导子范围。正是 $f_A\mid d$ 时有 $n_A/r_A$ 个这样的字符，它们在指定单位处均取 $\theta_0(a)$。这些计数仍是 HIGH.md §2.3 的 CRT 正交性。把例外积分乘 $\theta_0(a)/\log2$ 定为 $v_A$ 即得 (A1) 主项。每模数的小导子字符数至多 $y^{8200}$，因为每个本原字符诱导至固定模数至多一种。又
$$
 b/\varphi(b)\le1+\omega(b)\le1+\log_2 b,\qquad
 \sum_{b\le ML,\ f\mid b}1/\varphi(b)\le(1+\log_2(ML))(1+\log(ML))/f . \tag{A3}
$$
第一式将第 $i$ 个不同素因子下界为 $i+1$。所以小导子合计误差 $<y^{-1000}$。

### 1.2 大导子所用的初等均方

对有限复序列 $u_j$，正整数 $H,R$，有
$$
 \sum_{f\le R}\sum_{\chi\bmod f}^*
     \left|\sum_{j\le H}u_j\chi(j)\right|^2
       \le (H+10 R^2\log(2R))\sum_{j\le H}|u_j|^2.               \tag{A4}
$$
星号指本原。证明时用本原字符的 Gauss 和。由 [NORM.md §4.2](NORM.md) 的换元及平方和法（一般字符在和内取共轭），
$\sum_{a\bmod f}\bar\chi(a)e^{2\pi i a j/f}=\chi(j)\tau(\bar\chi),\ |\tau|^2=f$。非单位 $j$ 时在模 $f/(f,j)$ 的投影核上取非平凡值即可。对本原字符求平方和后放宽到所有字符的 Fourier 系数，由正交性给出至多各既约分数上的加性平方和，因 $\varphi(f)/f\le1$。这些分数在圆周上间距至少 $1/R^2$。相应 Fourier 矩阵的行 Gram 矩阵对角为 $H$，相距 $\theta$ 的非对角绝对值至多 $1/(2\|\theta\|_{\mathbb R/\mathbb Z})$，用几何和。逐行从两侧排序取调和和，非对角总和至多 $R^2(1+2\log R)$。以 $2|uv|\le|u|^2+|v|^2$ 界二次型，再用 Cauchy 对偶即得 (A4)。

在模 60 的主字符处，把 $Z_A,1/Z_A,-Z_A'/Z_A$ 的系数分别写成 $\alpha,\gamma,\lambda$。它们在与 30 不互素处为零。记 $d_j(n)$ 为 $j$ 个正整数乘积为 $n$ 的有序表示数。按 (N1) 前的 Euler 因子描述，
$$
 |\alpha|,|\gamma|\le d_{20},\qquad 0\le\lambda(m)\le20\log m,\qquad
 \lambda(p)=n_A S_A(p)\log p\quad(p>5).
$$
逐素数幂把理想指数分配给至多 20 个有序位置即可。$d_j^2\le d_{j^2}$：在素幂处由两组有序分拆作非负整数 $j\times j$ 表的行列和，可逐行从未填满的列取到所需总和；不同分拆对的表不同。另有
$\sum_{b\le x}d_j(b)\le x(1+\log x)^{j-1}$，按前 $j-1$ 个因子求和。下文 $*$ 为 Dirichlet 卷积。用 $\ell(b)=\alpha(b)\log b$。截取下标至 $U=x^{1/10}$ 写 $\le$，其余写 $>$。由 $\ell=\alpha*\lambda$ 及 $\gamma*\alpha=\mathbf1_{\{1\}}$ 得
$$
   \lambda=\lambda_{\le}+\gamma_{\le}*\ell-
         \gamma_{\le}*\lambda_{\le}*\alpha+(\gamma_>*\alpha)*\lambda_>.   \tag{A5}
$$

固定 $2^y\le x\le2^{yt^3}$，$Y=\log x$，取 $y^{4096}\le R\le ML$ 实数。在 $R<f\le2R$ 的本原字符上，
$$
 \sum_f\frac1f\sum_\chi^*
       \left|\sum_{m\le x}\lambda(m)\chi(m)\right|
       \ \le\ x^{0.98}+ xY^{830}/R .                            \tag{A6}
$$
下界 $R$ 的开端与高导子严格大于 $y^{4096}$ 一致。只在 $f\le2ML$ 使用，故 $2ML\le x^{1/10000}$，而 $Y\ge y/2$。

**短变量项。** 对 (A5) 中第二、三项，外层短变量 $b\le U^2$，权的绝对值合计至多 $21Y d_{21}(b)$。内层为 $\alpha\chi$ 的和，第二项另有对数。用 (N5)，模 $[60,f]$ 的类必非平凡。分部求和后两项合计不超过
$$
   63Y^2 e^{2^{120000}}(60 f)^{20}x^{19/20}
                         (U^2)^{1/20}(1+Y)^{21}.
$$
这里 $\sum_{b\le U^2}d_{21}(b)b^{-19/20}\le(U^2)^{1/20}(1+Y)^{21}$。第一项代 $20 UY$ 即可。合计外侧 $1/f$ 及字符数给至多 $2R$ 的因子。用 $f,2R\le x^{1/10000}$，幂次至多 $.96+21/10000$。常数和对数可用
$2^{120000}+200+30\log Y<Y/1000$，由 $Y\ge y/2$ 和 $\log Y\le\sqrt Y$ 得出。故这一部分小于 $x^{0.98}/2$。

**两个长变量。** 余项的两个系数受 $d_{40}(m)$、$20Y$ 控制，变量 $m,n>U$。分成 $(H/2,H]\times(K/2,K]$ 的二进矩形，系数在范围外填零，非空贡献只需 $HK\le4x$。不超过 $9Y^2$ 块。每个 $n$ 的条件 $m\le x/n$ 用模 $H$、按 $1,\ldots,H$ 排序的前缀示性作有限 Fourier 展开。频率 0 的系数至多 1，其余 $j$ 的模至多 $1/(2\min(j,H-j))$，同样由几何和。每个频率的 $m$ 端只乘单位模相位，$n$ 端乘此系数。对每频率用 Cauchy 和 (A4)，两侧长度加上误差分别至多 $2H,2K$，因为 $H,K\ge U$。所以一块在 (A6) 左侧至多
$$
   \frac{1}{R}\,3Y\,
        \sqrt{2H^2(1+\log H)^{1599}}\ \sqrt{2K^2(20Y)^2}.
$$
用 $1+\log H\le2Y$，乘块数后小于 $xY^{830}/R$，这里 $2^{820}\le Y^{20}$。这证明 (A6)，且第一项留有余量。

### 1.3 合计大导子

在 (A6) 中把 $\lambda$ 换成只留一次素数项的系数仍成立。每个字符只多付 $40\sqrt x\,Y^2$，因为 $j\ge2$ 的 $p^j\le x$ 至多 $2Y\sqrt x$ 个，用上文余量。将 $f$ 按从 $y^{4096}$ 起的二倍区间求和，并用 (A3) 合并同一本原字符的重复权。对 (A1) 大导子部分各模数中的**未加权**素数对数和，取绝对值再求和，得到的界为
$$
 (1+\log_2(ML))(1+\log(ML))\cdot 3Y
     \left(x^{0.98}+xY^{830}/y^{4096}\right)
            \le x Y^{-1000}.                                    \tag{A7}
$$
这里每个求和先取本原字符，系数为 $n_A S_A(p)\log p$。对任意前缀 $p\le x$ 均按本原字符求和；到区间相减后 $p>2^y$ 才与诱导字符一致。末步用 $Y\le y t^3\le y^2$ 以及 $Y^{1100}<x^{0.01}$。大导子全体的外部导子均大于 $y^{4096}$，放宽到所列全部本原字符只增大绝对值和。

在截断区间内将 $W_t(u)$ 视作可微函数，权外不做延拓。则
$$
 |W_t(u)/\log u|\le1/(u\log u),\qquad
 |(W_t(u)/\log u)'|\le 6/(u^2\log u).
$$
用 $v^N e^{-v}/N!\le1$ 和积分端点的导数。分部求和，以 (A7) 处理两端和积分，界为 $2(\log(2^y))^{-1001}+6(\log(2^y))^{-1000}/1000<y^{-500}$。连同小导子即得 (A1)。

### 1.4 独立小验

`python3 -I -B -S code/windows.py`。用所有字符的正交公式反演出本原平方和，核过 264 组；在 5588 个有限前缀位置直接核对 Fourier 反演。五个固定环上用模素数的 $r$ 次根个数和分裂次数构造 Euler 系数，整数 $1\le b\le900$，六种短变量界，按 $\log p$ 的形式系数核过 27000 个 (A5)。在 $p\nmid30$、$e=\operatorname{ord}_r p>1$ 时，$w$ 在 $\mathbb F_p$ 已有 $r$ 次根，所有因子次数为 $e$；$e=1$ 时非剩余对应次数 $r$，因取 $p$ 次幂在一个根上乘非平凡的 $r$ 次根。程序另检验 $d_j^2$、(A3) 和一些端点比较。没有把小样本解释成 (A1) 主项在小参数上的误差检验。

## 2. 筛过任一后置集合后的余量（P-NTAIL-135 · PROVED）

仍用 §1 的 $J,T,r,k,D,M,a$。置
$$
 X_0=2^{2^T},\quad X=2^{2^{3T}},\quad \delta=T^{-1/4},\qquad
 R=(8T)^{16},\quad K=2J+1,\quad Z=T^{1/4}.
$$
这里 $\delta$ 只是一个因子大小参数。$V$ 取全部满足下式的素数：
$$
 \begin{gathered}
     X_0<p\le X,\quad p=a\bmod M,\quad p=1+2Dm,\quad
      m\text{ 无平方因子},\\
     3^{(p-1)/r},\,5^{(p-1)/r}\ne1\bmod p
             \quad\text{（分别都非 1）},\\
     D_p=[h_p,g_p]\ge p^{1/3},\qquad q\mid m\Rightarrow q\le p^{1-\delta}
                     \quad(q\text{ 素}).                         \tag{A8}
 \end{gathered}
$$
$m$ 与 30 互素，所有 $p$ 惰性，且 $D\mid h_p,g_p,\ D_p\mid Dm$，理由同 [DELAY.md §1](DELAY.md)。特别地，其余各素数位至多用第一位。称 $q\le p^{1/R}$ 为相对 $p$ 的小素数。

对每个有限的素数集合 $B\subset[7,\infty)$，若 $\sum_{q\in B}1/q\le J/64$，则
$$
   \sum_{\substack{p\in V\\q\nmid m\text{ 对每个 }q\in B,\ q\le p^{1/R}}}
                         \frac1p\ \ge\ T^{7/8} .                 \tag{A9}
$$
下标指对 $B$ 中所有相对 $p$ 小的素数都排除。另给两个上界。$d$ 为至多 $K$ 个互异的 $\ge7$ 素数之积，含 $d=1$；$q$ 为任一 $\ge7$ 素数。令 $1/p\le\pi_p\le2/p$。则
$$
 \sum_{p\in V:\ d\mid m}\pi_p\le2^{16}JT/d,\qquad
 \sum_{p\in V:\ q\mid m,\ q> p^{1/R}}\pi_p\le2^{16}J/q .          \tag{A10}
$$
第二个上界节省的 $T$ 用于抵消所有大素数的联合损失。这些估计没有预先固定决策树。

### 2.1 两种线性式的上筛

取偶数 $b>0$，$U\ge2$。对 $1\le i\le U$ 考察单式 $bi+1$ 或同时考察 $i,bi+1$ 都为素数的情形。令 $w=1$ 或 $2$ 分别表示两种，$z=U^{1/8}$。令 $\mathcal D$ 为 $\le z$ 且与 $b$ 互素的无平方因子正整数，$g(d)=w^{\omega(d)}/d$，
$h(d)=\prod_{\ell\mid d}w/(\ell-w)$。全部局部素数 $\ell$ 都大于 $w$。令
$$
     G=\sum_{d\in\mathcal D}h(d),\qquad
       g(d)\lambda_d=G^{-1}\sum_{d\mid e,\, e\in\mathcal D}\mu(e/d)\mu(e)h(e).
$$
有 $\lambda_1=1$，$|\lambda_d|\le1$。确实，将右边的绝对值分子写成 $h(d)\sum_{j\le z/d,(j,bd)=1}\mu^2(j)h(j)$，在 $G$ 中保留 $jv,\ v\mid d$ 的项，$\sum_{v\mid d}h(v)=h(d)/g(d)$。对各局部素数，考察的乘积被它整除恰有 $w$ 个剩余类。将整除该乘积的 $\lambda_d$ 之和平方，扩至所有 $i$。素数或素数对只需另付至多 $z$ 个小 $i$。主项为 $U/G$，因为
$$
  \sum_{d,e}\lambda_d\lambda_e g([d,e])
    =\sum_{v\in\mathcal D}\frac1{h(v)}
       \left(\sum_{d\in\mathcal D,\,v\mid d}g(d)\lambda_d\right)^2=1/G .
$$
用 $1/g((d,e))=\sum_{v\mid d,e}1/h(v)$ 及 Möbius 反演。误差至多 $z^4$，因为每对至多有 $[d,e]\le z^2$ 个余类。故计数不超过 $z+U/G+z^4$。

单式有 $G\ge (\varphi(b)/b)\log z$，由 [DEPTH.md §4](DEPTH.md) 按根基求调和和，删去 $b$ 的每个素因子时最多删该素数倒数的比例。双式中令 $i,j\le\sqrt z$ 均与 $b$ 互素，另令 $(i,j)=1$，则
$$
 G\ge \sum\frac1{ij}\ge \frac12
       \left(\frac{\varphi(b)}b\log\sqrt z\right)^2 .
$$
第一步按 $ij$ 的根基分组，局部至多 $2/(\ell-1)\le2/(\ell-2)$。第二步从不要求 $(i,j)=1$ 的乘积中扣去至多 $\sum_{\ell\ge3}1/\ell^2\le1/2$ 的比例，此处可对所有整数求和。于是两种计数分别至多
$$
    10\frac b{\varphi(b)}\frac{U}{\log U},\qquad
    1024\left(\frac b{\varphi(b)}\right)^2\frac{U}{\log^2 U}
                                    \quad(U\ge e^{16}\text{ 时用第二式}).       \tag{A11}
$$
前式用 $\log U\le\sqrt U$，后式用 $\log^2 U\le\sqrt U$。

### 2.2 (A10) 和需要剔除的素数

对 $b=2Dd$，$b/\varphi(b)\le3(K+1)$。写 $p=bi+1$，在 $i\le X$ 用 (A11) 和分部求和，得
$$
 \sum_{d\mid m}\pi_p\le
     \frac{2}{b}\left(1+30(K+1)(1/\log X+\log\log X-\log\log 2)\right)
                  \le 2^{16} JT/d .
$$
这里左边仍限素数窗，右边用 $\log\log X<3T$。第二式取 $d=q$，$b/\varphi(b)\le4$。若不空，$q>X_0^{1/R}$。由 $q\le p^{1-\delta}$ 得 $p\ge q^{1+\delta}$，从而
$$
            q^{\delta/2}<i=(p-1)/(2Dq)<q^R.
$$
第一不等式用 $q^{\delta/2}>4D$（$\log_2 q>2^T/R$）。故有上界
$$
        (2/b)\cdot40(1+\log(2R/\delta))\le2^{16}J/q .
$$
这给 (A10)。不加平方自由等额外要求时，单式证明还给
$$
       \sum_{\substack{X_0<p\le X\\p=1\bmod 2Dq^2}}\frac1p
                         \le 2^{10}T/(Dq^2).
$$
所以对 $q>Z$ 的平方合计不超过 $2^{10}T^{3/4}/D$。

再按 $x/2<p\le x,\ x=2^j,\ 2^T<j\le2^{3T}$ 分组。若 $D_p<p^{1/3}$，则 $p$ 整除某个 $9^i-1,\ i\le x^{1/3}$，至多有 $4x^{2/3}$ 个，由乘积的二进长度即得。其倒数和合计小于 1。

若有 $q\mid m,\ q>p^{1-\delta}$，写 $p=2Du q+1$，有 $u\le x^\delta$。固定 $u$，对 $b=2Du$，取 $U=x/b\ge\sqrt x$。由 (A11) 双式及 $b/\varphi(b)\le3u/\varphi(u)$，该段候选数至多
$$
         \frac{2^{16} x}{D\log^2 x}
              \sum_{u\le x^\delta}\frac{1}{u}
                  \left(\frac{u}{\varphi(u)}\right)^2 .
$$
按不同素数展开，$(q/(q-1))^2-1\le6/q$，故最后的和至多
$(1+\delta\log x)\exp(6\sum_{i\ge2}i^{-2})\le729(1+\delta\log x)$。
再用 $\delta\log x\ge1$，乘 $2/x$，并用 $\sum_j1/\log(2^j)\le2T$，得到整个窗的倒数损失至多 $2^{29}T^{3/4}/D$。

### 2.3 (A9) 的证明

在第 $t$ 个权窗中，用 $z_t=2^{\lfloor y/t^{10}\rfloor}$。先对所有 $q\in B,\ q\le z_t$ 禁止 $p\equiv1\bmod q$。其余所有 $7\le q\le Z$ 禁止 $p\equiv1\bmod q^2$。因为 $Z\le z_t$ 且 $(y t^3)/R\le\lfloor y/t^{10}\rfloor$，这包括该窗需要的全部小素数禁制。每个禁制的模数写为 $b_q$，它是 $q$ 或 $q^2$。有
$$
 \lambda=\sum_q\frac1{\varphi(b_q)}
 \le\frac76\cdot\frac J{64}+\sum_{i\ge7}\frac1{i(i-1)}
 \le J/48,\qquad
 P=\prod_q\left(1-\frac1{\varphi(b_q)}\right)
                  \ge e^{-2\lambda}\ge T^{-1/16}.                \tag{A12}
$$
用 $\log2>2/3$。现在在每个环的 $S_A(p)W_t(p)$ 上取包含排除，按选中禁制数截到 $2J$ 给上界，$K=2J+1$ 给下界。对实际触犯 $v>0$ 个禁制的素数，截到 $l$ 的权为 $(-1)^l\binom{v-1}l$。用到的 $d=\prod b_q$ 都在 (A1) 范围内，因为 $2K\le t^4$。它们互异，所以两个截断各自只付一次 $y^{-50}$。

把主项的截断恢复到全部子集，普通项和实例外项的合计绝对损失，在单位 $\log2/(r_A\varphi(M))$ 下至多
$$
                  2\sum_{l>2J}\lambda^l/l! < T^{-9}.
$$
用 $l!\ge(l/e)^l$，首项不超过 $(3/96)^{2J+1}$，后续比值小于 $1/96$。普通完整积为 $P$。例外若 $f_A$ 有未在禁制中出现的素因子，贡献为零。否则强制所有 $q\mid f_A$ 已选，例外绝对值至多
$$
                    P\prod_{q\mid f_A}\big(\varphi(b_q)-1\big)^{-1}
                       < P/1000 .
$$
因此各环的筛后和在 $[0.998,1.002]$ 乘 $P\log2/(r_A\varphi(M))$ 内，因 $\varphi(M)=16D,\ D\le J$。以整数环下界扣去两个根式环的上界，此处 $p\equiv1\bmod r$，故留下的正是对两轴非幂条件的一个下界。由
$(0.998-1.002\cdot 2/3)(2/3)/16>1/200$，所得至少为 $P/(200D)$。

所有权窗都包含在 $(X_0,X]$，用 $\log_2((2T)^3)<T$。按 $t$ 相加，以 $1/p$ 放宽总权，再扣除 §2.2 的三种损失，得左边至少
$$
        T^{15/16}/(200D)-1-2^{30}T^{3/4}/D \ \ge\ T^{7/8}.
$$
末步用 $T^{1/16}>1000J,\ 2^{30}<T^{1/8}$。由此得证。**没有把 $q\mid m$ 等同于 $q\mid D_p$。** 这里使用较强的算术排除，后续在实际命中数中必须用 $p$ 真正所需的数字。

### 2.4 核验

`python3 -I -B -S code/window_sieve.py`。取 48 组 Selberg 盒，直接以分数核对二次型、权模、平方和和下界，双式另核 228 个根类数。对 1024 种不同一次、二次禁制和例外组合复验完整交错乘积，1020 个奇截断验证误差方向。用 [DELAY.md §4](DELAY.md) 自 $10^7$ 至 $2\cdot10^7$ 的四个实际窗口，以 $7,11,13,17,19$ 的每种子集作禁制。$(r,k)=(3,2),(3,3),(5,2),(5,3)$ 时，(R9) 分别给 1759、571、923、177 个，最少各留 1131、364、575、114 个。每次以 $q\mid m$ 禁止得到的计数均不超过改用真实 $q\mid D_p$ 所得的计数。小窗只检查筛、阶和包含关系。
