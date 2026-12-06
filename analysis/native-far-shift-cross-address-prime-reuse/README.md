# Pay cross-address reused reading primes in the true far-axis shift term

**全远轴中，凡两地址复用至少一枚读素数的项，可以从签名余项中扣掉。** 这个结论保留真实伴侣权、Vaughan 权和硬窗。余下八枚读素数互异的项仍缺带符号估计。两轴消元给出了一个精确的整数相交条件，下面的原生对照表明，分别计算两轴占用再相乘会产生假共址。

### 跨地址复用素数的幂节省

固定四个原生 \(e_i\) 和低模相位。写 \(D'(Z)=\rho+CZ\)，读素数 \(p\) 满足
\[
p\mid e_iD'(Z)+w,\qquad p\nmid Ce_i.
\]
这里 \(D'\) 是提升后的读地址。原目标窗仍由真实外层 \(D\) 检验。上一轮复验说明中把目标写成了 \(4D'e_i+t\)，这一处应为 \(4De_i+t\)。下面的程序分别检查真实目标和提升后的整除。 [#948 的提升定义和硬窗](https://github.com/Samsen879/a303656/pull/948/files)

设地址窗 \(I\) 含 \(V\) 个整数，\(1\le k<H<P_{\min}\)，各读素数至少为 \(P_{\min}\ge X^\epsilon\)。假设窗内仿射值非零，且所有输入和仿射值为 \(X^{O(1)}\)。固定读素数组后，以 \(\mathcal W\) 上界其伴侣及 Vaughan 权的绝对总重。原 primitive、长关系、全远轴和实际端点门都可以逐项保留。

若同一枚 \(p\) 在 \(Z\) 读第 \(i\) 轴，又在 \(Z+k\) 读第 \(j\) 轴，两个整除式消去 \(D'\) 后给出
\[
p\mid E_{ij}(k),\qquad
E_{ij}(k)=Ce_ie_jk-w(e_j-e_i).
\tag{1}
\]
同槽复用由 \(p\mid k\) 排除。对 \(i\ne j\)，若 \(E_{ij}(k)\ne0\)，它至多有 \(O_\epsilon(1)\) 枚可用素因子。每枚 \(p\) 把 \(Z\) 锁进一个模 \(p\) 的剩余类，在原交窗 \(I\cap(I-k)\) 内至多命中 \(V/p+1\) 次。给定 \(Z,k\) 后，其他读槽各从一个非零多项式大小的整数取大素因子，因此补全数也是 \(O_\epsilon(1)\)。每个有序 \((i,j)\) 至多有一个 \(E_{ij}(k)=0\) 的例外位移，用整窗 \(V\) 支付。

所以对全远轴中所有跨地址复用项，
\[
\sum_{1\le k<H}(1-k/H)
 \sum_{\text{原窗内复用项}} |\text{原权}|
 \ll_\epsilon \mathcal W^2
 \left[H\left(\frac V{P_{\min}}+1\right)+V\right].
\tag{2}
\]
除以位移相关预算 \(VH\mathcal W^2\)，损失至多
\(O_\epsilon(P_{\min}^{-1}+V^{-1}+H^{-1})\)。在
\(P_{\min}\ge X^{.4278}\)、\(V\gg X^{.5256}\)、\(H=\lfloor X^{.080}\rfloor\) 的盒内，这是 \(O_\epsilon(X^{-.080})\)。若
\[
C(\min_i e_i)^2>|w|(\max_i e_i-\min_i e_i),
\]
所有正位移的零值例外同时消失，预算降为 \(O_\epsilon(X^{-.4278})\)。

### 八素数互异时的精确两轴条件

令 \(r_i(p)=-\overline{Ce_i}(\rho e_i+w)\pmod p\)。对轴 \(i\) 的两枚读素数 \(p_i,q_i\)，令
\[
u_i(k)=\operatorname{CRT}\bigl(r_i(p_i)\bmod p_i,\,
                               r_i(q_i)-k\bmod q_i\bigr).
\]
在同一个真实交窗 \(J_k=I\cap(I-k)\) 中，把 \(u_i(k)\) 提升为整数 \(z_i(k)\)。当 \(p_iq_i>|J_k|\) 时，提升至多一个，缺失记作 \(\bot\)。消去两条轴的位移地址后，联合命中恰为
\[
\mathbf1_{z_i(k)=z_j(k)\ne\bot}.
\tag{3}
\]
对四条轴要求四个提升都等于同一整数，再在该点读取原权和全部门。这个条件保留原来的符号 \(\chi_4(\prod_i p_iq_i)\)。两次单轴占用各为 \(1\) 时，联合占用仍可为 \(0\)。

余下的具体估计是对八素数互异、四槽全远的候选，用原权求 (3) 的四轴对应式，并证明其带符号位移和为 \(O_A(VH\mathcal W^2(\log X)^{-A})\)。当前仅枚举固定 \(k\) 的一轴素数对、再用其余槽的有界补全，预算为 \(O(HP_{\max}^2\mathcal W^2)\)。要从这条界直接得到幂节省，需要 \(2\log_X P_{\max}<\log_X V\)。上述盒的统一指数预算差 \(2(.4282)-.5256=.3308\)。这是该计数法的缺口。适合下一步检验的是**对带 \(\chi_4(pq)\) 的两轴 CRT 提升，在同一 \(k\) 和同一整数 \(Z\) 上做交叉分散估计**。分别控制两轴的占用总数无法代替这个估计。


## Replay

Run `python3 -I -S -B replay.py`. The actual base D enforces the target gate; the lifted D′ is for reading divisibility only. The exact positive and false joint CRT controls are finite, not an asymptotic bound for the eight-distinct remainder.
