# Mixed-conductor omitted-factor saving in the original interior window

**可以支付 #964 之外一整段新的混合导子 \(X^{.050}<d\le X^{.160}\)。** 在 #945 的小指数盒和 #964 保留的 \(g_*\le X^{.012}\) 分支，每个真实低模类上的这段贡献为 \(O(VJ^2X^{-.005})\)。新的节省来自让第一枚读素数 \(p\) 扫过第二侧逆元系数的真实地址，再用精确的模 \(q\) 正交性。原硬端点、两侧符号、真伴随素数和独立 Vaughan 截断都保留。 [#964 的混合导子分解](https://github.com/Samsen879/a303656/pull/964/files) [#945 的实际指数盒](https://github.com/Samsen879/a303656/pull/945/files)

### 按被省去的因子估计

沿用 #964，写 \(m=L_0e_1/g_*\)、\(d\mid m\)。固定 \(q,e_1,d\) 和合并频率
\[
r=\alpha q+\beta d\bmod dq,\qquad (\alpha,d)=1,\quad \beta\ne0.
\]
**先固定 \(r\)**，便固定了 \(\beta=r\bar d\bmod q\)。因此第二侧的逆元系数随 \(p\) 变化时，读取的是
\[
\lambda_0\bar p\bmod q,\qquad
\lambda_0=\frac{\beta w e_1}{c g_*}\not\equiv0\pmod q .
\]

在每个实际 \(e_2\) 低模分支，把真实内部 Vaughan 权记为 \(b(e_2)\)。它只计原区间 \(X^{.020}<h_2<X^{.030}\) 的合格真素数 \(h_2\mid e_2\)，并保留 \(\log h_2\)。令
\[
S(\lambda)=\sum_{e_2} b(e_2)\,\mathrm e_q(\lambda\bar e_2).
\]
因为实际 \(0<e_2<q\)，逆元地址互异，故
\[
\sum_{\lambda\bmod q}|S(\lambda)|^2
=q\sum_{e_2}|b(e_2)|^2\ll qJ(\log X)^2.
\tag{1}
\]
第一侧真实 \(p\) 区间长 \(O(P)\)，每个 \(\lambda_0\bar p\) 的重数至多 \(O(1+P/q)\)。因此
\[
\sum_p|S(\lambda_0\bar p)|
\ll \sqrt{P(P+q)J}\,\log X.
\tag{2}
\]
这是所用的可复用引理。它允许任意实际 \(p\) 掩码，也允许对每个 \(p\) 乘不同的有界系数。原 \(\chi_4(pq)\)、第一侧权和伴随素数权属于这些系数。第二侧伴随表在固定 \(e_2\) 低模分支内不随 \(e_2\) 变化。四素数互异可以逐 \(p,r_1,q\) 从该表中作精确排除，因此没有引入素数独立性。

### 硬端点预算和剩项

对于每个 \(p\)，保留 #964 的实际余因子区间 \(I(p)\)。非零 \(r\) 的统一几何和上界为 \(O(\|r/(dq)\|^{-1})\)，与端点移动无关。乘回 \(1/(mq)\) 并对允许的 \(r\) 求和，得到 \(O((d/m)\log(dq))\)。用 (2) 后，一个导子的代价因而按 **实际省去的因子 \(m/d\)** 衰减。

更一般地，对所有满足 \(m/d\ge X^\eta\) 的导子，归一化预算为
\[
X^{o(1)}\frac{P Q}{V\sqrt J}\,X^{-\eta}.
\tag{3}
\]
这里已计入 \(e_1\) 的 \(O(J)\) 个实际地址和所有合格 \(q\)，并用除子预算累加 \(d\mid m\)。在 #945 的盒中，(3) 前面的指数至多为
\[
.4282+.4282-.5256-.1353=.1955.
\]
当 \(g_*\le X^{.012}\)、\(d\le X^{.160}\) 时，\(m/d\gg X^{.2028}\)，余量为 \(0.0073\) 个指数，足以得到所报节省。这里只计 #964 尚未支付的 \(d>X^{.050}\)。已经支付的 \(g_*\) 大尾无需重估。

剩余是省去因子较小的混合导子。特别是 \(d=m\) 时，(3) 仍比目标尺度高 \(X^{.1955+o(1)}\)。这是当前正交预算的缺口。要支付那一段，需要保留 \(r,p,q\) 之间的进一步带符号相消。


## Replay

Run `node replay.mjs`. This verifies exact original-window reading addresses, opposite signs and the hit versus completion-only control. It does not itself prove the asymptotic estimate, for which the proof above uses geometric summation and exact finite character orthogonality. The fixed low-modulus branch is essential to the stated companion weight separation; if weights change with the address after fixing that branch, the Plancherel step cannot be applied to that variant.
