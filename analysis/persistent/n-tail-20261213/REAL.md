# 两次与三次之间的矩及其临界重数

## 1. 让 pair 与 triple 使用同一个权（P-NTAIL-183 · PROVED）

沿用 [BATCH.md §1](BATCH.md) 的符号、面板和量词。任取 $0<\theta<1$，令 $\beta=1-\theta,\ d=2+\theta$。对任意正对称表 $h_{ij}$（含自项）和非负权 $w_i$，令
$$
 \begin{split}
 U_2&=\sum_{i,j} w_i w_j M(i,j) h_{ij},\\
 U_3&=\sum_{i,j,k} w_i w_j w_k M(i,j,k)
                          (h_{ij}h_{ik}h_{jk})^{-\beta/(3\theta)},\\
 \mathbb E_P\Big(\sum_i w_i\tau_i\Big)^d
                       &\le U_2^\beta U_3^\theta .                  \tag{R1}
 \end{split}
$$
允许对每轮、每份损失选不同的 $\theta$ 和表。因而 (B4) 也允许使用上述任意实阶，以右边作该项的 $\mathcal M_d$，$c_d=(d-1)^{d-1}/d^d$ 不变。这里 $d$ 为实数，与 [SHAPES.md](SHAPES.md) 的约数变量无关。

**证明。** 把 $b_i=w_i\tau_i$，$Z=\sum b_i$。若 $Z>0$，独立地以概率 $b_i/Z$ 抽三次。抽出的三个 pair 权为 $H_1,H_2,H_3$。对
$\prod H_i^{\beta/3}\cdot((H_1 H_2 H_3)^{-\beta/(3\theta)})^\theta=1$
用加权 Hölder，得
$$
 1\le(\mathbb E H_1)^\beta
              (\mathbb E (H_1 H_2 H_3)^{-\beta/(3\theta)})^\theta .
$$
乘回 $Z^{2\beta+3\theta}$，两个括号分别变为带 $b$ 的未归一化有序和。$Z=0$ 时同样成立。再对共同历史 $P$ 用一次 Hölder 和 (B1) 即得 (R1)。各次 Hölder 也可由把各因子除以其均值再逐点用加权算术几何平均得出。不需要关于三个 pair 独立的假设。$c_d$ 由同一导数计算。固定 $M$ 时 (R1) 只用有限次求和，可在每个有限面板上取各个表的下确界。所有表对应的上界都有效。

### 1.1 对所有阶幂同时求和

固定一轮 $q$，给定 $0<z,\ s=dz\le1/4$。若实权标签用 $W_i=1/H_i$，满足
$$
             \sum_{i:D_i=D} w_i D/H_i\le E D^z\qquad(D\ge1),       \tag{R2}
$$
取 $h_{ij}=[r_i,r_j]^{z\theta}$，则
$$
        \mathbb E_P Z^d\le
       \left(\frac{E}{q^{1-z}-1}\right)^d Z_2^\beta Z_3^\theta .
                                                                    \tag{R3}
$$
这里 $Z_j$ 是乘积，遍历所有小于 $q$ 的奇素数 $\ell$。局部对非负整数向量 $(a_i)_{1\le i\le j}$ 求和，$m=\max a_i$。全零给 1，其余取
$$
    I(\ell)\ell^{-m+z u_j},\qquad
    u_2=\sum a_i+\theta m,\quad
    u_3=\sum a_i-\frac\beta3\sum_{i<k}\max(a_i,a_k).
$$
(R3) 的右侧也控制 (R1) 右侧。确实，(B1) 右端给出 $I(R)/R$ 乘各端 $D/(L H)$，$q$ 幂各自独立求 $\sum_{\nu\ge1} q^{(z-1)\nu}$，余下正好为两张局部表。$\ell$ 的指数即 $a_i$，不必假设 $D$ 无平方因子。

