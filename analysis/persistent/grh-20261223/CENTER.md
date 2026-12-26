# 从真实投影中分离完整周期均值

## 1. 两个均值和两项偏差（P-GRH-25 · PROVED）

在 [MOMENTS §1](MOMENTS.md) 的原 (12) 和同一个全体历史上，$U$ 为所有目标非零的一个任意有限子面板。记
$$
 n=(h,g),\quad k=D/n=(A/C)(B/C),\quad D=[h,g]=r q^a,\quad p=2CD+1 .
$$
$E_p$ 为完整 $h\times g$ 周期内的命中数。对每颗素数，给定一个上界
$$
     E_p/n\le b_p,\qquad
     b_p=\min\left(\frac{A}{C},\frac{Z'_1}{C},
                              \frac1{2C}+\frac{\sqrt p}{n}\right)
                                                                     \tag{104}
$$
可用，也可改取任何较大上界。$Z'_1$ 如 [PAIRS (101)](PAIRS.md)。第三个上界由 [P140 §1.1](../n-tail-20261213/MOMENT.md) 所引 [PINNED (R2)](../n-tail-20261213/PINNED.md) 取整前的方差证明得 $E_p\le hg/p+\sqrt p$，再用 $D/p<1/(2C)$。

按共同阶合并，定义三列非负量
$$
     B_D=\sum_{p:D_p=D} b_p,\qquad
     S_D=\sum_{p:D_p=D} \sqrt{k b_p},\qquad
     T_D=\sum_{p:D_p=D} (p k^3/D)^{1/4}.
$$
求和只含 $U$。对每个 $q$，同时遍历 $D,D'$ 的 top 均为 $q$ 的所有有序对，$D=rq^a,\ D'=s q^{a'},\ d=(r,s)$。则
$$
 \boxed{\begin{split}
 \mathcal N(U)^2
  \le\sum_{q,D,D'}\frac{\kappa_q I([r,s])}{D D'}\bigg[
     &B_D B_{D'}\\
    +&d
      \left(S_D\sqrt{\frac dD}+\frac{T_D}{D^{1/4}}\right)
      \left(S_{D'}\sqrt{\frac d{D'}}+\frac{T_{D'}}{(D')^{1/4}}\right)
                                          \bigg].
 \end{split}}                                                       \tag{105}
$$
(105) 不要求 $p$ 很大，不调用分裂假设。保留了自配对及所有跨窗项。均值项里省掉了共同低位 $d$；在偏差项中两端都要另付，第一项随 $d/D$、第二项随 $D$ 衰减。

### 1.1 证明

固定一颗标签和 $d\mid r$。按 Haar 读两轴模 $d$ 的值，记条件命中率为 $\eta_{p,d}$。由 P140 (L3)，令 $v=(d,n)$，将命中点按两轴的模 $(h,d),(g,d)$ 分入 $d v$ 格，数目为 $N_i$。写 $b=E_p/n$。则
$$
 \int D\eta_{p,d}=b,\qquad
 V_p(d)=d^{-1}\int(D\eta_{p,d}-b)^2
           =\frac v{n^2}\left(\sum_i N_i^2-\frac{E_p^2}{dv}\right).
$$
每一个格对应的陪集大小是 $x=h/(h,d),\ y=g/(g,d)$。从 P140 的比值和方差计数，所有格中异点对合计至多 $xy=Dn/(dv)$，所有格的偏差平方和至多 $p$。第二句先用所有陪集对的均值，之后把选中格的中心改为本组均值，平方和只能更小。于是
$$
  0\le V_p(d)\le\min\left(\frac{b v}n+\frac k d,\frac{p v}{n^2}\right)
         \le b_p k\frac dD+\left(\frac{p k^3}{D^2}\right)^{1/2}.   \tag{106}
$$
末式用 $v\le d$ 及 $\min(x,y)\le\sqrt{xy}$。这里 $V_p(d)$ 中的 $b$ 必须是真均值。

同轮的两颗素数 $p,t$ 可相同。先对非负函数 $\tau_p\tau_t$ 用 D-CRIT (4)，给出 $I([r,s])$ 倍的 Haar 上界。然后在 Haar 下用 $d=(r,s)$ 条件化，得到 $\int\eta_{p,d}\eta_{t,d}$，理由见 [PRICE §1.3](PRICE.md)。**此时**才可把均值拿出。Cauchy 给出
$$
 D D'\int\eta_{p,d}\eta_{t,d}
     \le b_p b_t+d\sqrt{V_p(d)V_t(d)} .
$$
由 (106) 开平方，用 $\sqrt{x+y}\le\sqrt x+\sqrt y$，再将每个 $D$ 的三列求和，得到 (105)。这个证明从未在偏置历史下减 Haar 均值，也不把非负核随意视作正定。

### 1.2 检查

本目录运行 `python3 -I -B -S code/center.py`。在 $p\le310$ 的惰性素数、四类 parity 上，$p\le120$ 取所有非空非零目标，以上取 $1,2,3$ 与原点之和中的非空非零目标。4733 个投影逐格核 (106)，取较小值时 4231 项用方差界，502 项用比值界。对目标 1 的非空标签另以完整模 $d$ 方格核 212 个有序异素数对和 127 个自对，其中 30 项的协方差严格为负。
