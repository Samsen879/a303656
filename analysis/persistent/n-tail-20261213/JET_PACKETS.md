# 一次素数扩张的准确整系数代价与真实轨道的平均界

接 [JET_PROPAGATION](JET_PROPAGATION.md)。先求一个父轨道上，所有同素数子方向同时要求重数时的精确局部代价。再把 (JP1) 的总量用任意共同阶的包估计，得到一致的幂次节省。两条做法均由只读复核提出。以下 $q_O$ 用 P594 的全素数幂定义。

## 1. 一步的局部优化（P-NTAIL-602 · PROVED）

取 $d$ 奇，$\theta\in O$ 阶 $d$，$p>2$ 为素数且 $p\nmid d$，$\xi$ 为本原 $p$ 次根，$R=\mathbb Z[\theta_1,\theta_2]$。对 $\mathbb F_p^2$ 中的 $p+1$ 个一维子空间 $\lambda$ 给非负整数 $t_\lambda$。求 $C\in R[X,Y]$，$C(\theta)\ne0$，在
$$
                 (\theta_1\xi^u,\theta_2\xi^v),
         \qquad (u,v)\in\lambda\setminus\{0\}
$$
都至少 $t_\lambda$ 重消失。则在 $p$ 的任何延拓处，$v(p)=1$，有
$$
 \min_C v(C(\theta))=B
     :=\max\left\{\max_\lambda t_\lambda,\
                \left\lceil\frac1p\sum_\lambda t_\lambda\right\rceil
               \right\}.                                         \tag{JK1}
$$
而且有同一个 $C$ 使 $C(\theta)=p^B$。

**构造。** 取整数 $0\le b_\lambda\le B-t_\lambda$，使 $\sum b_\lambda=B$，依次分配即可，因上限总和至少 $B$。对每个 $\lambda$ 取模 $p$ 的非零法向量 $(i,j)$，两分量取非负代表，乘
$$
                \Phi_p\big((X/\theta_1)^i(Y/\theta_2)^j\big)^{b_\lambda}.
$$
在指定 $\lambda$ 上外层不消失，在其它每条线上至少有 $b_\lambda$ 重零。因此总乘积在各线上至少有 $B-b_\lambda$ 重，且在父点取所需值。

**下界。** 逐线一元代入如 (JP2)，所有 $p-1$ 个共轭均被要求相同重数，所以 $C(\theta)\in p^{t_\lambda}R$。另取 $\pi=\xi-1$，令 $e$ 为
$$
             C\big(\theta_1(1+\pi U),\theta_2(1+\pi V)\big)
$$
的最小系数赋值。除以达到最小值的系数并约化到剩余域，有非零式 $P$。次数至多 $(p-1)e$，因为总次 $h$ 的项至少有赋值 $h/(p-1)$，见 P525。每个所给的非零 $(u,v)$ 模 $p$ 后仍是至少规定重数的零点。原来的坐标 $(\xi^u-1)/\pi,(\xi^v-1)/\pi$ 是整的，余数分别为 $u,v$，Hasse 系数清去同一常数后仍为零。

在 $\mathbb F_p^2$ 的全部点上，非零多项式 $P$ 的消失阶之和至多 $p\deg P$，系数允许在扩域。将各竖直线因子 $(U-i)$ 除尽，每除一次少 $p$ 个重数，剩下在每条线上非恒零，一元消失阶支配原点的二元阶，总和至多 $p$ 乘余式次数。于是
$$
                 (p-1)\sum_\lambda t_\lambda\le p(p-1)e .
$$
$e\le v(C(\theta))$。$p\nmid d$ 时 $R$ 中非零元素的赋值为整数，见 [P525 §1.2](TORUS_INTERPOLANT.md) 只需不分歧部分的构造，任一延拓下可将本原根同时作共轭。故可向上取整，证毕。此处没有在有限处合并同一轨道的不同素数。

