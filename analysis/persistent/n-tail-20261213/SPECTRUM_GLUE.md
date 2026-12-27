# 拆分扭点谱的整数代价

[DUAL_SPECTRUM §3](DUAL_SPECTRUM.md) 表明若只看有理空间，投影到不同扭点会漏掉一部分整数指标。这里对任意两个交换算子给出一个总上界，再以 [TORSION_RANK §2](TORSION_RANK.md) 支付。沿两因子的幂走一条格路以及先按阶后按根的分解来自只读协作者。

## 1. 任意不变满格的拼合指数（P-NTAIL-400 · PROVED）

设 $U,V$ 是 $n\ge1$ 维有理空间 $W$ 上交换的算子，所有根均为单位根。$\mathscr L$ 是在两算子下稳定的满格。以 $A=U,V$ 的复 Jordan 块长 $d_i(A)$ 记
$$
    D_A=\sum_i\binom{d_i(A)}2,\quad Y=2n^2,\quad w=\ln Y,\quad
    C=(4w+4)(D_U+D_V)+4nw .
$$
把所有联合广义特征点依有理 Galois 轨道分成有理空间 $W_j$，投影记 $P_j$。确为有理分解，因在一个圆分域内取广义特征空间，可用各轴上互素幂因子的 Bézout 组合构造投影，共轭置换，同一轨道的投影和有理。则
$$
 \boxed{\qquad
  \ln[\mathscr L:\bigoplus_j(\mathscr L\cap W_j)]\le C,\qquad
  \ln[\bigoplus_j P_j\mathscr L:\mathscr L]\le C .
  \qquad}                                                        \tag{G1}
$$
只须证前者，因后者等于对偶格的前者。确实一个分量上的泛函对 $P_j\mathscr L$ 取整当且仅当其零延拓对 $\mathscr L$ 取整。转置算子的各块长度不变，取对偶反转包含并保持指数，由格基行列式即得。

### 1.1 两块与共同有限商

先只用算子 $A$。若有两个不变有理直和块 $W_1,W_2$，则
$$
       G=\mathscr L/[(\mathscr L\cap W_1)\oplus
                (\mathscr L\cap W_2)]
$$
是两侧投影格的共同有限商（在各侧投影后模交格）。更一般地，下面的证明对这两个有理空间上任意不变满格的共同有限商均适用，同态须与算子相容。

对多块，可把总对数指数上界为所有无序对的此种共同商上界之和。先剥出一块，对其余块之和用交格归纳。第一次得到的 $G$ 是第一块和余下投影格的共同商。将余下投影格和依次增加的块前缀相交，映到 $G$，每段像之商是对应单块上不变满格的商，因相邻前缀交格之商即为投向新增块的满格。在第一块一侧把较大像的原像取回，仍是不变满格（只差有限指数），亦满射到所考察的子商。故可逐对支付。

取两块根的准确阶为 $d<t$，$f=\Phi_d,\ g=\Phi_t$。按 [SHIFT_SPACE §2.1](SHIFT_SPACE.md)，$d,t\le Y$。每个本原 $d$ 次根对应相同一列 Jordan 块长 $s_i$，每个本原 $t$ 次根对应相同一列 $t_i$，由各幂核的共轭即知。用以下行列式的绝对值
$$
          |\operatorname{Res}(f,g)|=
          \begin{cases}
            p^{\varphi(d)} &t/d=p^a,\ p\text{ 素},\ a\ge1,\\
            1 &\text{其它}.
          \end{cases}                                             \tag{G2}
$$
验证如下。所有差 $\zeta-\eta$ 的积取绝对值即所求，$\zeta,\eta$ 遍历两套本原根。若比值的阶为 $r>1$，差的绝对范数的对数除以共同圆分域的次数为 $\ln\Phi_r(1)/\varphi(r)$。由 $r=\prod_{l\mid r,l>1}\Phi_l(1)$ 归纳，$\Phi_r(1)$ 在 $r=p^a$ 时等于 $p$，其余等于 1（值为正，由共轭根直接看）。比值阶是 $p$ 幂要求两根的去 $p$ 部分相同，只可能 $t/d=p^a$。这时固定 $\zeta$，符合的 $\eta$ 有 $\varphi(p^{v_p(t)})$ 个，比值阶均为 $p^{v_p(t)}$。全积是有理整数，得 (G2)。

