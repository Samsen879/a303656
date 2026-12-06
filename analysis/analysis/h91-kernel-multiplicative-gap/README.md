# Prove multiplicative spacing of all repeated H91 squarefree kernels

An integer determinant of two genuine Pell points proves sf(W_n) differs from sf(W_(n+ell)) whenever n>ell≥1. In the frozen orbit repeated kernels are more than a doubling apart; fixed finite prime supports have zero density, and any o(H) kernels cover o(H) phases. This does not bound the two-square-positive density. Root exact controls passed; independent proof queued.

**冻结 H91 上，同一个平方自由核的两次出现必须满足 \(t'>2t\)。** 因此，任何固定有限素数支持的自然密度都是 **零**。更一般地，在 \([0,H)\) 中，即使允许的平方自由核集合随 \(H\) 改变，只要它的基数为 \(o(H)\)，落入该集合的参数比例仍趋于零。

这个间隙来自两个真实 Pell 点的整数行列式。它适用于所有平方自由核，无须分解 \(W\) 或增加素数面板。九个受保护整数正项、全部 47 个负门及 \(e=73\) 原否决已重跑。第十个整数正项及所有两平方目标的密度仍未判定。

### 整数间隙

记 \(\gamma=39480499+2496966\sqrt{250}\)，\(\gamma^n=X_n+Z_n\sqrt{250}\)，并令 \(W_n=100Z_n^4+36Z_n^2+5\)。我证明了更一般的结论
\[
\operatorname{sf}(W_n)\ne\operatorname{sf}(W_{n+\ell})
\qquad(n>\ell\ge1).
\]

设 \(A=X_n^2+44,\ B=X_{n+\ell}^2+44,\ N=1100\)，则 \(625W_n=A^2+N\)，下一点同理。若两点有同一个平方自由核 \(h\)，写 \(W_n=ha^2,\ W_{n+\ell}=hb^2\)，则
\[
J=B\sqrt{A^2+N}-A\sqrt{B^2+N}=25\sqrt h\,(Ba-Ab),
\]
因而 \(J^2\) 是整数。取 \(x=\gamma^{2n},\lambda=\gamma^{2\ell}\)，再令
\[
V=550(\lambda-\lambda^{-1})=1100\sqrt{250}\,Z_{2\ell},
\qquad G=V^2-J^2.
\]
若同核，\(G\) 也是整数。

下面的估计将 \(G\) 放在两个相邻整数之间。令 \(R=B/A\)、\(\delta=1-R/\lambda\)，并令 \(s=2/(\sqrt{1+N/A^2}+\sqrt{1+N/B^2})\)。直接有 \(1<R<\lambda\)、\(J=550(R-R^{-1})s\)，以及
\[
\frac{178}{x}-\frac{178}{\lambda x}-\frac{32000}{x^2}
\le\delta\le
\frac{178}{x}-\frac{178}{\lambda x}+\frac1{x^2},
\qquad 1-s^2\le\frac{17600}{x^2}.
\]
前两界来自 \(4A=x+x^{-1}+178\) 及 \(4B=\lambda x+\lambda^{-1}x^{-1}+178\)。展开
\[
\frac{G}{550^2}=\lambda^2-R^2+\lambda^{-2}-R^{-2}
                         +(R-R^{-1})^2(1-s^2).
\]
利用 \(\delta\le180/x<1/2\) 得 \(R^{-2}-\lambda^{-2}\le1440/(\lambda^2x)\)。取 \(C=356\cdot550^2=107690000\)，于是
\[
0<C\lambda^2/x-G
\le550^2(1796+96400)\lambda/x.
\]
左侧严格性来自上界 \(G/550^2\le356\lambda^2/x-356\lambda/x+17602\lambda^2/x^2\)，因为 \(x/\lambda\ge\gamma^2>10^{15}\)。同时 \(G>0\)，由 \(1<R<\lambda\) 和 \(s\le1\) 即得。

令 \(j=2\ell-n\)。若 \(j<0\)，则 \(0<G<C\gamma^{2j}<1\)。若 \(j=0\)，则 \(C-1<G<C\)。若 \(j>0\)，整数 \(I=2CX_{2j}\) 满足
\[
0<I-G=C\gamma^{-2j}+(C\lambda^2/x-G)<1.
\]
三种情况都与 \(G\) 为整数矛盾。

### 冻结参数上的计数

在 \(n=E+St\) 上，若 \(t<t'\le2t\)，则 \(\ell=S(t'-t)\le St<n\)。因此同核必有 \(t'>2t\)。由此得到：

- \([0,H)\) 的最后 \(\lceil H/2\rceil\) 个参数两两异核。
- 若最多允许 \(K\) 个核，则命中数至多
  \[
  1+\sum_{j=0}^{\lfloor\log_2(H-1)\rfloor}\min(K,2^j)\qquad(H\ge2).
  \]
  每个二进区间内各核至多出现一次。固定 \(s\) 个素数可取 \(K=2^s\)，得到 \(O_s(\log H)\)。同一个公式也覆盖 \(K=o(H)\) 的变动核集合。
- 在 \([0,H)\) 独立均匀选两个参数，同核概率至多 \(\bigl(3H+2\lfloor\log_2(H-1)\rfloor\bigr)/H^2\)。对正参数，第 \(k\) 个后继同核参数大于 \(2^k t\)，故严格递增的正参数碰撞对至多 \(\sum_{k\ge1}(H-1)2^{-k}=H-1\)。参数零所在的核额外贡献至多 \(1+\lfloor\log_2(H-1)\rfloor\) 对。

### 原式对照与离线复验

冻结参数 **\(189658,379316\)** 恰在 \(t'=2t\) 的边界。它们的二进深度及四个旧奇相位标签相同。直接读原 \(W\) 模 \(313\) 得到 \(69,144\)，二次字符分别为 \(-1,+1\)。另用完整整数 Pell 点及定点平方根界，核验了 \((n,\ell)=(3,2),(4,2),(5,2)\) 的三个开区间。外侧控制 \((2,2)\) 已离开同一个单位区间，本证明的范围是 \(n>\ell\)。

将此前完整标准库复验保存为 `h91_crossphase.py`，将下面保存为 `gap.py`，运行 `python3 gap.py h91_crossphase.py`。入口先重跑 9/47/e73，再核对冻结常量和新增原式控制。

Run `python3 -I -B gap.py h91_crossphase.py`. The second file is the pinned #1885 protected input.
