# 双式筛的对角、余类与 Fourier 代价

## 1. 支撑和两个绝对和（P-GRH-32 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用 [LINEPAIR (1300)–(1310)](LINEPAIR.md) 及 [BOTH (1313)](BOTH.md) 的记号，只在 (1293)、(1299) 用第一族 $(1,1,1),(f,1,1)$ 的 GRH。此处可取奇导子 $f\mid m_s[d,e]$，$d,e$ 见下。取 $P_0=255255$，筛的素数固定为 $19\le p\le2^{17}$，取 (1301) 的 $R,u,\delta$。在 (1292) 的完整支撑中素数 $>2^{17}$，所以 HATSEAL §2.1 的换本原字符及以下证明仍逐字有效。允许 $10\le b\le28$，$5\le i\le b$，均为整数。$\mathcal D_z$ 是只含筛内素因子的平方自由数 $d\le z=2^i$，含 1。$f\le P_0\,2^{2b}$。仍用 (1302) 的 $G_1,G_2$，另记
$$
 P_z=\sum_{d\in\mathcal D_z}(4/3)^{\omega(d)},\qquad
 R_z^*=\sum_{d\in\mathcal D_z}\prod_{p\mid d}\frac{4p+2}{3(p-3)} .
                                                                  \tag{1375}
$$
每对的 $G,g,\lambda$ 取 LINEPAIR §2.3 的实际量，可能只用部分筛素数。局部至多两个禁类，其指示函数在单位群上的 Fourier 系数绝对和至多 $4/3$。零或一个禁类显然。对两个不同单位 $a,b'$，令 $t=|1+\chi(a/b')|$，对所有字符均匀平均有 $\mathbb E t^2=2$ 及 $\mathbb E t^4\ge6$。由 $(2-t)(4+t)(t-1)^2=8-18t+11t^2-t^4\ge0$ 得 $\mathbb E t\le4/3$。交集只对 $[d,e]$ 的素因子各付一次，但可以对 $d,e$ 分别付。由 $|\lambda_d|\le1$ 及反演式同号相加，
$$
 \Lambda_z=\sum_d|\lambda_d|(4/3)^{\omega(d)}
 \le\min(P_z,R_z^*/G).
                                                                  \tag{1376}
$$
事实上 $G\Lambda_z=\sum_a\prod_{p\mid a}(4/3+g(p))/(1-g(p))$，这里 $a$ 取保留的支撑。逐个用 $g(p)\le2/(p-1)$ 即得。

## 2. 小模数的归一化

$Y\ge 2^y,\ y=4,\ldots,10$，$H=(Y+1)/2$，$C$ 取 $Y$ 以内奇正数。记 $J_C$ 为通过 $P_0$ 试除的指示量乘 (1313)，$J_{CC'}=J_C J_{C'}$。用真实权，有限表可以向上取整。期望为 (1300) 的 $\mathbb E_s$，$A,L,B$ 是相应 [bothmass.txt](code/receipts/bothmass.txt) 的三列。取
$$
 S_s^2=\prod_{p\mid m_s}\begin{cases}
 n &p=3,5,\\
 \min(n,\max(1,4(n-1)/n,(7/3-4/n)^2 n/(n-2))) &p\ge7,
 \end{cases}
 \qquad n=p-1 .
                                                                  \tag{1377}
$$
则 $\|\widehat J_{CC'}\|_1\le S_s\sqrt{\mathbb E_s J_{CC'}}$。的确在 $3,5$ 的联合坐标用 Parseval，$J_{CC'}^2\le J_{CC'}$。其余每个局部独立，只要求避开零、一、两个单位。除以平均值的平方根后，除了 Parseval 的 $\sqrt n$，零个时为 1，一个时为 $2\sqrt{1-1/n}$，两个时由 §1 将禁类的主系数 $2/n$ 换成 $1-2/n$ 即得。若平均为零两侧都为零。

令 $x$ 是 $H^{-1}\sum_C\mathbb E_s J_C\,(u(C)^3-1)$ 的上界。定义
$$
 \begin{split}
 \mathcal A(A,L,B,x)&=
 \frac{B+(2Ax+L\delta)/3}{G_2}
  +2^{1-y}\left[L(1/G_1-1/G_2)+\frac{x}{3G_1}\right]\\
 &=\frac{B-2^{1-y}L+(2Ax+L\delta)/3}{G_2}
   +\frac{2^{1-y}(L+x/3)}{G_1}.
 \end{split}                                                       \tag{1378}
$$
这里和下文直接取 $G_1,G_2$ 的**下界**且 $G_2\ge G_1\ge1$。先对每对用 LINEPAIR §2.3 的 $G_i/G$ 估计再代下界，不需要第二行的分子都非负。则
$$
 \frac1{H^2}\sum_{C,C'}\frac{\mathbb E_s J_{CC'}}G
 \le R(D_0)\mathcal A(A,L,B,x).
                                                                  \tag{1379}
$$
非对角线的常数项至多 $B-D_*$，$D_*=H^{-2}\sum_C\mathbb E_s J_C^2\le L/H$。两端的两个立方增量按点态总权 $\le HA$ 各付 $Ax/3$，差的增量如 (1304) 付 $L\delta/3$。对角线至多收 $D_*+x/(3H)$ 再除 $G_1$，因 $G_1\le G_2$ 可对 $D_*$ 用上界。合并得证。将所有 $J_C$ 换成 1，用相应增量界 $x_0$ 得 $\mathcal C=\mathcal A(1,1,1,x_0)$。