若 (G2) 为 1，$f(A)$ 在第二块满格是自同构，而在第一块幂零，故 $G$ 平凡。否则置 $h=\varphi(t)/\varphi(d)\in\mathbb Z_{\ge1}$。在 $G$ 内取子群
$$
                 G_{i,j}=f(A)^i g(A)^j G,\quad i,j\ge0.
$$
横向一步 $i\mapsto i+1$ 的指数对数至多
$\varphi(d)\ln p\sum_l(t_l-j)_+$。事实上 $G_{i,j}$ 是第二块满格经同样一组算子作用后的像格的商。该像格在每个根处的维数正是所列正部之和，因 $g$ 为简单根，$f$ 可逆。其上 $f(A)$ 的行列式绝对值由 (G2) 得到，取商后指数只能下降。纵向一步同理至多 $\varphi(d)\ln p\sum_l(s_l-i)_+$。

从 $(0,0)$ 反复横走 $h$ 步再纵走 1 步，最终子群为零。故
$$
  \ln|G|\le\ln p
       \left[\varphi(t)\sum_l\binom{t_l+1}{2}
               +\frac{\varphi(d)}h\sum_l\binom{s_l}2\right].        \tag{G3}
$$
末项用 $\sum_{j\ge1}(s_l-hj)_+\le h^{-1}\sum_{k\ge1}(s_l-k)_+$。未要求两边的各个块能够逐一配对。

### 1.2 两轴与轨道

对单轴的准确阶分裂，合计 (G3) 第一项，固定 $t$ 有 $\sum_{p^a\mid t}\ln p=\ln t$（$a\ge1$），总额至多 $w(D_A+n)$。第二项用 $h\ge\varphi(p^a)$ 及
$$
     \sum_{p^a\le Y}\frac{\ln p}{\varphi(p^a)}
         \le2\sum_{p^a\le Y}\frac{\ln p}{p^a}
         \le 2(\ln(Y!)+\psi(Y))/Y \le 2w+4 .
$$
用阶乘内各整部及 [FIXED_LOGS §1.1](FIXED_LOGS.md) 的 $\psi(Y)\le2Y$。因此分阶总额至多 $(3w+4)D_A+nw$。先在 $U$ 分阶，再在各交格用 $V$ 分阶，第二步的 Jordan 费用在直和上可加。

