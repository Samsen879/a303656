# 以半周期替代共同阶的非零目标表

## 1. 同一张表处理几种共同指标（P-GRH-116 续）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这里在原 (12) 的同一历史、固定 parity 下估任一有限面板，目标每颗预先选一次。记
$$
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad k=D/(h,g),\quad C=M/D,\quad
 a=M/h,\quad b'=M/g,\quad L=ab'=C^2k .
$$
$p$ 均为 $3\bmod4$ 的素数。对任意
$$
       p>2^{39},\qquad q=P^+(D)>97,\qquad L\le31,\qquad z_p\ne0
$$
的整张表，有
$$
            \boxed{\qquad\mathcal N\le .013027136100799 .\qquad}       \tag{810}
$$
其中 $\mathcal N$ 是 (8a) 的实际并集范数。即同一价同时付 $C=1,k\le31$，$C=3,k\le3$ 及 $C=5,k=1$。特别地，三组的相互交叉已经包括。这里只在 [NONZERO §3.2](NONZERO.md) 的 $2^{24}<q\le2^{64}$（由 (370)）和 [TRANCHES (176)](TRANCHES.md) 最后三行的 $q>2^{64}$ 使用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。§4 合并其它表时再列出使用范围。

证明的关键是按 $M$ 计价，每个 $M$ 只有一颗候选。$Q=q^{v_q(D)}$，因 $C<q$ 仍有 $q=P^+(M),\ q^{v_q(M)}=Q$。写 $\widehat r=M/Q$。可把两坐标补上 $\widehat r$ 要求而实际不读的全部位，原过程仍忽略它们。若旧有深度不够，只补独立 Haar 位，在该轮密度的原上界内。新的估计不改变该面板的真实转移。不能把同样的单价用于 $C>1$ 的完整零目标。

## 2. 中心化和两个 gcd

本节允许 $K=31$ 或 $97$，要求
$$
                L\le K,\qquad L\sqrt p/M\le84\cdot10^{-6}.          \tag{811}
$$
$K=31$ 的第二式由 $M\ge2^{38}$ 自动成立。$K=97$ 在 $M\ge 2^{42}$ 时自动成立。设 $P=2.001,\ b=.5001$，故 $p/M<P$。记 $\eta_d$ 是在两坐标都给定模 $d\mid\widehat r$ 条件下的 Haar 命中比例，令 $\mu=M\eta_1$。由 [CENTER §1](CENTER.md) 的非零目标估计，
$$
  M\eta_d\le M/p+(L\sqrt p/M)(h,d)(g,d)
                    \le 1/2+.000084d^2,\qquad \mu\le b .
$$
对每个实际初始积仍能用 (434)。[NONZERO §1](NONZERO.md) 中先后应用条件密度上界的证明只用 (433)、完整支撑和同一终止轮。现在支撑改为 $\widehat r$，即使有些位实际未读也给同一 (435)，其中 $D,r,V_p(d)$ 换作 $M,\widehat r,V^M_p(d)=\operatorname{Var}(M\eta_d)/d$。均值表的互素筛正是 $p=2M+1$，所有 (436) 的表都可以原样用。

