# Bound the actual long-remainder Boolean defect factorial moment

在原长余量面板上，**误收标签数的二阶阶乘矩一致有界**。因此，若有限面板仍留下至少 \(K\) 个标签，真实 Boolean 计数却为零，污染概率从上一轮的一阶 \(O(K^{-1})\) 降到 **\(O(K^{-2})\)**。这同时适用于 \(n\equiv11\bmod216\) 和进一步固定的七个模 \(7\) 子单元。

具体地，沿用 \(Y=\sqrt X/4\)、实际窗 \(X<n\le2X\)、偶数 \(c\ge4\) 及 \(d\equiv5\bmod18\)。保留所有指数对重数。令 \(E_X=S_X-T_X\)，则
\[
\mathbb E[E_X(E_X-1)]\ll1,\qquad
\mathbb P(S_X\ge K,\ T_X=0)\ll\frac1{K(K-1)}\quad(K\ge2).
\]
这里 \(T_X\) 始终是两平方的 \(0/1\) 计数。这个结果尚未证明 \(S_X\) 典型发散，也未控制只剩一个标签的目标。

### 四个不同素数的重叠上界

上一轮的精确分解表明，每个误收余量为 \(9qr\)，其中 \(q<r\) 是两枚大于 \(Y\) 的惯性素数。对数值不同的两个真实标签 \(s,t\)，共同目标要求
\[
qr-uv=h,\qquad h=(t-s)/9\ne0.
\]
四个素数都在 \([Y,B]\)，其中 \(B=2X/(9Y)\asymp\sqrt X\)。对固定真实素数 \(q\nmid h\)，保留同余 \(uv\equiv-h\bmod q\)，筛去 \(u,v,r=(h+uv)/q\) 的小素因子。用于上界的整数盒可扩大为 \(1\le u,v\le B\)。实际上下端点及模 \(216\) 条件只会缩小所计集合。

对平方自由 \(d\) 且其素因子均为 \(5\le\ell<q\)，每个模 \(d\) 的 \((u,v)\) 地址中，模 \(q\) 双曲线的整数计数为
\[
\frac{(q-1)B^2}{q^2d^2}+O(\sqrt q\,\log^2 q).
\]
将两条步长 \(d\) 的区间在模 \(q\) 上完成傅里叶展开，零频给出主项，两条区间变换的 \(L^1\) 范数各为 \(O(q\log q)\)。其余频率用 Weil 界，且 \(q\nmid h\) 保证逆元系数在两频非零时也是非零。单频为零的完全和至多 \(1\)。 [Weil 的原始指数和界](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

由于 \(\ell\ne q\)，模 \(\ell\) 上要筛掉 \(uv(h+uv)=0\)。禁地址数为
\[
\nu_\ell=
\begin{cases}
3\ell-2,&\ell\nmid h,\\
2\ell-1,&\ell\mid h .
\end{cases}
\]
前者有两条轴及一条与轴不交的双曲线，后者只有两条轴。于是对筛除子 \(d\)，相对密度为乘积 \(g(d)=\prod_{\ell\mid d}\nu_\ell/\ell^2\)，余项为 \(O(d^2\sqrt q\,\log^2q)\)。

取 Selberg 权支撑 \(z=q^{1/100}\)。其主项分母为
\[
G(z)=\sum_{\substack{d\le z\\d\text{ 平方自由}\\p\mid d\Rightarrow p\ge5}}
       \prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)}.
\]
最佳平方权满足 \(|\lambda_d|\le\prod_{\ell\mid d}(1-g(\ell))^{-1}\le d\)。这可由 \(g([d,e])=g(d)g(e)\sum_{a\mid(d,e)}\prod_{\ell\mid a}(1-g(\ell))/g(\ell)\) 对角化后反演得到。总余项至多 \(O(z^8\sqrt q\log^2 q)\)。为下界化 \(G(z)\)，只用素数 \(\ell\le z^\kappa\) 的 Euler 乘积。将其项归一化成随机平方自由除子后，\(\mathbb E\log d=\sum g(\ell)\log\ell\ll\kappa\log z\)，取固定小 \(\kappa\) 即至少一半乘积质量留在 \(d\le z\)。因此
\[
G(z)\gg \frac{(\log z)^3}{J(h)},\qquad
J(h)=\prod_{\substack{\ell\mid h\\\ell\ge5}}\frac{\ell-1}{\ell-2}.
\]
所有实际素数 \(u,v,r>Y\) 都大于筛支撑。累加 \(q\) 后，真重叠至多
\[
\ll \frac{XJ(h)}{(\log X)^4}+X^{4/5}.
\tag{2}
\]
若 \(q\mid h\)，它必须也出现在另一边的素数积里。这类 \(q>Y\) 只有 \(O(1)\) 个，固定后至多有 \(O(\sqrt X)\) 个目标。故共用大素数部分已经包含在余项预算中。

### 对全部原生标签求和

写 \(L=\log X\)。对 \(s\ne t\)，实际标签差满足 \(\sum_{s,t}J((t-s)/9)\ll L^4\)。具体地，用 \(\prod_{\ell\mid h,\,\ell\ge5}(1+2/\ell)\) 上界化 \(J(h)\)。超过 \(L^2\) 的素因子总共只给有界乘子。展开余下的平方自由除子 \(d\)，固定四个指数中的另外三个，在偶数 \(c\) 轴上有至多 \(O(L/\operatorname{ord}_d9+1)\) 个解。端点项的除子权总和为 \(O((\log L)^2)\)。阶项则有绝对收敛：
\[
\sum_{\substack{d\text{ 平方自由}\\p\mid d\Rightarrow p\ge5}}
 \frac{2^{\omega(d)}}{d\,\operatorname{ord}_d9}<\infty.
\]
因为阶不超过 \(2^k\) 的 \(d\)，其素因子都来自 \(\prod_{j\le2^k}(9^j-1)\)。这个整数的对数为 \(O(2^{2k})\)，其素因子上的 \(\prod(1+2/p)\) 至多 \(O((k+1)^2)\)。按阶分组即可求和。

不同指数对给出同一标签值时，也保留在阶乘矩里。对 \(c<c'\)、\(d>d'\) 的等值对，固定两指数差后，\(c=v_3(5^{d-d'}-1)\)、\(d'=v_5(3^{c'-c}-1)\) 已确定，故只有 \(O(L^2)\) 对。每对至多贡献 \(O(X/L^2)\) 个实际目标。加上 (2)，总重叠为 \(O(X)\)，除以任一固定目标单元大小即得所述二阶界。

### 实窗复验

在 \(X=2^{18}\)、\(Y=128\) 的原面板中，\(121\) 次误收产生 \(3\) 个无序标签重叠，全部涉及四枚互异素数。下面用精确的半素数误收恒等式重放。



Replay the finite literal control: `python3 -I -S -B verify.py`. The asymptotic proof uses a genuine quadratic residue distribution bound and Selberg sieve, not independence of shifted labels.
