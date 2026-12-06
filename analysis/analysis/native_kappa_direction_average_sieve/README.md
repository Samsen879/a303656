**格线方向的筛损失从 \(Y/(\log X)^{A+10}\) 降到了 \(Y^2/(X(1+\log\log X))\)。** 改动只在方向筛：固定小素数用精确 CRT，其余素数的拒绝根在整个方向矩形上平均。这样，每条格线只需要 \(O(\log\log X)\) 个连续参数。两个剩余仍是真实的 \(\kappa\)，表示重数仍用上轮的界。

## 原短窗上的改进

沿用上一轮相容的大间距标签对 \(s<t\)，\(h=t-s\le X^\theta\)，其中 \(\theta<1\) 固定。取 \(I\subset[X/2,X]\)、\(Y=|I|\ge X/(\log X)^A\)。记 \(R=\sqrt X\)、\(\ell_X=1+\log\log X\)。这次取方向尺度
\[
P=\frac{Y}{10^7R\ell_X}.
\]
仍用原始方向 \((a,b)\in[P,2P]^2\)，相位为 \((a,b)\equiv(1,0)\bmod216\)，格线方程为 \(ax+by=H=h/4\)。两份实际平方和仍是
\[
n-s=(x+a)^2+(y+b)^2,\qquad
n-t=(x-a)^2+(y-b)^2.
\]
上轮的 \((x,y)\) 同余条件保持不变，故目标仍在实际 \(71/179\bmod216\) 切片。

每条线中固定取 \(N=\lfloor4096\ell_X\rfloor\) 个落在**原实际窗口**内的连续参数。这样的参数足够多：平移后格线的垂距是 \(H/\sqrt{a^2+b^2}+\sqrt{a^2+b^2}=o(R)\)，沿向外半线，两个真实端点切出的长度至少为 \(Y/(2R)\)。格点步长小于 \(612P\)，故可用点数至少 \(Y/(1224RP)-1>N\)。

### 大素数的平均尾

令 \(S=a^2+b^2\)、\(F=|H^2-S^2|\)。由于 \(H=o(P^2)\)，\(F\ne0\) 且 \(F\ll P^4\)。惯性 \(p\ge7\) 若能同时整除某一侧的两个平方和坐标，必有 \(p\mid F\)。原始方向保证 \(p\nmid S\)，所以这个素数在整条格线上至多禁一个参数类。

记方向总数为 \(D\)。固定相位的原始方向计数给出 \(D\ge P^2/(2\cdot216^2)\)，对充分大 \(X\) 成立。对 \(p\le P/216\)，每条 \(S\equiv H\) 或 \(S\equiv-H\bmod p\) 至多有 \(2p\) 个根对。结合模 \(216\) 的方向相位，满足 \(p\mid F\) 的方向至多有 \(16P^2/(216^2p)\) 个。因此在实际方向集上
\[
\mathbb E_{\rm dir}\sum_{\substack{p\mid F\\p>z}}\frac1p
\le\frac{32}{z}+O(P^{-1}),
\qquad
\mathbb E_{\rm dir}\omega(F)\le106\,\ell_X
\]
对充分大 \(X\) 成立。这里 \(p>P/216\) 的部分逐方向至多 10 枚，因为 \(F\ll P^4\)。小于该界的部分用 \(\sum_{p\le P}1/p\le e\log(1+\log P)\)。

现在固定 \(z=4096\)。小惯性素数用精确 CRT，每条线至少保留 \(\rho_zN-O_z(1)\) 点，其中
\[
\rho_z=\prod_{\substack{7\le p\le z\\p\equiv3(4)}}(1-1/p)>\tfrac14.
\]
对其余素数，实际长度 \(N\) 上一个禁类最多损失 \(N/p+1\)。**先对方向求和**，平均损失至多
\[
N(32/z+O(P^{-1}))+106\ell_X.
\]
它严格低于小素数保留量，留出统一正比例。这样得到真实通过的有序表示数
\[
\sum_{n\in I_r}M_n\gg DN\asymp\frac{Y^2}{X\ell_X}.
\tag{1}
\]
这里没有对全部 \(p\mid F\) 展开容斥，原先的平均 \(2^{\omega(F)}\) 误差因此不再出现。

## 沿用原表示重数界后的结果

不改变上轮四次权矩 \(\sum M_n^4\ll Y(\log X)^{14}\mathcal D_4(h)\)。将 (1) 代入同一 Hölder 步，得到两个实际剩余都为真 \(\kappa\) 的不同目标数
\[
\gg
\frac{Y(Y/X)^{4/3}}
     {\ell_X^{4/3}(\log X)^{14/3}\mathcal D_4(h)^{1/3}}.
\]
在 \(Y\ge X/(\log X)^A\) 的统一陈述中，对数主指数从 \((4A+54)/3\) 降到 \((4A+14)/3\)，附加 \(\ell_X^{4/3}\) 损失。此前 \(\Theta((\log X)^4)\) 个原生大间距对仍逐对适用，包括 \(v_3(h)=3\) 的差值。这里的方向平均没有把真实标签配对换成随机相位。


## Reproduce

Run `python3 -I -B verify.py` to check exact small-prime CRT density and both actual endpoint/counting fixtures. The independently exact line construction can be combined with the upper representation moment from #1803, whose full analytic scope is audited separately. No natural Y/log X main term and no signed variance conclusion. Depends on #1800 and #1803.
