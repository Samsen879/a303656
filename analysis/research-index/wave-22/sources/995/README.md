# Short linear cofactor relations within the primitive four-read region

**在小 \(M_*\) 的四互异指数块中，两条真实余因子已经足以截短共同地址进程。** 由此可支付整个短线性关系子域。在 #945 的正肩部小盒，若 \(M_*\le X^{.040}\)，且任意一对余因子满足
\[
|a u_i-b u_j|\le X^{.025},\qquad 1\le a,b\le X^{.020},
\]
则对每组固定实际指数，该子域按原权求绝对和有 \(X^{-.005}\) 的节省。对补集，我得到一个精确签名恒等式和一个原生反控：**同一硬窗、同一提升地址、同四条本原形式、同 \(M_*=1\)，可以读出相反签名。** [#945 的肩部指数盒](https://github.com/Samsen879/a303656/pull/945/files) [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files)

### 两余因子的进程截束

写原仿射值为 \(F_i=g_iF_i'\)，其中 \(F_i'=A_i'+B_i'Z\) 本原。在真四命中上 \(F_i'=p_i u_i\)。固定一对实际余因子 \(u_i,u_j\)，本原性使每个余因子都强制一个 \(Z\) 余类。两进程不兼容则无命中。兼容时，它们在原硬窗内至多读取
\[
O\!\left(1+\frac{V(u_i,u_j)}{u_i u_j}\right)
\]
个地址。每个地址的这两枚读素数由余因子唯一恢复，另两条实际形式各只有 \(O(1)\) 枚原尺度读素因子。

因此，对任意指定的实际整数余因子对集合 \(\mathcal A\)，在 \(u_i\asymp U_i,\ u_j\asymp U_j,\ M_*\le M\) 的盒上，四读数目至多为
\[
O\!\left(|\mathcal A|\left(1+\frac{VM}{U_iU_j}\right)\right).
\tag{1}
\]
原端点、真实伴随素数门和 Vaughan 支撑仍可施加。带权版本乘四条原行绝对权的上界。

对 \(|a u_i-bu_j|\le T\)、\(1\le a,b\le B\)，先选较短尺度的余因子。对另一变量，固定 \(a,b\) 的整数区间至多给 \(O(1+T/b)\) 个选择，交换两轴时同理。因此
\[
|\mathcal A|\ll U_{\min}\bigl(B^2+BT\log(2B)\bigr).
\]
正肩部有 \(U_i\asymp B_i'V/P_i\)。在 #945 的盒内，\(1\le B_i'\ll X^{.3752}\)，而读素数指数在 \((.4278,.4282)\)。故
\[
\frac{U_{\min}}V\ll X^{-.0526},
\qquad
\frac{M}{U_{\max}}\ll X^{-.0574}
\quad(M\le X^{.040}).
\]
取 \(B=X^{.020}\)、\(T=X^{.025}\)，代入 (1)，再对六对指标求和，即得所报节省。这一界对各 \(g_i\) 一致，作用于四读小 \(M_*\) 块中的余因子关系。

### 签名仍读交叉行列式

原活跃门给出 \(F_i\equiv1\bmod4\)。令
\[
\mathcal D=u_1u_4-u_2u_3.
\]
由于各余因子均为奇数，实际签名满足
\[
\chi_4(p_1p_2p_3p_4)=
\chi_4(g_1g_2g_3g_4)(-1)^{\mathcal D/2}.
\]
因此，固定四条本原形式和六边公因子仍不足以固定签名。下面同一个原生地址上的第二条形式同时允许读素数 \(116593\) 和 \(135623\)，二者各有通过原门的真实伴随素数。交换它们使 \(\mathcal D\bmod4\) 从 \(0\) 变为 \(2\)，其余三行及硬窗均保持不动。两条实际伴随权也不等，故这两个相反签名不会在该地址自动抵消。

尚缺的是短关系补集上、带原权的 \((-1)^{\mathcal D/2}\) 平均。下面的有限对照排除了从共同进程和 \(M_*=1\) 直接读出签名，未给出该平均的渐近下界。


## Replay

Run `node replay.mjs`. The signed finite same-address countercontrol and the asymptotic short-relation estimate are separate. Long/general small-M* weighted determinant parity remains open.