置 $v=\log\ell,\ A=\ell^{s-1}$，
$$
     u=\frac{1+2\theta}{3}z,\qquad
     P_j(v)=e^{sv}+j e^{(s-z)v}+{\bf1}_{j=3}\,3e^{uv}.
$$
各自的局部和 $Z_{j,\ell}$ 满足
$$
  1+ I(\ell)P_j(v)/\ell\le Z_{j,\ell}
           \le1+ I(\ell)P_j(v)/\ell+256 A^2.                      \tag{R4}
$$
逐坐标增加时 $u_j$ 不减，故 $z u_j\le sm$。$m=1$ 直接分有几个 1。三端都有 1 给 $s$，恰两端给 $s-z$，而单端给 $u$。二元表的单端也给 $s-z$。$m\ge2$ 共有至多 $5m^2$ 项，$A<1/2$，且 $\sum_{m\ge2}m^2 2^{2-m}=22$。用 $I\le2$ 即证。两张表的全端和缺一端指数都完全相同，单端独占的第三种指数 $u$ 还会小得多。只在两次、三次矩的总和上做普通插值，无法得到这个局部式。

**数值反驳检查。** `python3 -I -B -S code/fractional.py`。取 $\theta=1/4$，将 (R1) 中间的点态式取四次方，对 fibrekit 的 56 个低位分布共 1138 个不同值组用有理数核验，四次根用 $2^{-80}$ 网格上整，常值情形直接计九次幂。选用的测试表在 31 套分布比 $h=1$ 严格更好，未声称处处最优。另以有理数 $y_\ell$ 代替 $\ell^{z/4}$，(R4) 的三种指数对应 $y_\ell^9,y_\ell^5,y_\ell^2$，单素数检验 33000 个幂数组，三个有限直积 9280 个元组的整表和与连乘完全相同。

## 2. 一条比二阶临界线更高的有效曲线（P-NTAIL-184 · PROVED）

取 [ENDPOINT.md (O7)](ENDPOINT.md)，用下标 0 或文字“旧”表示该篇 (O5) 的量。令 $x_0=2^{2048}$。对实数 $x\ge x_0,\ a=\log x$，定义
$$
 \begin{split}
  L(x,b)&=\int_1^x e^{bv/x}\frac{dv}v,\\
  e^b-e^{b/x}-L(x,b)&=x,\qquad a<b<a+2/a,\\
  s&=b/x,\quad \Lambda=L(x,b),\qquad T=T(x)=(e^b-e^s)/s,\\
  d&=1+e^b/x,\qquad z=s/d,\qquad
  B=b(1-1/d),\qquad K(x)=L(x,B),\qquad G(T(x))=x .
 \end{split}                                                     \tag{R5}
$$
不同于尾部命题 T，下文的 $T(x)$ 是一个对数阶的函数。对 $t=\log D$ 置
$$
   \log F_{\pm}(D)=
   \begin{cases}
     0 & t<T(x_0),\\
     y-K(y)\ \pm y^{1/5},\quad y=G(t)&t\ge T(x_0).
   \end{cases}                                                   \tag{R6}
$$
上下侧相距 $2y^{1/5}$（在对数尺度）。主要增量和次项可量化为
$$
 \left|\frac{x-f(T(x))/2}{x/(8a^2)}-1\right|\le\frac{100}{a},
 \qquad
 \left|\frac{K(x)}{2e^{1/4}\sqrt x/a}-1\right|\le\frac{12}{a}
 \qquad(x\ge2x_0).                                                \tag{R7}
$$
这里 $f$ 是 (O5) 的原函数。故 $F_-$ 已严格高于 (O6) 的全部包络，包括 P166 给出的任意顺序的原二阶障碍例。

**上界。** 对每个 $X\ge2x_0$，用递增整块和 (O7)。任取非负权 $w_i$、每个 parity、全部固定 targets 和任意合格历史。若只取 $D_i>\exp(X^4)$、且对全部 $D$ 有
$$
                   \sum_{i:D_i=D} w_iD_i/H_i\le F_-(D),
