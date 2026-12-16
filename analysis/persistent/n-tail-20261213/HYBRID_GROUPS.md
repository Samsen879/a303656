# 固定一个子群的阶与另一个的 index

在 [MULTICELL](MULTICELL.md) 的两轴中只固定一个 index。另一轴改为固定阶，于是该轴的局部展开带整数指数。只读复核提出在相邻幂次段不交时用 Wronskian。这里利用一个分歧点的循环作用，在幂次段重叠时也能计入所有格。

## 1. 任意点处的秩（P-NTAIL-477 · PROVED）

取正整数 $x,\beta,d,e$，$e\le\beta$，$n=de$。列标 $(i,j)$ 满足 $0\le i<d,\ 0\le j<e$。写
$$
 g_{ij}(S)=S^{xi}(1-S)^{-j/\beta},\qquad
 Q_l(S)=(\beta^2 S(1-S))^l[u^l]\sum_{ij}
                A_{ij}(S+u)g_{ij}(S+u)/g_{ij}(S).
$$
$A_{ij}$ 次数小于 $n$。分数幂只需在比值中展开。对 $r\le n/100$ 个互异的复点 $t\ne0,1$，
$$
 \operatorname{rank}_{\mathbb C}\big(A\mapsto(Q_l(t))_{t,\,0\le l<n}\big)
                          \ge rn/100.                             \tag{HY1}
$$
特别是**不需要**每个 $t^x$ 有许多原像，且允许 $n\ge x$。这是 [CLUSTER_JETS (J3)](CLUSTER_JETS.md) 有一轴换成分数幂后的改动。

### 1.1 从微分稳定到按 j 分离

略去 $r=0$。反设秩 $E<rn/100$。写 $P=\operatorname{diag}(g_{ij})$，$\lambda_t$ 为行 $(1/g_{ij}(t))_{ij}$，在每个 $t$ 附近任选一个分支。取所有多项式列 $A$ 中满足每个 $\lambda_t P A$ 在 $t$ 至少 $n$ 重者。它们构成 $\mathbb C[S]$ 子模，其次数 $<n$ 部分就是评价核。