在实际有序对取 $d=(\widehat r_p,\widehat r_t)$。对一端写 $M=dq f,\ u=(h,d),w=(g,d)$，及
$$
     m=(a,f)(b',f),\qquad m_K(f)=\max_{i\mid f,\ j\mid f,\ ij\le K}ij .
$$
因为 $q>K$，有 $u=d(a,f)/a,\ w=d(b',f)/b'$ 及 $Luw/(Md)=m/(qf)$。两因子允许在同一素数上重叠。例如 $a=b'=f=3$ 时 $m=9$。这就是不能在 (800) 中仍取 $g(f)$ 的原因。

记 $E$ 为全周期命中数，$R_d$ 是命中点对中互异且第一、二坐标各自模 $u,w$ 相同的有序对数。[SIGNENERGY (792)](SIGNENERGY.md) 仅用这两个子群，故 $R_d\le hg/(2uw)$，不要求 $d\mid D$。在固定小格上分母为 $hg/(uw)$，每个小格概率 $1/(uw)$。所以
$$
 \frac{\mathbf E(M\eta_d)^2}{d}
   =\frac{L^2uw}{M^2d}(E+R_d)
   \le\mu\frac m{qf}+\frac{L}{2d}.
$$
式中 $\mathbf E(M\eta_d)^2$ 表示平方的期望。另在 Haar 下保留的频率至多 $uw$ 个，其中非常数每个系数模至多 $L\sqrt p/M$，由 SELECTOR (313) 乘 $C$ 得到。于是
$$
     \boxed{\quad V_p^M(d)
        \le\min\left\{\frac{P K m_K(f)}{q f},
                 \ b\frac{m_K(f)}{q f}+\frac K{2d}\right\}. \quad}       \tag{812}
$$
特别地，$m_K(f)\le K$，故
$$
 \mathbf E[(M\eta_d)^2]/d
        \le b^2+bK/q+\sqrt{P K^3/(2M)} < 1 .
$$
末项由两界中 $K/(2d)$ 和 $P K^2 d/M$ 取几何平均。最后一式对 $K=97,q\ge101,M\ge2^{38}$ 也成立。按 POWER §1.1 前的配对论证，给定共同低位后两端在 Haar 下分离，未中心化价格受 (365) 中每个 $M$ 一单位所控制。因此 (176) 对 $q>2^{64}$ 可付完整价格 $3610\cdot10^{-12}$。同样地，在 (711) 的无符号高片表可取 $w_{1p}=1$，直接使用 (712) 右端 $\widehat r$ 版本。与按 (711) 计的其它类型配对时，在 $\widehat r$ 的公因子 $d$ 上它们只读 $(d,r)$，原上界乘 $(d,r)/d\le1$，所以这个混合配对也成立。

## 3. 方差收据

在 $K=31$ 取 $x=\sqrt{m_K(f)/(qf)}$。[SIGNVAR §1](SIGNVAR.md) 的 (800) 从 (812) 直接成立，只须用 $m_K$ 代替 $g$。在 (801) 不再用 $L_0$ 取小，改用 $U=\sqrt K V$。第三、四列仍按 (802) 各扣有限个非负项，$m_K(l)\le K$ 且 $l$ 中素因子上限为 $31$。提取该部分后乘任意 $>31$ 的素数都不会改变 $m_K$。因此 (438) 的 $d,f$ 放大、余类筛及 Hölder 上界仍成立。表在 $l\le10^6$ 扣款。编译分支为 HALF_INDEX。两种尺度分开向上取整，所有中间减项向下、无负数借位，细节同 SIGNVAR §2。分母 $D$ 换成 $M$ 后阈值仍为 $2^{38}$。

平方价中的原均值至多 $.000161048107975580$，新偏差（含最后三行的完整价）至多 $.000008658167013157$。总和开方得 (810)。各片新偏差都不大于 **NONZERO 原版**的对应偏差，已经逐整数比较。这里未用 SIGNVAR 的较小数字上界新偏差。

~~~sh
bash code/halfvar.sh 105 113 4 1000 test
python3 -I -B -S code/halfvar.py test | cmp - code/receipts/halfvar_test.txt
bash code/halfvar.sh 15015 251 12 1000000
cmp .work/halfvar_15015_251_12_1000000.csv code/receipts/halfvar_15015_251_12_1000000.csv
python3 -I -B -S code/halfvar.py report | cmp - code/receipts/halfvar_report.txt
~~~

主表 CPU 44.462 秒以内。小表独立核 8610 个折扣格、624225 个周期格和 231 个尾组。另对 $p\le2^{20}$ 只验不要求大下限的恒等式及用真实 $\mu,p$ 和 $L$ 的两支上界。在 $q>97,L\le31$ 的 $33926+1564+197$ 颗上检验 133492 个模数，三种 $C$ 分别取 16 颗核实条件方差，计 134885 个 fibre 点和 1356 个条件矩。这里 $Q$ 直接取 $q^{v_q(M)}$，不能以全体素数幂的最大值替代。