$$
则令 $Z_q=\sum_{i:\operatorname{top}(i)=q}w_i\tau_i$，有
$$
 \boxed{\displaystyle
   \sum_q \frac{\mathbb E_P(Z_q-10^{-5}\delta_q)_+}{1-\delta_q}
                          \le e^{-X^{1/5}/4}.}                    \tag{R8}
$$
实际上同一界控制逐轮先对大轮用 (R1)、小轮用二阶，再以 $c_d$ 定价的**上界之和**。下侧和接回有限面板分别见后文。这里不声称真实重数满足 (R6)。

### 2.1 存在性、导数和比较

本节各处的 $a>1400$，可用 $x^{1/30}>10^8 a^3$（在 $a=1400$ 直接以 $e>2.7$ 检查，之后比较对数导数）及 [ENDPOINT.md (O9)](ENDPOINT.md)。对 $a/6-1\le h\le a+2/a$，
$$
              1< h e^{-h}L(x,h)<1+2/h .                          \tag{R9}
$$
在 $[1,x/2]$ 用 $a e^{h/2}$。余段换元 $u=h(1-v/x)$ 得归一化积分
$\int_0^{h/2}e^{-u}(1-u/h)^{-1}du$。以 $1+u/h$ 与 $1+u/h+2(u/h)^2$ 夹，因 $h\ge232$，两端遗漏的指数尾及前段经归一化后的 $ah e^{-h/2}$ 均小于 $1/h^2$（$a\le6(h+1)$）。由此得式。

(R5) 方程左端在 $a$ 小于 $x$，在 $a+2/a$ 大于 $x$，后者可用
$(1+2/a)(1-1/a-2/a^2)>1+1/(2a)$ 和 $e^s<2$。对 $b$ 的偏导为
$$
        e^b-e^s/x-T/x=e^b(1-1/b)+e^s(1/b-1/x)>0
$$
（偏导式中 $T$ 用当前 $b$ 计算）。故有唯一规定的根。再用 $\theta=d-2=\Lambda/x+e^s/x$、(R9) 和 $e^{2/a}\le1+2/a+3/a^2$，得
$$
 |\theta a-1|\le5/a,\quad
 |B-a/2-1/4|\le5/a,\quad
 \left|T a/x^2-1-1/a\right|\le 8/a^2 .                            \tag{R10}
$$
其中 $B=b/2+b\theta/(2d)$，$Ta/x^2=(a/b)(1+\theta-e^s/x)$。特别 $\theta\in(0,1)$，且 (R9) 对 $B$ 给出 (R7) 第二式。令 $u$ 如 (R4)，由 $ux=(1+2\theta)b/(3d)$ 得 $|ux-a/6|\le1$，故
$$
                        L(x,ux)<100x^{1/6}/a .                    \tag{R11}
$$

对 $sT-\Lambda=x$ 求导，$\Lambda$ 视为 $\int_1^x e^{sv}\,dv/v$，其 $s$ 偏导恰为 $T$。所以 $T'=d/s$，$G'(T)=z$。再对根求导，
$$
 b'=\frac{1+(1-s)e^s/x}{e^b-e^s/x-T/x},\qquad
 d'=(d-1)(b'-1/x).
$$
代入前述区间得 $|xb'-1|\le4/a,\ |xd'|\le5/a$。从
$z'=((b'-s)/x-zd')/d$ 和 $B'=b'(1-1/d)+bd'/d^2$ 得
$$
 \frac{a}{3x}\le z\le \frac ax,\quad
 \frac a{4x^2}\le -z'\le\frac a{x^2},\qquad
 |xB'|\le6,\quad |K'|\le\frac{50}{\sqrt x\,a}.                    \tag{R12}
$$
最后用 $K'=e^{B/x}/x+B'(e^B-e^{B/x})/B$。这些不等式也证明了逆函数的定义域和凹性。

