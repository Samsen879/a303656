# Exact same-address Möbius cancellation for complete near-conductor layers

**把近全导子按最终读取的同一个 \(h\) 合并后，所有真约数 \(h<m\) 的投影项精确抵消。** 剩下的恰是原硬窗上的 \(N_{mq}-N_m/q\)。这个恒等式保留两侧符号、实际伴随素数和内部 Vaughan 权。它消除了投影地址的预算，但尚未给出真实双命中的跨地址节省。 [#964 的混合导子展开](https://github.com/Samsen879/a303656/pull/964/files) [#961 的真实硬窗与两条同余](https://github.com/Samsen879/a303656/pull/961/files)

### 共同 \(h,q\) 上的精确抵消

固定原生 \((p,q,e_1,e_2)\)、低模类及真实伴随素数。沿用近全导子的记号 \(b=m/d\)、\(t\mid d\)、\(h=d/t\)，并令 \(R=X^{.2028}\)。在同一个实际余因子窗内，\(N_h\) 数通过 \(h\)-条件的地址，\(N_{hq}\) 数同时通过 \(q\)-条件的地址。近层的原式为
\[
\sum_{\substack{d\mid m\\m/d<R}}
\ \sum_{\substack{t\mid d\\bt<R}}
\frac{\mu(t)}{bt}
\left(N_{hq}-\frac{N_h}{q}\right).
\tag{1}
\]

换序的关键是 \(bt=m/h\)。固定一个 \(m/h<R\) 的 \(h\)，**每个** \(h\mid d\mid m\) 都自动满足 \(m/d<R\)。所以同一 \(h,q\) 读取的地址有相同的两个计数，合并系数为
\[
\frac hm\sum_{h\mid d\mid m}\mu(d/h)
=\mathbf1_{h=m}.
\]
于是 (1) **精确等于**
\[
\boxed{N_{mq}-N_m/q.}
\]
这个证明甚至允许窗内各整数带任意共同权，只要求该权与 \(d,t\) 无关。实际窗口可以随 \(p,q,e_1,e_2\) 移动。对于已保留的 \(g_*\le X^{.012}\) 指数盒，\(m\ge X^{.3628}\)，因此这里的 \(h>m/R\) 已在 \(X^{.160}\) 之上，无需重新计入此前支付的低导子。

这也给出一个可检查的退耦限制。若给各个 \(d\) 乘不同的系数 \(\lambda_d\)，则共同 \(h\) 的系数变为
\[
\frac hm\sum_{h\mid d\mid m}\mu(d/h)\lambda_d.
\]
要让所有近层真约数 \(h<m\) 仍逐 \(h\) 抵消，必须使保留导子上的 \(\lambda_d\) 全部等于 \(\lambda_m\)。从最大真约数开始向下归纳即可。因而先把各导子分别取绝对值，或仅保留 \(d=m\)，都会失去这条精确抵消。

### 真实反控

沿用 #961 的第一侧、两个实际指数和字面 \(w\)。正号 \(q=48857\) 在有限硬窗 \(pq/512<Z\le pq/256\) 中有真实双命中。负号 \(q=41131\) 与伴随素数 \(60719\) 则通过原低模和目标窗，但实际硬窗内没有完整双命中。它有一个新的近层投影地址
\[
k'=313297151,\qquad (k'-\kappa_m,m)=m/35.
\]
该点通过 \(h=m/35\) 和 \(q\) 两条条件。四个导子 \(h,5h,7h,35h\) 在此共享同一计数，Möbius 系数依次是 \(+1,-1,-1,+1\)。只留全导子时，整个有限近层和确实不同。下列输出同时检查两种情况，有限阈值取 \(R=170\)。


## Replay

Run `node replay.mjs` for the exact finite original address controls. The remaining true signed occupancy need not be small from this identity alone. Earlier far-layer upper bounds remain local to their stated analytical box.