特别地 (JP2) 可将 $\max (g_{O'}-\gamma)_+$ 加强为它与 $p^{-1}\sum_{O'\to_p O}(g_{O'}-\gamma)_+$ 的较大者。一条线对应一条子轨道，由 CRT 即知。对有理整式 $F$，所有延拓都有 $v(F(\theta))\ge B$，故 $F(\theta)\in p^B R$。具体地在幂基上用全部嵌入的 Vandermonde 逆阵，行列式在 $p$ 处为单位，故各整数系数均被 $p^B$ 整除。再按 P598 扣回与 $\mathfrak a^k$ 重叠的一份即可。即使收齐全部 $p+1$ 个方向，这种局部方法对相同重数的代价也至多是单个方向的 $1+1/p$ 倍再向上取整。

## 2. 用 9 和 25 的真整除降幂（P-NTAIL-603 · PROVED）

取 (JP6) 的 $H,B,J,L$，奇阶轨道 $O$ 阶 $d$，$\gamma\ge3/H$。则
$$
              \Gamma_\gamma(O)\le
            10^{63}L^{14}\frac{H^{2/3}}{d^{5/6}}.                  \tag{JK2}
$$
由 (JP13) 的粗权重也可以用 $O(H L^3/d)$。在小 $d$ 处 (JK2) 减少了 $H$ 的次数。没有把此式用在 (9) 所有同素数方向的和上。

### 2.1 带重数的同核包

用 [P346 (U12)](NEWTON_BOX.md) 的条件和记号，允许每个 $\Lambda$ 的包为整数 $M_\Lambda>1$，与 15 互素，包间两两互素，且对每个 $(i,j)\in\Lambda$ 有 $9^i25^j\equiv1\bmod M_\Lambda$，令 $P_\Lambda=\ln M_\Lambda$。则 $Z\ge10^6,\ T\ge100\ln(100Z)$，各格指数至多 $Z$ 时仍有
$$
          \sum_{P_\Lambda\ge T}P_\Lambda
                  \le10^{49} Z^5 T^{-9}(\ln Z)^2 .                \tag{JK3}
$$
核实原证的使用点。[P325 §6.1](UNIT_BOX.md) 取最短向量和补基时，对所有非零格矢 $w$ 都有 $M_\Lambda\mid n(w)$，因清除 3、5 后模 $M_\Lambda$ 的分母和去掉的因子都是单位。故最短向量界和两基向量的 $\ln G\ge T'$ 不变。P317 取整行列式只使用这个 $G$。P346 二维支撑的点数只按**格基**确定一个包及该档的 $P_\Lambda<2T'$。共线因子的固定非零向量让该因子上所有包的**乘积**整除同一个 $n(w)$，只由包间互素即得。除此之外原证不再使用包的分解。这给 (JK3)。

### 2.2 对各 $p$ 只留一个子轨道

由 (JP3) 只需 $dp\le J$。若 $d>J$ 结论平凡。对各个 $p$ 取最大子轨道 $O'_p$，分解
$$
         \ln q_{O'_p}=P_p+R_p,\qquad
          R_p=\sum_{\ell\mid dp,\ \ell\mid q_{O'_p}}\ln\ell
                         \le\ln(dp)
$$
（$\ell$ 取素数）。由 P594 每个周期因子恰只出现一次。其余普通部分 $\exp P_p$ 在去掉空包后满足 (JK3)，格为使 $\eta_1^i\eta_2^j=1$ 的所有下标，$\eta\in O'_p$。此格指数 $dp$，按 $R/\mathfrak a$ 取像有全部所需整除。不同 $p$ 的普通素因子不重合，因为它们有不同的准确共同阶 $dp$。即使 $R_p$ 与别的包重合，下面也另行支付，不用它计互素性。

按
$$
 (g_{O'_p}-\gamma)_+
  \le\frac{R_p+P_p\,\mathbf1_{P_p\ge\gamma\varphi(dp)/2}}{\varphi(dp)}
$$
估计。全部 $R_p$ 在 (JP1) 的贡献至多 $8L^3/d$，用 $d/\varphi(d)\le2L$，$\sum_{p\le J}\ln p/(p-1)\le4\ln J$。以下只计普通部分。

### 2.3 单个二进窗

取 $X=2^i,\ i\ge1,\ X\le p<2X$，只计 $dp\le J$ 者，记 $Z=2dX$。若非空，$Z\le2J,\ \ln Z\le L$。普通部分的费用至多
$$
  \frac{4L^2}{dX}
      \sum_{P_p\ge dX/(4HL)}P_p ,                                \tag{JK4}
$$
因为 $\varphi(dp)=\varphi(d)(p-1)\ge dX/(4L)$，$\gamma\ge3/H$。

先有无截断估计 $\sum P_p\le10^{52}L^2 \sqrt d\, X^{7/5}$。$Z<10^6$ 时用 (JP3) 证明中的 $P_p\le\sqrt{Z}\ln225$ 和至多 $X$ 个 $p$。否则取 $T=10^3 L\sqrt d\,X^{2/5}$。低于 $T$ 之和至多 $XT$，高于等于 $T$ 用 (JK3)，$(2dX)^5/(\sqrt d\,X^{2/5})^9=32\sqrt d\,X^{7/5}$，得证。故 (JK4) 至多
$$
                         10^{54} L^4 X^{2/5}/\sqrt d .             \tag{JK5}
$$
若 $X\ge(10^4 H L^2/\sqrt d)^{5/3}$，有 $dX\ge (10^4HL^2)^{5/3}d^{1/6}$。所以 $Z\ge10^6$，$T=dX/(4HL)\ge100\ln(100Z)$。在 (JK4) 直接用 (JK3)，得
$$
       4\cdot 10^{49}\cdot32\cdot4^9 L^{13} H^9/(dX)^5
             \le 10^{57}L^{13} H^{2/3}d^{-5/6},                   \tag{JK6}
$$
用 $4\cdot32\cdot4^9<10^8$。在较小 $X$ 上，将分界点代入 (JK5)，也至多 $10^{57} L^{13} H^{2/3}d^{-5/6}$。窗数至多 $2L$，再计周期部分得 (JK2)。

## 3. 反查及应用范围

本目录 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/jet_packets.py`（SymPy 1.14.0）。一步平衡 400 组，3000 个子方向，12 组必须超过单线最大值。对每个奇数 $3\le d'\le125$ 和全部 $(1,b)$ 子方向精确分出 $q$ 的周期部分，得到 36 个非空普通包，核对 864 个整数格矢。按所见父方向与三个阈值核对 1026 个截断和，其中 101 个正值（对数比较为浮点诊断）。另用 7 至 200 的惰性素数，人工放大阶格使模 $p^2,p^3$ 的整除成立，核对 138 个带重整除。60 组分窗参数按整数幂检验。未假定有任何真高重异常素数。

(JP12) 第二项中的 $\Gamma$ 可直接用 (JK2)，给全奇阶 $l$ 的 $H^{5/3}$ 量级（另乘显式对数幂及常数）。遇到大量同父同素数的子方向时，(JK1) 显示即使前端完全优化，这一层只比取最大值多收很少。该现象针对同一父点的整除次数，不是对所有算术方法的否定。对任意固定 targets、历史及 parity 的限制都没有改动，P-z0 与 P-proj 不参与此处的局部代数等式。
