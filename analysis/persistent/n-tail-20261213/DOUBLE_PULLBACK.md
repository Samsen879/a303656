# 两对共同分量给出的倍率界

[P863](MIXED_STRIP.md) 只把一个小格内的 $\log_3 D$ 限到窄区间。[P890](COMMON_DENOMINATOR.md) 用低次曲线限制了两条轴，但用到了权面的分母 $k$。这里把大小两条曲线分别降到同一周期，再交叉使用 [P848](MAHLER_BRANCH.md)。这样可在 P863 **原来的条件**下同时限制两个素数幂，无须知道 $k$。只读研究提出了用两对曲线计价的办法。

## 1. 共用的高低两条曲线（P-NTAIL-892 · PROVED）

采用 [P862 (MS1)](MIXED_STRIP.md) 的全部记号。为免混淆，先写一遍。$A=(9,25)$，整数 $K\ge3^{16}$，$b=\log_3 K,\ 0\le\eta\le1/1000$。对 $3^K\le D<3^{2K}$ 的整数，$P_D,z_D$ 用 [P843](DEGREE_DESCENT.md)。假设
$$
 \begin{gathered}
  z_D\ge K^{-3},\quad m\ge1\text{ 为整数},\quad
  \rho,H\ge1,\quad 0\ne P\in\mathbb Z[X,Y],\\
  \deg P\le m\rho,\quad \operatorname{ord}_{A^D}P\ge m,\quad
  1+h_0(P)/m\le H\le D^{1/4},\qquad
                  \rho^5 H\le D^{3+\eta}.                       \tag{DP1}
 \end{gathered}
$$
取 P862 的因子 $C$，记 $e=\deg C,\ h=h_0(C),\ T=1+h+\ln(2e),\ M=(e^2T)^{1/3}$。本篇 $Q=e^5T/D^3$，与 (MS2) 相同，和 (CD3) **不同**。

若 $D_1,D_2$ 是满足 (DP1) 的两个奇周期，见证各自选取，记 $L=(D_1,D_2),\ t_i=D_i/L$，假定 $t_i\le3^{K/100}$，则对 $i\ne j$ 有
$$
 \boxed{\qquad t_i^2\le32 K^{44}Q_j Q_i^{1/3},\qquad
                        t_i\le K^{25}3^{4\eta K/3}.\qquad}       \tag{DP2}
$$

### 1.1 第二条曲线的参数

先只看一个周期。按 P862，$D^{.257}\le e\le D^{.601},\ T\le D^{.251}$，$Q\le K^3D^\eta$，稳定子大小至多 $K^{30} Q$。由
$$
      M^5=(e^5T)^{2/3}T
         \le K^2D^{2+2\eta/3+.251}
$$
及 $K<D^{.000001}$，有 $M\le D^{.451}$。所以存在过 $A^D$ 的本原有理不可约整式 $S$，满足
$$
 f=\deg S\le K^4 M<e,\qquad
              D/e<U=1+h_0(S)\le K^8 M,\qquad f,U\le D^{.452}.   \tag{DP3}
$$
确切地说，这里 $T$ 上界稍大于 (CD1) 的 $D^{1/4}$。直接复核 [P888 §1](COMMON_DENOMINATOR.md) 的证明。$e/T\ge D^{.006}$，故 $e/M\ge D^{.002}$。[P885](SLICE_DISCRIMINANT.md) 适用，因 P862 已给支撑差秩二。$\ln\|C\|_1\le h+9M(3K)^{1/3}<D/K^3$，初阶 $1\le r\le85 M$。因此 $4r/g\le340K^3 M<e$，其中 $g$ 是 (CL3) 的归一化完整 gcd 对数。仍取 P887 的输入高度 $1000 KM$，$\epsilon=D^{-1/100}$，有 $10^6 r\cdot1000 KM/g^5\le K^{20}D^{.902}<D^{.97}$。这给上界；(MB3) 给下界，因 $eT\le D^{.852}$。从而第二条曲线不依赖是否通过分母检验。

### 1.2 两个原像

对 $D_i$ 分别取 $C_i,S_i$。把 $C_i(X^{t_i},Y^{t_i})$ 经过 $A^L$ 的共同分量写为 $C_*$，$e_*=\deg C_*,\ h_*=h_0(C_*)$。按 P863 的证明，存在整数 $a_i$ 使
$$
        e_*=a_i e_i/t_i\le L^{.62},\qquad h_*\le L^{.26},
                 \qquad a_i\le K^{30}Q_j .
$$
最后一式是把 $C_*$ 稳定子中 $t_i$ 扭子按 $t_j$ 乘幂，单射到 $C_j$ 的稳定子，不需规定 $D_i$ 的大小次序。