沿用 [CLUSTER_JETS §1.1](CLUSTER_JETS.md) 的首项消元。按次数由低至高取首项向量独立的列，因模内有 $\prod_t(S-t)^n$ 乘每一坐标列，能取满 $n$ 列，次数记 $d_i'$。用这些列消首项，任一组合的次数是非零分量次数加对应列次数的最大值，故 $E=\sum_i\min(n,d_i')$。只留次数 $<n$ 的列，弃 $a_0\le E/n$ 列。对已有的任一列应用
$$
     \mathcal D=S(1-S)\left(\partial_S+\operatorname{diag}
                          (g'_{ij}/g_{ij})\right).
$$
这是多项式列到多项式列的映射，次数至多增加 1，且 $P\mathcal D A=S(1-S)(PA)'$。导列若不在已有列的 $\mathbb C(S)$ 张成中就加入，至多加入 $a_0$ 列即稳定。所得矩阵 $C$ 满列秩，列次数和 $L_*\le E+a_0(n+2a_0)\le3E$，每个 $\lambda_t PC$ 的各分量至少 $n-a_0$ 重。

置 $K=\mathbb C(z),\ z^\beta=1-S$。$PC$ 的列空间在 $K$ 上对 $\partial_S$ 稳定。将其某个满秩行组化为单位阵，所得列的导数在这些行全零，又在该空间内，故为零。$K$ 的导数常数为 $\mathbb C$，因为 $dS/dz=-\beta z^{\beta-1}$。故此空间为常子空间 $W$ 在 $K$ 上的张成，记 $V=W^\perp$ 为消去它的常行空间，$w=\dim V\le a_0$。对 $\zeta$ 为本原 $\beta$ 次单位根，$z\mapsto\zeta z$ 固定 $S,C$，将 $PC$ 逐行乘 $\zeta^{-j}$，又保持常空间的标量扩张。因此 $W$ 及对偶的 $V$ 均按 $j$ 分解。具体地对角作用取各次幂，用 $\zeta$ 的不同字符作有限加权平均就能抽出每个 $j$，因 $e\le\beta$。

### 1.2 两端宽度

若 $\lambda_t\notin V$，就在 $W$ 上取第一对偶向量为其限制。在此基下 $PC$ 的坐标矩阵行列式于 $t$ 至少 $n-a_0$ 重，所有满列子式亦然。$P$ 在 $t$ 可逆，所以 $C$ 的一个固定非零满列子式给出这样的点至多 $3E/(n-a_0)<r/4$。此论证与分支无关。

其余点给至少 $s\ge r/(2x)$ 个不同的 $\gamma=t^x$。按 $j$ 分解，$V$ 必含每个
$$
                     (\gamma^{-i})_{0\le i<d}\otimes e_j .
$$
所以 $s<d,\ es\le w$，且对任何连续 $s$ 个 $i$ 的坐标段，$V$ 投影秩至少 $es$。按 $i$ 后 $j$ 排坐标，取一个首主元互异的行基，再由后至前消末主元冲突，首主元不变。每行从最小到最大 $i$ 的区间若宽 $l$，它至多与 $l+s$ 个这样的段相交。各段至少遇上 $es$ 个区间，故宽度总和至少
$$
                  es(d-s+1)-ws\ge sn/2 ,
$$
用 $es\le w<n/10^4$。它等于 $V$ 的非零最大子式中坐标 $i$ 权和的最大差，因首末两组均给非零三角子式。

这些下标的补集正是 $PC$ 的非零满列子式下标，因投影核由消空间给出。$PC$ 的非零满列子式之比全为常数，因为列空间为常空间的扩张。在 $S=0$ 处的任意分支，$P$ 逐行赋值 $xi$，故 $C$ 的非零满列子式在 0 的赋值极差至少 $xsn/2$。每个赋值均在 $[0,L_*]$，从而 $3E\ge rn/4$，矛盾。

## 2. 跨素数的全部重格（P-NTAIL-478 · PROVED）

固定 $P\ge3,\lambda=\ln(4P)$，正整数 $x,\beta$。设 $P\le p<2P$ 且 $x,\beta\mid p-1$，令 $y=(p-1)/\beta,\ Y=P/\beta$。每颗把 $\mathbb F_p\setminus\{0,1\}$ 中的 $S$ 按 $(S^x,(1-S)^y)$ 分格。各颗点数至少 $L$ 的格内合计点数记作 $E_p$。若
$$
       L\ge10^{16}\lambda^2\max(1,x/\beta),\qquad R=xY/L^2,
$$
则
$$
                  \sum_p E_p\le10^{55}\lambda^9R^2 .             \tag{HY2}
$$
不限制 $x$ 与 $Y$ 的大小关系。相对于只取一对陪集的版本，这里按全部格合计。

### 2.1 消去任意剩余点集的一半

设有重格，因而 $L\le x,\ L\le2Y$。置
$$
 C=10^{12}\lambda^2,\qquad d=\lceil CY/L\rceil,\qquad
 e=\lceil Cx/L\rceil,\qquad n=de .
$$
有 $e<\beta$，$C^2 R\le n\le 2C^2 R<P$，末步用 $R\le P/(10^{32}\lambda^4)$。又 $n\ge C^2/2$。由 [COSETS (C1)](COSETS.md) 及 $L>2(1+4xy/p)$，有 $E_p\le512xy/L^2\le1024R<n$，见 [MULTICELL §1.1](MULTICELL.md)。

写 $U=\sum E_p\ln p$。给每颗的每个重格 $(c_1,c_2)$ 加条件
$$
   \sum_{ij} A_{ij}(S)(S^x/c_1)^i((1-S)^y/c_2)^j=0
                                 \qquad\text{在 }\mathbb F_p[S]. \tag{HY3}
$$
复用 §1 的列。模 $p$ 的一个输出长度至多 $n+x(d-1)+y(e-1)\le5nL/C$，因 $x/e\le L/C,\ y/d\le2L/C$。故对任意输入盒，像数对数至多 $5nU/C$。所有满足 (HY3) 的整数列均使 §1 的 $Q_l$ 在所有重格点模 $p$ 为零（$l<n<p$），由 $y\equiv-1/\beta\bmod p$。这些 $Q_l$ 在 $\mathbb Z[S]$ 内，次数至多 $2n$，若输入系数绝对值至多 $e^h$，则
$$
                         \ln\|Q_l\|_1\le h+10n\lambda .           \tag{HY4}
$$
具体地，在 $A_{ij}=S^a$ 项，$l$ 阶的每个贡献为
$$
 \beta^{2l}(-1)^{l-v}\binom{a+xi}v\binom{-j/\beta}{l-v}
             S^{a+l-v}(1-S)^v,\quad 0\le v\le l.
$$
分数项绝对值至多 1，分母整除 $\beta^{2(l-v)}$，由 [ORBIT_HEIGHT §2.1](ORBIT_HEIGHT.md) 的等差乘积。又 $a+xi<n+CxY/L\le 2P$，$n< P,\beta<2P$，总和至多 $n^2(n+1)e^h(2P)^{3n}2^n$。

取任意 $1\le q\le2n$ 个不同复点，均避开 0,1。用
$$
                    h(q)=\left\lceil\frac{10^7 U}{Cq}\right\rceil .
$$
对每个点，在满足 (HY3)、输入绝对值至多 $\exp h(q)$ 的整数列中考察所有 $Q_l$。若至少 $q/2$ 点总是共同零点，就在它们中取至多 $\lfloor n/100\rfloor$、至少 $q/1000$ 个。由 (HY1)，在 $n^2$ 维输入上的秩至少 $qn/10^5$。把输入限制到每个系数从 0 到 $\lfloor e^{h(q)}\rfloor$，每个同像纤维的差在该核中。取自由坐标计数，像数对数至少 $h(q) qn/10^5>5nU/C$，矛盾。因此可以删去超过一半的点，对每个所删点至少有一条上述 $Q_l$ 不消。

### 2.2 逐次计根

取 $q=2n$ 及任意辅助点，得到一个非零 $Q_*$，其对数 1 范数至多
$$
                      B_0=20 n\lambda+10^7 U/(Cn).
$$
其首项系数的素因子合计只付 $nB_0$ 的根价。对余下素数，只看 $Q_*$ 的不同根，去掉 0、1。取这些根上的首一因式并乘 $Q_*$ 的首项系数即得整数多项式，模这些素数保留全部所需根。任一有理共轭稳定的子集也可这样作，所得多项式的对数 1 范数至多 $2B_0$，由 [CLUSTER_JETS (J7)](CLUSTER_JETS.md)。

若当前有 $q>0$ 个根，应用 §2.1，删去全体非共同零点。它们组成共轭稳定集。用至多 $2n+1$ 个当前 $Q_l$ 作张成空间基，在 $0,\ldots,q$ 中取组合系数可同时避开所有被删点，每点只禁一个真超平面。组合 $Q'$ 满足 $\deg Q'\le2n,\ \ln\|Q'\|_1\le h(q)+B_0$，仍在全部重格点模 $p$ 为零。被删根上的整因式与 $Q'$ 互素，故以非零 resultant 付款，每步不超过
$$
          q(h(q)+B_0)+4n B_0\le 10^7 U/C+10 nB_0 .
$$
这里每个不同模根至少给一维秩亏，包含 $Q'$ 约化为零的情形，见 [CLUSTER_JETS §2.2](CLUSTER_JETS.md)。即使因式在模 $p$ 下相互重合，每个所需点仍至少被收一次。

步数至多 $1+\log_2(2n)\le3\lambda$，给
$$
   U\le nB_0+3\lambda(10^7U/C+10nB_0)
      \le 10^3 n^2\lambda^2+(4\cdot10^8\lambda/C)U .
$$
故 $U\le2000 n^2\lambda^2$。用 $\ln p\ge\lambda/3$ 及 $n\le2C^2R$ 得 (HY2)。

## 3. 转回所有低位模数（P-NTAIL-479 · PROVED）

取 [MULTICELL §2](MULTICELL.md) 的全部参数和假设，允许固定两种轴序中任意一种（不强求 $H\ge f$）。置
$$
        Z=(Q/2) f w_1=M w_1/(H/u),\qquad
        \Lambda_*=\frac{T_s^4\theta^2 K^3}{(p-1)^4 Z}.
$$
对所有 $s\mid M$，取出满足以下条件的格中的命中点
$$
  N,T_s\ge10^{18}(\ln(4p))^2,\qquad
  \ln\Lambda_*+\omega(Z)
    \ge0.0001V+\min\{\ln(I(M)/I(Z)),4(\ln W)/b\}.                \tag{HY5}
$$
在任意累计前史下具有整块条件密度上限 $I(\ell)$ 的过程，其最终落入这些点之并的概率小于 $2^{-300}$，只用固定非零目标。两轴序都用可付两次。与 (MC3) 比较，去掉 $\omega$ 与膨胀、门槛后，倍率之比为
$$
                 2Jv/Z=2H v/(u^2 w_1).                       \tag{HY6}
$$

### 3.1 参数计数

依 [MULTICELL §2.1](MULTICELL.md)，每颗 $p$ 固定一目标并作除法归一。把 $p,T_s,W$ 放进下端为 $P,T_0,W_0$ 的二进箱，固定 $(Q/2,f,w_1,u,v,w_2,t)$。有
$$
    s=vw_1w_2t,\qquad x=f/d_2,\quad y=H/d_1,\quad
    \beta=m d_1=2Z v/u,\qquad T_s=\beta N/(2s x).
$$
所以 $x,\beta$ 已定，$y$ 随 $p$ 改变。取
$$
       L=\max\{10^{16}\lambda^2,2T_0 s x/\beta\},\qquad
       \lambda=\ln(4P).
$$
合格的格全有 $N\ge L$，$L$ 达 (HY2) 的要求。按点赋 Haar 质量 $1/K$，用
$$
        R=\frac{xP}{\beta L^2}
           \le\frac{P(p-1)}{4\theta K T_0^2},
              \qquad R^2\Lambda_*/K\le4/Z
$$
得箱中所有通过格的 $\sum\Lambda_*/K$ 至多 $4\cdot10^{55}\lambda^9/Z$。这里 $P/(p-1)\le2$，$T_s<2T_0$。

$w_1\mid H/u$，所以 $Z\mid M$。三元组 $(Q/2,f,w_1)$ 至多 $\tau_3(Z)$ 种，$u,v,w_2$ 均整除 $f$ 且 $t\mid Q/2$。每个 $Z$ 总计至多 $\tau_{48}(Z)$ 种，由同文 §2.2 的行列和注入。于是
$$
    \ln\sum_Z \tau_{48}(Z)I(Z)e^{\omega(Z)}/Z
         \le 96\cdot(5/2)e^{b/2-2\ln b}(b+13)
         \le300 V/b^{3/2}.
$$
因 $\lambda\le3e^b$，$300V/b^{3/2}+\ln(4\cdot10^{55}\lambda^9)<0.00001V$，用 $b\ge10^8-4,\ V>b^6$ 即可。对第一种通过项以 $I(M)$ 回退，每箱至多 $e^{-0.00009V}$，对第二种先按 Haar 得每箱至多 $e^{-0.00009V-4\ln W_0/b}$。随后按 [MULTICELL §2.3](MULTICELL.md) 同样在每颗内取并，用 $k=\lfloor b/2\rfloor$ 和原 $W$，全部概率界照搬。若同一个现有过程已经为别组做过强制删除，只须它仍满足每轮所给上限。

### 3.2 反查

`python3 -I -B -S code/hybrid_groups.py`。24 个小矩阵按整数点在辅助素域消元，秩和 822，21 个 $n>x$，15 个样本内所有 $t^x$ 互异。小样取较多点，这些秩是原有理矩阵的下界。$5<p\le211$ 惰性，取两轴顺序、全部 $s\mid M$，核 176 组参数、34830 个局部导数等式。四个 parity 及非零的目标 1、2、过原点者，核 19516 格的倍率与单点价。计数器 `improved` 检查的是 $Jv>Z$ 的归一化参数，未比较所有常数。§1–2 用任意子群，§3 才使用真实阶。没有处理 $z=0$ 或低占用部分，也未表明 (9) 的形式费用能因此缩小。