## 3. 代入双式筛

在 (1304) 以 $Z=2^{17}$ 试除，将 $b_s(e_*)$ 换成
$$
 \min\left\{A^2,\ B+S_s\sqrt B\,e_*,\
  \min_{5\le i\le b}\left(\mathcal A+
       S_s e_*\min(P_z^2\sqrt B,\ P_z R_z^*\sqrt{\mathcal A\mathcal C})\right)\right\}.
                                                                  \tag{1380}
$$
确实先按 (1304) 保留真实质量合并全部带符号的常数项，得到 (1379)。对误差使用 (1376)–(1377)。第一项用 $\sum\sqrt{\mathbb E_s J_{CC'}}\le H^2\sqrt B$。第二项用 $\Lambda_z^2\le P_zR_z^*/G$，对 $\sqrt{\mathbb E_s J_{CC'}}/G$ 用 Cauchy 和两次 (1379)，提取 $R(D_0)\ge1$。未加筛的两项同理。逐 parity 分别取小以后才取最大。可以把 (1308) 截断改为 $T=(2b+10)u$，这里的 $u=1,2$ 是格密度。不同 $b$ 均从同一组原始非负项出发，可在每个完整 top 格已获得独立上界后取小。不可截断其中的字符和再用 (1293)。

## 4. 有限表和算术检查

写 $\mu_C=\mathbb E_s J_C$。若 $d$ 的素因子属于筛，$\mu_{dC}\le\mu_C$，因为 $D\mapsto dD\bmod P_0$ 置换同一状态而 $1/\sqrt C$ 项不增。用 (1301) 之后的 $a_d$，取 $N=8192$。置
$$
 A_*\ge\sum_{1<d\le2N}a_d,\quad d_*\le\sum_{1<d\le2N}a_d/d.
$$
若 $Y$ 内奇数多于 $N$ 个，$x$ 可取
$$
 L_{s,4}(\delta+8.5 A_*/N)+2(\delta-d_*),                            \tag{1381}
$$
其中 $L_{s,4}$ 为当前 parity 取 $y=4$ 的 $L$。对 $d\le2N$，$C\le Y$ 且 $d\mid C$ 的均值之和至多 $L_{s,4}(H/d+8.5)$，即把 $Y/d$ 提至至少 16 后用 (1300)。其余 $d$ 用 $2H/d$。全权为 1 的 $x_0$ 中 $L_{s,4}=1$，$8.5$ 可换成 $.5$。

前 $n\le N$ 个奇数时，对每个 $C$ 按 $s$ 和 $\{p\mid P_0:p\mid C\}$ 的并集确定 $\mu_C$。并集中的 $p$ 上 $p_C$ 为 1，其余等概率遍取除 1 外的各类。在模 3 的存活类，$p_C\equiv1$ 当且仅当 3 在并集中。若 5 不在并集，模 5 存活且 $j=0,1$ 的概率分别为 $1/4,1/2$。这给 lineguard.py 的 residue。直接累加 $\mu_C(u(C)^3-1)$ 的上界，分母用 $\max(n,(2^y+1)/2)$。$n\le2^{y-1}$ 时看最后一项即可，后续各 $n$ 按 $\lfloor\lg(2n-1)\rfloor$（截至 10）入表，再向较小 $y$ 传最大值。

所有表在 $10^{-12}$ 单位向外取整；$\delta=.045837022340,\ d_*=.045762770678,\ A_*=5.556130020383$。$G_1,G_2$ 用每素数 $\lceil32\lg p\rceil$ 的背包，在加入每个局部时下整。$P_z,R_z^*$ 用 $\lfloor32\lg p\rfloor$ 并上整。两者均保留总长 $\le32i$。用 (1380) 时额外把两个非负系数分别向上取至 $10^{-50},10^{-25}$，$e_*$ 向上取至 $10^{-25}$ 后取小。linegrid.cpp 仍按 [LINEPAIR §4](LINEPAIR.md) 作正转移。

~~~sh
python3 -I -B -S code/lineguard.py >code/receipts/lineguard.txt
python3 -I -B -S code/guardcheck.py >code/receipts/guardcheck.txt
python3 -I -B -S code/pairguard.py 6 24 4 2 >code/receipts/pairguard.txt
for b in 24 18 28 14
do
    bash code/guard.sh 236 40 6 8 "$b" 4 2
done
~~~

guardcheck.py 对 13 个小支撑直接分解 $2^{17}$ 内整数核验方向，对 8 组 $C$ 穷举全部 $255255$ 个 $D$ 剩余类，以另一种舍入核查 11,067,392 个前缀（独立下界作反例检测），另核对 128 个小筛的系数恒等式和局部多项式。有限样本均通过。对 $J=236,m_0=40,y=6,g=8$，试取 top 第 19 至 48 位，按 19–22、23–24、25–26、…、47–48 分组，对应 $4y_b$ 依次为
$24,24,24,24,24,24,25,26,28,29,30,31,32,33$。用 linecost.cost 读取 .work/guard 下同名各表，按每行对应列求和后除以 linecost.Z 开方，$b=24,18,28,14$ 分别上整为 $.083133,.081968,.084190,.083461$。试算只比较同一目标上界，未用于主结论。