为核对 (R7) 首式，以下把 (O5) 的量记为 $b_0,s_0,w_0,\Lambda_0,T_0$。$a-4/\sqrt x\le b_0\le a$，故
$$
  \left|\frac{T-T_0}{x^2/a^2}-1\right|\le10/a,\qquad
                         0\le s-s_0\le3/(ax).
$$
旧切线在 $t=T$ 的值为 $D_0=x-\Lambda_0+s_0T$。用 $sT-\Lambda=x$，
$$
         0\le 2x-D_0\le 2L(x,b_0/2)+(s-s_0)^2 x T/2
                       \le 10 x/a^3.                              \tag{R13}
$$
这是把 $\int_1^x e^{hv}dv/v$ 从 $h=s$ 向 $s_0$ 作 Taylor，二阶导数至多 $xT$；第一项是旧式中两种单端选择。由 $T_0'(v)\ge v/\log v$，$T_0^{-1}(T)\in[x,x(1+2/a)]$。在该区间，
$$
 \left|\frac{-s_0'(v)}{a/x^2}-1\right|\le8/a,\qquad
 \left|\frac{T_0'(v)}{2x/a}-1\right|\le8/a .
$$
第一式直接用 $-v^2s_0'(v)=b_0(v)-1-1/\sqrt{v+1}$。第二式用
$T_0'=(1-(T_0+w_0'(s_0))s_0')/s_0$，其中
$|(T_0+w_0'(s_0))(-s_0')-1|\le 3/a$，$|(x/a)s_0-1|\le3/a$。
故 $-f''$ 除以 $a^2/(2x^3)$ 的相对误差至多 $24/a$。Taylor 给
$D_0-f(T)=-f''(\xi)(T-T_0)^2/2$。乘上 $(1\pm10/a)^2$ 后相对误差至多 $45/a$。由 (R13)，$2x-D_0$ 相对于 $x/(4a^2)$ 至多 $40/a$。这就证明了 (R7)。

### 2.2 全域切线上界

当 $x\ge2x_0$ 且 $y\in[x/2,2x]$，由 $T'=1/z$ 和 (R12)，
$$
     \frac{(x-y)^2}{512x}
                 \le x+z(x)(T(y)-T(x))-y
                 \le 128\frac{(x-y)^2}{x} .                       \tag{R14}
$$
实际可直接对 $\int_x^y(z(x)-z(v))/z(v)\,dv$ 用中值定理。在此区间内 $-z'\ge a/(32x^2)$、$z\le 2a/x$，另有 $-z'\le 8a/x^2$、$z\ge a/(8x)$。区间外且 $y\ge x_0$ 时，由单调性切线损失至少为 $x/2048$。又 $|K(y)-K(x)|\le200|y-x|/(\sqrt x a)$ 在中央区间成立。配方，线性项超过 (R14) 左端的部分不大于 $5120000/a^2$。外部直接用 $K(y)>0$，于是对所有 $t=\log D\ge T(x_0)$，
$$
        \log F_-(D)\le x-K(x)+z(t-T(x))-\tfrac12 x^{1/5}.         \tag{R15}
$$
若 $t<T(x_0)$，用 $zT=(x+\Lambda)/d<0.6x$ 也成立。

### 2.3 对轮求和

取 $x=\log q>X$，(R3) 用
$E=\exp(x-K-zT-x^{1/5}/2)$。先给 (R4) 的 Euler 项估计。由 [ENDPOINT.md §3.1](ENDPOINT.md) 所证的
$|\sum_{3\le\ell\le e^v}(\log\ell)/\ell-v|\le6$，对 $0<h\le b$，将 $e^{h v/x}/v$ 分部求和。它是凸函数，两个端值均小于 2，故
$$
 \left|\sum_{3\le\ell<q}\ell^{h/x-1}-L(x,h)\right|\le 48 .
$$
且 $\sum_{\ell<q}\delta_\ell\ell^{s-1}\le400$，这里及下文只计奇素数。按 $\log\ell$ 分四段。至 32 用 $2\sum_{n\le e^{32}}1/n\le66$。到 $x/a$ 用 $e^{sv}\le4$、$\delta_\ell=(\log v)/v$，分部求和对 $(\log v)/v^2$ 给至多 $4((1+\log32)/32+12(\log32)/32^2)$。至 $x/2$ 用 $2\sqrt x(a^2/x)(a+12)<1$。末段用 $2a/x$ 乘 $\Lambda+48$。又 $\sum A^2\le2$，$I-1\le2\delta$。利用 $\log(1+y)\le y$，由 (R4) 及 (R11) 得
$$
 \beta\log Z_2+\theta\log Z_3
      \le \Lambda+dK+3\theta L(x,ux)+10^4
      \le \Lambda+dK+300x^{1/6}/a+10^4.                          \tag{R16}
$$
对 $q$ 的幂，$-d\log(q^{1-z}-1)\le-dx+b+3$。代入 (R3)，$dzT=x+\Lambda$，故抵消后只剩
$$
       -x-\frac d2 x^{1/5}+b+3+300x^{1/6}/a+10^4
$$
作为矩的对数上界。转成 (R8) 的正部价格，额外乘数至多 $2(10^5 x)^2$。在 (R9) 前的起点以上，单轮费用至多 $q^{-1}\exp(-x^{1/5}/2)$。直接用所有整数求和并换元 $v=(\log n)^{1/5}$，上界为
$e^{-X^{1/5}/2}+\int_{X^{1/5}}^\infty 5v^4 e^{-v/2}dv<e^{-X^{1/5}/3}$，例如用 $5v^4\le e^{v/10}$。

余下 $q\le e^X$ 用二阶和 $s_*=1/(2X)$ 倾斜，每端指数 $s_*/2$。因 $t>X^4$、$y=G(t)$ 满足 $y^2\le t\log y\le t\log t$，有
$$
          \log F_-(D)-t/(4X)\le\sqrt{t\log t}-t/(4X)\le -X^3/8.
$$
低位乘积的局部首层至多 $12/\ell$，其余层合计至多 $256\ell^{-3/2}$，见 (R4) 的二元计数取 $\theta=0$。故对数至多 $12(1+X)+512$。top 和 $\sum_{\nu\ge1}q^{-\nu(1-1/(4X))}<1$。至多 $e^X$ 轮且 $\delta_q\ge1/X$。合计小于 $e^{-X^3/8}$，与前段合并得 (R8)。

**数值反驳检查。** `python3 -I -B -S code/curve.py` 用 85 位十进制数，展开积分的幂级数并分别求新旧逆函数。$x=2^{2049},2^{4096},2^{8192}$ 时，$(a\theta,Ka/\sqrt x,(x-f(T)/2)a^2/x)$ 依次约为 $(1.00141018,2.57235512,0.12526449)$、$(1.00070494,2.57020154,0.12513219)$、$(1.00035234,2.56912557,0.12506607)$。另在每点的 6 个不同倍数核 (R14)、(R15)，各自检查根、导数和局部指数区间。初估增量系数 $1/4$ 被这些值否定，重算时保留了旧函数的 $1/2$，得到 (R7) 的 $1/8$。小数只作诊断，证明使用上列实数不等式。

## 3. 靠近同一条线的下侧

本节只在**形式**模型中证明下侧。每个 $D$ 是无平方因子的奇数，$h=g=D$。一个标签的事件是两轴上的直线 $b=m a\bmod D$，$m$ 是单位。各素数处的斜率可由 CRT 任意拼接。它有零目标整线的大小及投影规则，但没有把标签关联到满足 (Y1) 的真实素数。

令 $X\ge4x_0$，
$$
  \mathcal Q=\{q\ {\rm prime}:X<\log q\le X+32\}.
$$
对每个 $q\in\mathcal Q$，置 $x=\log q$，$a=\log x$，其它量同 (R5)。可用的低素数为
$$
        \mathcal L_q=\{\ell\ {\rm prime}:x^6<\ell\le e^X\}.
$$
只对 $D=q r$ 且 $r$ 为 $\mathcal L_q$ 的无平方因子积、$T(X/2)\le\log D\le T(2X)$ 的格子取
$$
       C_D=\left\lfloor\exp\big(y-K(y)+10^5\log y\big)\right\rfloor,
         \quad y=G(\log D).                                       \tag{R17}
$$
其它重数为零。这里 $C_D\le F_+(D)$，因为 $y\ge X/2$ 且 $10^5\log y<y^{1/5}$。

### 3.1 一个长度仅为 $x$ 的停时窗（P-NTAIL-185 · PROVED）

对每个上述 $q$，存在一组无平方因子积 $\mathcal R(q)$，其素因子全在 $\mathcal L_q$，满足
$$
 \begin{split}
   T-101x\le\log r\le T-100x,\quad
    \sum_{\ell\mid r}\log(1+\ell^{-z})&\ge K(x)-20a,\qquad
    \sum_{\ell\mid r}\ell^{-z}\le100\sqrt x/a,\\
                 \sum_{r\in\mathcal R(q)}\frac1r&\ge x^{90}/q .    \tag{R18}
 \end{split}
$$
这个窗比 (O14) 的尺度窄。这里不需要正态局部极限定理。

**证明。** 给 $\ell\in\mathcal L_q$ 取 $v=\log\ell,\ A_\ell=e^{sv}/\ell,\ \lambda=\sum A_\ell$。按 §2.3 的分部求和，
$$
 \begin{gathered}
 |\lambda-\Lambda|\le a,\qquad
 \left|\sum v A_\ell-T\right|\le100x,\qquad
 \left|\sum \ell^{-z} A_\ell-K(x)\right|\le a,\\
                \sum \ell^{-2z}A_\ell\le3a,\qquad
          x/(2a)\le\lambda\le2x/a .                              \tag{R19}
 \end{gathered}
$$
为明确截点，按 $e^{hv/x}/v$ 计全段的误差至多 48（$h=b,B$）。去掉低端损失至多 $2(\log(6a)+12)$，高端至多 $44e^b/(x-32)$，这里 $\sum_{X<v\le x}v/\ell\le x-X+12\le44$。按 $e^{sv}$ 计第一矩时，全段误差至多 $12 e^b$，删去两端分别至多 $2(6a+6),44e^b$。对平方项用 $0<(s-2z)x<1$，所以至多 $e(a+12)$。结合 (R9)–(R10) 即得。

独立有放回地以概率 $A_\ell/\lambda$ 抽素数。置
$n_0=\lfloor\lambda-20\sqrt\lambda\rfloor,\ n_1=\lceil\lambda+20\sqrt\lambda\rceil$。累计的 $\log\ell$ 和首次达到 $T-101x$ 时停。以下条件同时发生的概率至少为 $1/2$。

* 停时 $n$ 在 $(n_0,n_1]$。单次均值至少 $x/4$，由 (R19) 和 $T\ge x^2/a$。故在两个端点，期望均距阈值至少 $4\sqrt\lambda x$，方向相反。各方差至多 $2\lambda x^2$，两次 Chebyshev 的失败概率和至多 $1/4$。
* 到 $n_1$ 无重复。用并集界失败概率至多 $2\sum A_\ell^2\le4x^{-3}$，因 $s\le1/4$。
* 至 $n_0$ 的 $\log(1+\ell^{-z})$ 和至少 $K-20a$。用 $u-u^2/2\le\log(1+u)\le u$，期望至少 $(1-21/\sqrt\lambda)(K-5a/2)\ge K-5a$，方差至多 $3a$。故失败概率至多 $3/(225a)$。
* 至 $n_1$ 的 $\ell^{-z}$ 和至多 $100\sqrt x/a$。期望至多 $(1+21/\sqrt\lambda)(K+a)\le4\sqrt x/a$，用 Markov 即可。

取这些成功路径到停时的素数积，不重复地组成 $\mathcal R(q)$。最后一步增加至多 $x$，两项辅助统计量单调，这给前三个条件。对每个这样的积，$n$ 由素因子个数唯一确定，所有可能次序的路径概率和至多 $n!\lambda^{-n}r^{s-1}$，后续抽样的条件只会减少这个上界。由 $\log n!\le n\log n-n+1+\log n$（积分再添末项），
$$
        n\log\lambda-\log n!\ge
     \lambda-(n-\lambda)^2/\lambda-1-\log n\ge\lambda-2a .
$$
这里用 $\log(n/\lambda)\le n/\lambda-1$。故同积概率和至多
$r^{-1}\exp(-\Lambda+3a+sT-100b)\le r^{-1}q x^{-97}$。
成功概率至少一半，故有 (R18)。

### 3.2 每个这样的积下方都有大量标签（P-NTAIL-185 续）

对 $r\in\mathcal R(q)$ 和任意一个 $p_0\mid qr$ 的素因子，均有
$$
                 \sum_{[q,p_0]\mid D\mid qr} C_D
                              \ge q x^{1000}.                     \tag{R20}
$$
即使要求新旧最后两个素因子都在每格内，也只少一个可自由删除的因子。

**证明。** 写 $D=qr/m$，$m\mid r,\ p_0\nmid m$。按 $m^{-z}$ 归一化抽 $m$。权和至少 $\exp(K-20a)/2$，而 $\mathbb E\log m\le x\sum_{\ell\mid r}\ell^{-z}\le100W$，其中 $W=x^{3/2}/a$。故 $\log m\le200W$ 的部分有至少一半的权。此时 $T-201W\le\log D\le T$，其中 $201W<T(x)-T(x/2)$ 由 (R12) 积分可见。故 $\log D$ 在 (R17) 允许的范围，且 $y\in[x/2,x]$。又 $x-y\le402\sqrt x$。用 (R14) 右端、§2.2 的 $K$ 变化界以及 $z\le a/x$，
$$
 \begin{split}
 y-K(y)+10^5\log y
 &\ge x-K(x)-z\log m-101a-128\cdot402^2-200\cdot402/a
                                               +10^5(a-1)\\
 &\ge x-K(x)-z\log m+10^4 a .
 \end{split}
$$
左端正且远大于 $\log2$，因为 $y\ge x/2$ 且 (R7) 控制 $K(y)$。取整至多损失一半，再按 $m$ 求和，得 (R20)。这说明若下侧只计完全同格的重数，将漏掉主修正 $K(x)$。

### 3.3 两种障碍（P-NTAIL-186 · NEGATIVE STRUCTURAL）

以下两结论用同一重数表 (R17)，斜率分别指定。记
$h_X=\prod_{3\le\ell\le\exp(X+32)}(1-1/\ell)$，只乘素数。按 §2.3 的分部求和，
$$
  h_X\ge\exp(-2(\log(X+32)+12))\ge X^{-3},\qquad
       \sum_{q\in\mathcal Q}1/q\ge20/(X+32)\ge10/X .               \tag{R21}
$$
第一个用 $-\log(1-t)\le2t$，第二个在长度 32 上用对数权和误差至多 12。

**任意固定的整块或拆轴次序，未截断的比例和。** 所有斜率均取 1。按 [ENDPOINT.md §1](ENDPOINT.md) 的规则将标签放在其最后一位，任意选 $0<\delta\le1/2$，对每一轮取低位 Haar。则
$$
       \sum_k \mathbb E_{\rm Haar}
          \left(\sum_{i\in R_k}\tau_i-\delta_k\right)_+>X^{85}.   \tag{R22}
$$
同一张表、同一斜率对所有次序同时有效。故凡在所有密度合格的历史下分别上界**未截断比例和的正部**，再求各轮总和的方法，都不能只靠这样的逐格上限。这包括 (B4) 加入 (R1) 后的所有分配。即便某个估计在真实面板的实际历史下可能更好，Haar 本身已满足逐轮密度上限。

事实上，对每个 $U=qr,\ r\in\mathcal R(q)$，取 $U$ 的最后一个素因子 $p_0$（按其最后一位）。在该轮之前所有两轴均已读完的素数中，要求恰好 $U/p_0$ 的素因子处两坐标相等。这一事件的 Haar 概率至少为 $h_X p_0/U$。可以在全过程一致地补入未用到的空块，或只按面板实际支撑取此要求。$U$ 中的每个素数都确实用到，由 (R20) 逐个指定即知。对同一个最后轮，不同 $U$ 的事件不相交。每个 (R20) 中的标签都落在该轮，并有 $\tau_i=1/p_0$，即使在 $p_0$ 处已经读过一轴也是如此。故正部至少为 $q x^{1000}/(2p_0)$。逐个相乘再用 (R18)、(R21) 就得 (R22)。这里没有用这个未截断量下界真实并集。

**自然升序整块，真实形式并集及 R01 的核。** 现在低素数上仍用斜率 1，每个标签在自己的 $q$ 上独立取均匀非零斜率。可固定这些斜率，使对任意 $0<\delta_k\le1/2$，
$$
          \sum_k\mathbb E_{P_{k-1}}
          \frac{(\alpha_k-\delta_k)_+}{1-\delta_k}>X^{85}.        \tag{R23}
$$
这里 $\alpha$ 是形式事件的**真实并集**，$P$ 是 [R01/S1 §3](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的表格核。它甚至允许后续轮只要保留已读坐标的分布，就用其它方式转移。全部低素数轮为空，没有 $\mathcal Q$ 中任何一个块是别的标签的低位。当 $\alpha=0$ 时原核给 Haar，之后这些低素数的边际分布保持。这个论证与预知未来后在空轮也可以任意指定有偏分布的规则不同。

于是对每个 $q$，在其 $\mathcal L_q$ 内，恰好 $r$ 的素因子处两坐标相等的概率至少 $h_X/r$，各 $r$ 的事件不相交。在此事件上有至少 $q x^{1000}$ 个标签在低位条件满足，取 $p_0=q$ 用 (R20)。若 $n$ 个斜率独立均匀，模 $q$ 的并集期望点数为
$$
             1+(q-1)^2\big(1-(1-1/(q-1))^n\big).
$$
原点必在，剩余各单位坐标对逐点计算。除以 $q^2$ 后，在上述 $n$ 下大于 $0.99$。故 $(\alpha_q-1/2)_+$ 的总 Haar 平均（对所需低位）在再平均斜率后至少
$0.49\,h_X\sum_{q,r}1/r>X^{85}$。取一个使该平均不减的固定选择，便对所有参数同时成立。不需随低位选择斜率。这里的面板仍有显然避点（例如两轴分别取 0、1）。(R23) 是对该准则的反例，不是形式覆盖，更未构造真实惰性素数。

**数值反驳检查。** `python3 -I -B -S code/crossing.py` 在两个小素数集上列 9124 条无重复有序路径，用有理替代权核对停时求和与按最后一次抽样合并的精确计数。五个素数的全部次序共核 (R22) 的 3720 个末位情形。另查 512 个低位单位情形、33 个循环斜率并集和 13034 个独立斜率数组的期望。在 $x=2^{2050},2^{4096},2^{8192}$ 检查 (R19) 主量、(R20) 的整数余量和停时窗位置。未声称在这些巨大整数上实际枚举。