对 $S_i(X^{t_i},Y^{t_i})$ 的相同操作给出 $S_*,f_*=\deg S_*,\ U_*=1+h_0(S_*)$。用 [P844](DEGREE_DESCENT.md)，由 $D_i\le L^{100/99},\ t_i\le L^{1/99}$ 得 $t_i f_i\le L^{.47},\ U_i\le L^{.46}$，满足 (DD3),(DD5)。故
$$
    f_*=c_i f_i/t_i\le L^{.47},\quad U_*\le L^{.46},\quad
           U_*\le 2c_i U_i/t_i^2,\qquad 1\le c_i\le 8K^6 .
$$
使用了 $U_i>D_i/e_i\ge D_i^{.399}>t_i^2$，以保住常数项。

$C_*,S_*$ 不相伴。否则把同一分量的无限多个环面点按 $t_i$ 次幂，仍有无限多个点且落在两式 $C_i,S_i$ 上，违反 $f_i<e_i$ 和绝对不可约。于是由 (MB3)
$$
 2L\ln 9\le (e_*+f_*)\big(\ln(e_*+f_*)+2(h_*+U_*)\big)
             \le 2e_* U_*+ L .
$$
最后一步逐项用 $(e_*+f_*)(\ln(e_*+f_*)+2h_*)\le 6 L^{.88}$ 和 $2 f_* U_*\le2 L^{.93}$，由 $L\ge3^{.99 K}$ 两项合计 $< L$。所以
$$
 L\le 2 e_* U_*\le4a_i c_i e_i U_i/t_i^3 .
$$
以 $D_i=t_i L$ 和 $e_i M_i/D_i=Q_i^{1/3}$ 代入得 (DP2) 第一式。再用 $Q_i,Q_j\le K^3 3^{2\eta K}$ 及 $32K^{48}<K^{50}$ 得第二式。

## 2. 对原来全部见证的有效例外（P-NTAIL-893 · PROVED）

令 $\mathcal M_{K,\eta}$ 仍为满足 (DP1) 且 $D=3^a5^c$、$a,c$ 为非负整数的周期集合，则
$$
 \boxed{\quad
       \#\mathcal M_{K,\eta}\le3\cdot10^8(b+\eta K)^2,\qquad
       \sum_{\substack{p>5,\ p\equiv3\bmod4\\D_p\in\mathcal M_{K,\eta}}}
                1/D_p\le 10^9(b/K+\eta).\quad}                   \tag{DP4}
$$
对整数 $J\ge26$，取 $b_j=\log_3(2^j)$。有
$$
 \sum_{j\ge J}\ \sum_{\substack{p>5,\ p\equiv3\bmod4\\
             D_p\in\mathcal M_{2^j,\,1/(5b_j^2)}}}1/D_p
                       \le 1.6\cdot10^9/(J-1).                   \tag{DP5}
$$
这里指数余量 $1/(5b_j^2)$ 大于 P864 所用的 $1/b_j^4$。因而在这份可求和例外以外，若 $z_D\ge K^{-3}$，对所有符合 (DP1) 最后一式以前条件的关系有
$\rho>D^{(3+1/(5b_j^2))/5}H^{-1/5}$。

**证明。** 同 [P891 §4](COMMON_DENOMINATOR.md) 的 $601^2$ 小格。每格内任意两周期的 $a,c$ 各差至多 $25b+4\eta K/3$，因相应素数幂分别整除 $t_1,t_2$ 之一。故总数至多 $601^2(1+25b+4\eta K/3)^2\le3\cdot10^8(b+\eta K)^2$。再由 P457 和 P846 的 $\sum z_D^2<13000^2$ 用 Cauchy 乘 $3/K$ 得第二式。$j\ge26$ 时 $5b_j^3<5j^3<2^j$，$b_j>16,\ b_j>j/2$。所取 $\eta\le.001$，段价至多 $2\cdot10^9/(5b_j^2)\le1.6\cdot10^9/j^2$，积分得 (DP5)。

## 3. 验证和剩余

本目录运行

```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/double_pullback.py
```

以两条不同的曲线和真幂点取 180 组有序配置，24 组稳定子大小不同。逐个构造像并检验两对拉回各自的 gcd 与交叉互素性。另在给定高度上检验 720 组缩放、15 个格宽常数和 475 个二进尺度。未用浮点近似来认定共同因子。这里按周期存在性筛选，未假定不同周期的见证有关。没有改变任意固定 targets 或先前历史，P-z0 和 P-proj 未用于转移。欠缺的是没有这些见证时的费用约束，以及从一阶质量到可用尾部判据的控制。
