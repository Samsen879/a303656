# Force a recurrence-complexity budget on actual deep H91 phases

Three exact valuation-one inert-free split factors give combined Jacobi word degree 79 on one literal frozen suborbit; at dyadic depth r=256 all remaining odd-valuation support must carry additional recurrence/transient budget at least 178. Exact CRT and recurrence controls and predecessor 9/47/e73 replayed. No tenth positive or lower count of remaining primes; independent proof queued.

**得到一个约束单个真实深相位的必要条件。** 在同一条冻结 H91 子轨道上，可以同时强制 \(6829,7793,9421\) 在 \(W\) 中各有恰好一次赋值。三者合并后的二进字符序列，精确最小递推阶数为 **79**。因此在这条子轨道的深度 \(r=v_2(E+St)-6=256\) 上，其余奇赋值素因子必须承担至少 **178** 的递推阶数与暂态预算。这个必要条件允许其余素因子随 \(t\) 改变。

九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决均已复验。第十个正项仍未知。

### 从实际 Pell 阶得到必要条件

设 \(h_t\) 是 \(W(Z_{E+St})\) 的平方自由核。冻结轨道上 \(W\) 为奇数且 \(5\nmid W\)。对 \(\ell\mid h_t\)，写
\[
\operatorname{ord}_{\ell}(\gamma)=2^{a_\ell}u_\ell,\qquad u_\ell\text{ 为奇数},
\qquad A=\max_{\ell\mid h_t}(a_\ell-6)_+ .
\]
这里取的是 \(\gamma=39480499+2496966\sqrt{250}\) 在模 \(\ell\) 的**实际阶**。

令 \(D_i=X_{2^{6+i}}\)。对 \(i\ge A\)，\(\gamma^{2^{6+i}}\) 在模 \(\ell\) 的阶为 \(u_\ell\)，故其迹半值 \(D_i\) 非零。若 \(u_\ell=1\)，则 \(D_i=1\)。否则，令
\[
m_\ell=\min\{m\ge1: 2^m\equiv 1\ \text{或}\ -1\pmod{u_\ell}\}.
\]
实部在单位反演下不变，所以 \(m_\ell\) 是 \((D_i/\ell)\) 的一个周期。将 \(-1\) 编码为一，取一个周期的字多项式 \(P_\ell(x)\)，则该序列的生成函数为
\[
\frac{P_\ell(x)}{1+x^{m_\ell}}\quad\text{于 }\mathbf F_2[[x]].
\]
令 \(d_\ell\) 为约分后分母的次数，常零序列取 \(d_\ell=0\)。起点在周期内平移时，字多项式在模 \(1+x^{m_\ell}\) 下乘以 \(x\) 的幂，故最小分母不变。

将一个支持集合 \(B\) 的这些生成函数按共同起点 \(i=A\) 相加，记其约分后分母次数为 \(d_B\)。对真实冻结相位，前一轮的原式读数给出
\[
(h_t/D_i)=+1\quad(i<r),\qquad (h_t/D_r)=-1.
\]
由于 \(D_i\equiv1\bmod4\)，二次互反律把这些读数化成各 \((D_i/\ell)\) 相乘。若 \(r\ge A\)，总生成函数首个非零系数在 \(r-A\)。它是严格真分式，且约分后分母常数项为一，所以其分母次数至少 \(r-A+1\)。合并 \(B\) 与其余支持时，分母次数至多 \(d_B+\sum_{\ell\notin B}d_\ell\)。若 \(r<A\)，单独的 \(A\) 已足够。因此统一得到
\[
\boxed{\quad A+d_B+\sum_{\substack{\ell\mid h_t\\\ell\notin B}}d_\ell\ \ge\ r+1.\quad}
\]

### 真实冻结子轨道

以下三条同余由原 \(W\) 在模 \(\ell^2\) 直接复验。表中最后一列为 \(W/\ell\bmod\ell\)。

| \(\ell\) | 实际 Pell 阶 | \(t\) 的受保护余类 | \(W/\ell\bmod\ell\) |
|---:|---:|---:|---:|
| 6829 | 1366 | \(648\bmod4664207\) | 776 |
| 7793 | 866 | \(197\bmod3374369\) | 6585 |
| 9421 | 9422 | \(22\bmod6340333\) | 8742 |

三条余类合成
\[
t\equiv186186681682303318\pmod{99788950941413177539}.
\]
模数为奇数，因此这条子轨道与**每一个**精确二进深度 \(r\ge0\) 都相交。三素数的迹周期为 \(11,36,48\)，各自最小分母次数为 \(11,34,45\)。把三个字对齐相加并约分，分母为 `0xe39c70e39249c70e39c7`，次数恰为 \(79\)。三个字从 \(i=0\) 就周期化，故共同起点移到任意 \(A\) 时，合并次数仍为 \(79\)。

于是对这条真实子轨道的所有参数，
\[
A+\sum_{\substack{\ell\mid h_t\\ \ell\notin\{6829,7793,9421\}}}d_\ell\ge r-78 .
\]
在 \(r=256\)，右端为 \(178\)。例如，若其余素因子的实际 Pell 阶都没有超过 \(2^6\) 的二进部分，则它们的递推次数之和至少为 \(178\)。结论约束的是**实际奇赋值支持**，并未判定剩余支持能否全部由分裂素数构成。

两个独立算术反控也通过。\(13\) 和 \(29\) 的字符字各自恒为一，异或后整条序列消失。\(89\) 的周期字为 `00011`，最小分母次数为四，首次非零恰在下标三，达到上述递推界。它们仅用于检验约分与首位界，未计入真实冻结支持表。

### 离线复验

将前轮的完整 `h91_crossphase.py` 与下方 `recurrence.py` 放在一起，运行 `python3 recurrence.py h91_crossphase.py`。入口先执行原 9/47/e73 检查并核对冻结常量 SHA-256。新增部分用试除验证三个素数及实际阶，直接复验模 \(\ell^2\) 的同一目标，并独立计算生成函数。复跑输出 `degree 79 forced extra charge 178`。

Run `python3 -I -B recurrence.py h91_crossphase.py` in this directory. The second file is the pinned #1885 replay input.
