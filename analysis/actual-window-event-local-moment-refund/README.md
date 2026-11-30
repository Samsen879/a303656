**得到了一个可直接用于真实零事件的局部误差扣减，以及一个原生反控。** 用周期条件首矩，可以从全局均方预算中扣回对目标事件权重较低区域的已解释误差。扣减可按分支使用不同混合模数。原生 3/5 复验还表明，逐格选取保留能量最大的投影，可能使最终零事件证书变差。应按事件成本选投影。

### 可复用的有限窗扣减

设 \(Y_X=V_X/\pi\)，用 \(A_X(U)=X^{-1}\sum_{X<n\le2X}U(n)\)。固定模 \(b\) 的分支划分。在分支 \(a\) 上取
\[
 F=H_{q_a},\qquad G=H_{Q_a},\qquad b\mid q_a\mid Q_a,
\]
并在同一分支上令 \(g=G-F\)。两个轮廓都使用真实整模最终指数周期。

选阈值 \(\tau>0\)。若只关心一个固定切片，可把它写成周期门 \(C\)。全窗取 \(C\) 为整个空间。令
\[
 w=\frac{\mathbf1_{C\cap\{F>\tau\}}}{F^2},\qquad
 W=\tau^{-2},\qquad s=W-w.
\]
逐点有
\[
 \mathbf1_{C\cap\{Y_X=0\}}
 \le \mathbf1_{C\cap\{F\le\tau\}}+w(Y_X-F)^2.
\]
由配平方，对每个实际整数还成立
\[
 A_X\!\left(w(Y_X-F)^2\right)
 \le W A_X\!\left((Y_X-F)^2\right)
   -A_X\!\left(2sgY_X-s(2Fg+g^2)\right). \tag{1}
\]
这条扣减的最后一项只含 \(Y_X\) 的**一次项**。在 Haar 模型中，分支上的 \(sg\) 是 \(Q_a\)-可测的，且 \(\mathbb E(H\mid Q_a)=G\)。故扣回的量恰为
\[
 \mathcal R=\mathbb E_{\rm Haar}\bigl[s(G-F)^2\bigr]\ge0.
\]
这避免了为第一笔局部扣减另证带事件权重的移位二阶矩。

有限窗误差也可逐分支明算。对任意有界 \(q\)-周期测试 \(U\)，真实双端点格点计数给出
\[
 \left|A_X(UY_X)-\mathbb E(UH_q)\right|
 \le \|U\|_\infty
 \left(\frac{69q}{\log X}+\frac{60q}{\sqrt X}+\frac{16q^2}{X}\right),
 \qquad X\ge e^9.
\]
第一项是实际长度加权的指数周期误差。后两项分别来自两个闭盘端点的周长和格方块误差，负端点取空，零端点含原点。纯周期测试的误差则至多 \(X^{-1}\sum_{t\bmod q}|U(t)|\)，也可直接用两个 floor 计数。将这些界用于分支测试 \(2sg\) 和 \(s(2Fg+g^2)\)，即可给 (1) 的扣减作向下舍入。基础均方 \(A_X((Y_X-F)^2)\) 同样用原始二阶矩上界、各分支的 \(q_a\)-周期混合项及平方项结算。整个计算只访问各分支自己的模数。最后把实际计数除以 \(N_X\)，或在固定切片除以 \(N_r\)。[#208 真实首矩和均方](https://github.com/Samsen879/a303656/pull/208/files) · [#1534 双端点预算](https://github.com/Samsen879/a303656/pull/1534/files)

固定参考投影 \(G\) 时，这份渐近上界可写成
\[
 \underbrace{\Pr(C,F\le\tau)+
 \mathbb E\!\left[\frac{\mathbf1_{C\cap\{F>\tau\}}}{F^2}(G-F)^2\right]}_{\text{逐分支可计算的事件成本}}
 \;+\; W\bigl(L/\pi^2-\|G\|_2^2\bigr).
\]
因此同一参考投影下，逐分支最小化事件成本，必然不劣于任何固定候选。若要比较具体有限窗，再把各候选的显式端点误差计入。

### 原生正反控

取 \(b=24\)、候选 \(q_1=840=24\cdot5\cdot7\)、\(q_2=1320=24\cdot5\cdot11\)，参考 \(Q=9240\)，阈值 \(\tau=1/2\)。这些是真实混合投影，枚举使用整模指数周期。

逐格按保留能量选投影时，恰在
\[
 a\in\{3,9,12,15,18,21\}
\]
选择 1320。相对最好的固定候选，它把真实整数**极限均方**严格降低
\[
 \frac{4909939}{27014006250}.
\]
这里用到 #208 的真实二阶矩和分支首矩，未知的 \(L/\pi^2\) 在比较中消掉。

然而，零事件所需的排序不同：

| 投影选择 | 可计算事件成本，按 \(10^{12}\) 向下取整 |
|---|---:|
| 固定 840 | 36861865407 |
| 固定 1320 | 32162731251 |
| 逐格最大保留能量 | 36763307341 |
| 逐格最小事件成本 | **30648521541** |

最后一行在 \(a\in\{3,8,9,10,12,15,18,20,21,22\}\) 选择 1320。四行共用同一个未决项 \(4(L/\pi^2-\|H_{9240}\|_2^2)\)，所以反控比较的是**同一份真实零事件上界**，而非两个不同的代理统计量。对能量选择器，扣减 \(\mathcal R=0.003538261849\ldots>0\)，且相关算术全为有理数。

这个结果给出了可严格优化的分支目标，并证实了一笔正的局部扣减。示例仍无法支付已知 ppm 上界所需的尾量。要让新方法进入主证书，需要在现有低轮廓分支上找到更高能量、成本可控的参考投影，或进一步控制参考投影之外的局部余量。

### 精确复验

以下标准库计算已实跑。它直接构造原生轮廓、重算两种选择规则，并核对扣减。

See `verify.py`.



Root independently replayed the exact arithmetic controls and checked the proof scope.

### Fixed-slice audit clarification

For the conditional-projection identity in any branch, the finer reference modulus Q_a must determine the event gate C. Replace Q_a by lcm(Q_a, modulus of C) and recompute G and the finite errors where necessary. The exact pointwise completion of squares does not require this condition, and the all-window native replay is unchanged. Wave 120 verifies this scope.
