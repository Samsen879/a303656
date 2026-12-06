# A pointwise signed estimate for the sharp native intermediate Fourier band

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The proof pays the original turning rows and bulk separately, retains both physical endpoint atoms, and does not assert a full Boolean short-window result. Run `python3 -I -B replay.py`.

**复验通过。** 取临界半径 $R_0\asymp X^{-123/1000}$，在 $v=X^{1/10000}$、$X/32<q\le X/16$、$H=CX^{2/3}$ 下，两原相位在 $X^{11/100}<|\xi|\le X^{59/500}$ 内的真实双高带符号贡献，均逐起点满足 $O(HX^{-1/500})$。临界层的估计只比目标多出 $1/10000$ 的幂次余量，因此必须分别保留临界层的 $D$ 和主体区的 $D^2$。两条 PR 的基准均核对为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。复验全程只读。 [冻结提交](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d) · [#2409](https://github.com/Samsen879/a303656/pull/2409) · [#2415](https://github.com/Samsen879/a303656/pull/2415)

### 原频率与素数门槛

令 $n=24/g$，同时旋转两行，取 $a>0,\ |b|<a$。写 $s=b/a,\ u=c/a$，则
$
m=\frac q4(u+\gamma)^2+M(q),\qquad
\gamma=\frac{bn}{aq},\qquad M(q)=\frac{g^2q+n^2/q-48}{4}.
$
原中心坐标 $x=(ac+be)/(2q)=(u+\gamma)/2$。因此原周期 $216d$ 的谐波 $h$ 对应 $\xi=h/(108d)$，在完成格 $L=864d$ 上对应 $h'=4h$。四个提升余类在 $4\nmid h'$ 时相消，在 $h'=4h$ 时恰好抵消两个周期的归一化差。令 $D=v^{29}$、$K=X^{59/500}$。原分支的有效导子满足 $c_\tau(h)\ge Q/|h|\gg X/(DK)\gg H$，所以整个指定频段都通过原高导子门槛，也与 #2409 已付的 $X^{7/30}(\log\log X)^{3/4}$ 平滑条带支撑分离。 [原导子及频率定义](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/ROOT_AUDIT.md)

对原 Brun 支撑中的每个 split 素数 $p\mid d$，字面条件 $p\mid m(m+24)$ 等价于四条直线
$
e-i c=\pm g(a+i b),\qquad i^2=-1\pmod p.
$
固定 $a,b$，行列式纤维的方向为 $(a,b)$。若 $b-ia\ne0$，每条直线至多截出一点。若 $b=ia$，则 $a+ib=0$，平行分支要求 $e-ic=0$，从而 $ae-bc=0$，与 $n\not\equiv0\bmod p$ 矛盾。因此各向同性时最多两点，固定 $a\bmod p$ 时总共至多 $4p$ 个三元组。CRT 给出每个 $a,d$ 至多 $864^2d\,4^{\omega(d)}$ 个兼容三元组。两个相位各自施加原模 216 门槛，求和保留原系数 $\rho(d)y_0(d)$，只在取上界时用其绝对值不超过一。 [原 Brun 权](https://github.com/Samsen879/a303656/pull/2276)

### 临界层、主体区和终端余量

取 $B=\lfloor X^{377/500}\rfloor$、$R_0=\sqrt{B/X}$。在固定的原窗口内，先把每个有限傅里叶系数的双端点差写成 $Z<Y\le Z+H$ 的高度积分，再按 $Y-M(q)$ 切分。临界层取 $0<Y-M(q)<B$，主体区取 $4^jB\le Y-M(q)<4^{j+1}B$。截面高度导数在切点的平方根奇性可积，所以切分精确相加。人工切点没有端点原子，原半开计数的上下半原子仍归原账。 [原端点公式](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/row_remainder_proof.md)

- **临界层。** 令 $z=Z+H-M(q)>0$。该层非空要求 $z\le B+H$，其截面宽度至多为整窗宽度，即 $O(\min(\sqrt{H/X},H/\sqrt{Xz}))$。因 $M'(q)\asymp1$，按整数 $q$ 求和得 $O(HR_0+\sqrt{H/X})$。每个 $q$ 的原始方向数为 $O_\epsilon(X^\epsilon)$，每个方向在固定 $d$ 下有 $O(4^{\omega(d)})$ 个原余类。频数乘 Poisson 归一化为 $O(K)$。因此临界层耗费
  $
  O_\epsilon\!\left(X^\epsilon DK(HR_0+\sqrt{H/X})\right)
  =O_\epsilon(HX^{-21/10000+\epsilon}).
  $
  这个估计只用真实深度范围、整数 $q$ 和截面宽度；没有把全窗的各向同性钳制套到截短窗口。

- **主体区。** 在固定 $Y$ 的一层令 $R^2=4^jB/X$、$S^2=\max(R^2,(Y-M(a^2))/X)$。该层在 $s$ 上的长度为 $O(R^2/S)$，因为 $M(a^2(1+s^2))-M(a^2)\asymp Xs^2$。把高度导数按 $Y/X$ 归一化并光滑延拓，得到权 $G$，满足
  $
  |G|\ll R^{-1},\qquad |G'|\ll SR^{-3}(1+KR).
  $
  由支撑长度得 $\|G\|_2\ll S^{-1/2}$、$\|G'\|_2\ll S^{1/2}R^{-2}(1+KR)$，故 $\|\widehat G\|_1\ll R^{-1}\sqrt{1+KR}$。真实壳层及 $q$ 门槛保留在至多两个 $b$ 区间里。完成仍使用 $bt\equiv(ae_0-n-bc_0)/L\bmod a$，保留 $a$ 与 $L$ 共有的全部素数幂。在互素部分使用原逆元系数 $h'n$ 的 Weil–Estermann 界。对 $a,h',d$ 求和，用上面的 $d\,4^{\omega(d)}$ 三元组界，再积分原高度并求和各层，得
  $
  O_\epsilon\!\left(X^{3/4+\epsilon}D^2K\,\frac HX\,R_0^{-1}\sqrt{1+KR_0}\right)
  =O_\epsilon(HX^{-32/10000+\epsilon}).
  $
  这里 $KR_0\asymp X^{-1/200}$。临界层较紧，取总损失 $\epsilon<1/10000$ 即达目标。 [原完成公式](https://github.com/Samsen879/a303656/blob/7838a933205c73f21d8853bb03fba8d3d2b1842c/analysis/r6_q4_native_signed_dyadic_start_average/README.md) · [Estermann](https://www.cambridge.org/core/journals/mathematika/article/abs/on-kloostermans-sum/DED1120FD0994F590EA6E980D07D0F43)

### 有限对照

取 $X=46656,\ H=1296,\ Z=22321$，得到 $B=3314$、$\lfloor D\rfloor=1$。原投影的正频率恰为 $353\le h\le384$，可用整数比较 $h^{100}>108^{100}X^{11}$ 和 $h^{500}\le108^{500}X^{59}$ 复算。我枚举全部原始行与两个相位，逐行核对了两项精确恒等式。完成格的指数多重集是把每个原 $R=ac+be\bmod216q$ 提升为 $R+216qj$、$0\le j<4$。高度切分的端点账则以有理数 $4[Y-M(q)]_+/q$ 为键，逐层抵消后与原两端完全相同。

| 相位 | 原余类 → 完成格余类 | 临界层 | 主体区 | 原路与完成路的总值 |
|---|---:|---:|---:|---:|
| 73 | $3956\to15824$ | $0.189652162559$ | $-1.313580087222$ | $-1.123927924663$ |
| 181 | $3956\to15824$ | $-0.930415960263$ | $2.132030412025$ | $1.201614451762$ |

每个相位有 100 行进入临界层、1150 行进入主体区，其中 32 行实际跨越切点。表中贡献为浮点值，指数与端点账的比较是精确的。素数门槛另穷举了 $p=5,13,17,29$ 的全部 $a,b$ 和八个 $g$。固定 $a,g$ 的最大三元组数依次为 $15,48,64,112$，各向同性纤维均恰有两点。最小对照是 $p=5,\ a=1,\ b=2,\ g=1$，原条件只留下 $(c,e)=(1,1),(2,3)$。该小 $X$ 的全窗对照只有 $d=1$，split 素数穷举是单独的局部门槛检验。

指定频带的终端余量已纳入上面的临界层支付。频带之外的双高余项和完整逐起点 Boolean 下界仍未解决。