还须在每个双阶块内拆出有理轨道。设两阶为 $d,t$，取 $l=[d,t]$，$\mathscr O=\mathbb Z[\zeta_l]$，其整数自由秩 $e=\varphi(l)$，用幂基即可。把原交格张量 $\mathscr O$。有理分量的交格也只需张量，逐个基元素比较即可，故指数取 $e$ 次方。现在进一步分成单根分量，交格和只会更小，指数不会变小。先拆 $U$ 的单根，再拆 $V$。以第一步为例，单根 $\zeta,\zeta'$ 的两块用 $f=A-\zeta,g=A-\zeta'$（即取相应一次算子）交替各走一步。所有像格和过滤均取 $\mathscr O$ 模，算指数时只视为整数格。行列式在整数格上的绝对值等于在圆分域算行列式后取绝对范数，按各嵌入将域乘法对角化即知。故每对的对数费用除以 $e$ 后至多
$$
   \frac{\ln\Phi_r(1)}{\varphi(r)}
    \left[\sum_l\binom{s_l+1}{2}+\sum_l\binom{t_l+1}{2}\right],
        \qquad r=\operatorname{ord}(\zeta'/\zeta).
$$
此处把纵向的 $\binom{s_l}{2}$ 放宽了。固定一个根，邻根比阶为 $p^a\mid d$ 时最多 $\varphi(p^a)$ 个，故对应系数之和至多 $\ln d$。得到这一细分总费除以 $e$ 至多 $w(D_U+n)$，其中按所有双阶块求和，每块各用自己的 $e$。$V$ 同理。两步分阶、两步细分相加即为 (G1)。

### 1.3 数值反查

`python3 -I -B -S code/spectrum_glue.py`。`exact` 用 516 对不同阶在单轴商内核 (G2)，即从次数小于两次数之和的幂基投向两个余式基，行列式绝对值为 resultant（先对一式作首一除法，再在另一式商中用第一式相乘）。另取 360 个带重根的幂式对及 27600 组路径长度，实际指数不超过 (G3)。`paired` 取 $1\le r,t\le8$ 的 64 个双轴群环，直接把 $rt$ 个单项式投到 428 个有理轨道的圆分幂基，查行列式与 (G1)。

## 2. 各轨道上的真幂求值（P-NTAIL-401 · PROVED）

取 [FIXED_LOGS (F36)](FIXED_LOGS.md) 的谱，$n>0$，$S=U^{-1}, T=U^{-2}V$，$A=(a,b)=(9^L,25^L)$。$W_j$ 为 §1 各有理轨道的广义空间，$n_j=\dim W_j$。坐标改为 $(S,T)$ 只作可逆的整数单项式变换，轨道与分解不变。用
$$
 \mathcal R=\mathbb Z[S,T],\quad \mathcal R_j=\mathbb Z[S|_{W_j},T|_{W_j}],
 \qquad D=D_1(\mathcal R),\quad D_j^*=D_1(\mathcal R_j),
$$
其中 $D_1$ 按 [JET_INDEX (J1)](JET_INDEX.md) 取在 $A$ 求值的正 gcd。$\lambda=\ln D/L$。保留 §1 的 $C$。取 $B=L^{200}$，$E$ 为 $0\le i,k\le B$ 的任意单项式子表，$h_j$ 为该表在 $\mathcal R_j$ 的饱和行格对数体积（J3，按子表实际秩）。有
$$
 \begin{gathered}
  D\mid\prod_j D_j^*,\qquad
  0\le\sum_j\ln D_j^*-\ln D\le C<2.25\lambda L,\\
  \sum_j\big(h_j+0.99H n_j-\ln D_j^*\big)_+\le 2C,\qquad
  \sum_j(h_j+0.99H n_j)\le\lambda L+2C<5.5\lambda L.
 \end{gathered}                                                    \tag{G4}
$$
每个轨道可独立选子表。特别地第一行给上、下两面，不能把分量指数直接相乘取等。

### 2.1 三个商

$\mathcal R$ 是 $\mathbb Q[S,T]$ 内的满格，由两轴首一特征式知其由有限多个单项式生成。由 [DUAL_SPECTRUM §1](DUAL_SPECTRUM.md)，$F\mapsto cF$ 把该有理代数同构到 $W^*$，故其上的乘算子有对应的 Jordan 数据。各 $P_j$ 是该有理代数中的算子，于是 $\mathcal R$ 投到各分量恰为 $\mathcal R_j$。由 (G1)，
$$
                       [\bigoplus_j\mathcal R_j:\mathcal R]\le e^C .
$$
各轨道湮灭理想的乘积包含在整体湮灭理想内，故 $D\mid\prod D_j^*$。在上面的包含两侧同取模 $(X-a,Y-b)$ 的商，映射的余核是原来余核的商，故 $\prod D_j^*\le D e^C$。具体地，两侧的基数分别是 $\prod D_j^*$ 和 $D$，不需要商后的映射单射。

再用两个格
$$
 \begin{aligned}
  \mathscr L&=\{w\in W:\ c(Fw)\in\mathbb Z\quad(F\in\mathcal R)\},\\
  \mathscr L^+&=\{w\in W:\ \exists\alpha\in\mathbb Q/\mathbb Z,\
      c(F(S,T)w)\equiv \alpha F(a,b)\pmod1\quad(F\in\mathbb Z[X,Y])\}.
 \end{aligned}
$$
第一个是 $\mathcal R$ 的对偶格。第二个模第一个的商由 $\alpha$ 分类，恰有 $D$ 个元素。确实 $F=1$ 唯一确定 $\alpha$，湮灭关系要求 $D\alpha=0$，反之每个这样的同态 $\mathcal R\to\mathbb Q/\mathbb Z$ 可在整数自由基上提升成有理线性泛函。两格均在 $S,T$ 下稳定，也在逆下稳定（首一特征式常数项为 $\pm1$），故在 $U,V$ 下稳定。在各 $W_j$ 内重复论证，若记交格为 $\mathscr L_j,\mathscr L_j^+$，则
$$
       [\mathscr L_j^+:\mathscr L_j]=D_j^*.
$$
这里在 $W_j$ 上的作用只通过 $\mathcal R_j$，而 $c|_{W_j}$ 的平移仍分离点。

令 $b_j=[P_j\mathscr L^+:\mathscr L_j]$，则 $b_j\ge D_j^*$。由 (G1) 和上述指数，
$$
   \prod_j b_j
      =[\bigoplus P_j\mathscr L^+:\mathscr L^+]
           [\mathscr L^+:\mathscr L]\,[\mathscr L:\bigoplus\mathscr L_j]
      \le e^{2C}D .                                                \tag{G5}
$$
这样在合计时只付两次 $C$。

### 2.2 实处的行长

先取完整方表。$W_j$ 中每个 $w$ 对应行 $(c(S^i T^k w))_{i,k}$。行空间的饱和整点恰来自 $\mathscr L_j$，因为 $B>n$，首一特征式保证全部单项式由方表内单项式整数生成，且该表分离点。取 [SHIFT_SPACE §3.1](SHIFT_SPACE.md) 的早期基 $w_l$。它们都在 $\mathscr L^+$ 内，由 (X9) 即得。$P_j U^{3B} w_l$ 仍在 $P_j\mathscr L^+$ 内且张满 $W_j$。其各行元素为
$$
                c(U^{3B-i-2k}V^k P_j w_l).
$$
两个指数均在 $[0,\lfloor I/10\rfloor]$。由 (X17) 证明中每个分量的实方块模上界，按一个轨道的至多 $n$ 个复特征对求和，元素绝对值不超过 $2^8 n^4\cdot4(M+1)\rho$。故每行的二范数至多
$$
       (B+1)\,2^8 n^4\cdot4(M+1)\rho
                \le2^{11}L^{330}e^{-H}<e^{-0.99H}.
$$
选出 $n_j$ 个独立行。它们生成的格体积不小于 $P_j\mathscr L^+$ 对应行格的体积，即饱和体积除以 $b_j$。得 $h_j+0.99Hn_j\le\ln b_j$。子表投影只降饱和高度，连同秩下降的情形见 [JET_INDEX §2](JET_INDEX.md) 的互补外列证明。用 (G5) 以及 $D\mid\prod_jD_j^*$ 即得 (G4) 之高度部分。

最后，$w\le20.031\ln L$，故 $C\le80.3\ln L\,(D_U+D_V+n)$。按 (Z3)，$D_U+D_V\le6\lambda L/\ln I,\ n\le\lambda L/(0.9H)$。由 $80.3(6/215+1/90000)<2.25$ 得所列常数。

### 2.3 反查

`python3 -I -B -S code/spectrum_glue.py`。在单轴 $S=X,T=X^r$ 的幂式对上用 $D=\gcd(f(a)g(a),b-a^r)$ 与两侧因子 gcd 比较，5400 例有 897 例严格。双轴取 $S^r=T^t=1$ 的群环，$D=\gcd(a^r-1,b^t-1)$。对每个有理轨道用 $S=\zeta_l^u,T=\zeta_l^v$，其整数像为 $\mathbb Z[\zeta_l]$（$\gcd(u,v,l)=1$）。按 (J1) 直接算两乘法矩阵横拼满阶子式 gcd。384 例有 302 例严格，两组均满足 $D\mid\prod D_j^*\mid D\,[\bigoplus\mathcal R_j:\mathcal R]$。这些小例核的是整数比较，不假定都能作为 (F36) 的实际短频率谱。
