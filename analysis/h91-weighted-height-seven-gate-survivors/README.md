把实际 Pell 单位代入 Matveev 的**加权系数界**后，得到了一条比固定矩形更强的有效排除曲线。对 \(h=17\)，它在每个冻结点排除 **\(\log r\le10^{-22}\ell\)**，其中 \(\ell=2(R+Mk)\)。七门则给出精确的 \(h,r\) 联合条件，但不会单独淘汰任何允许的 \(h\)。我构造了一族通过七门、仍在整数搜索高度内、且超出这条对数界的参数。第十个 \(+25\) 整数见证仍未找到。

### 用实际单位得到排除曲线

设 \(D=2hr^2\)，\(C=2c\)，并记
\[
L=11h^2r^4+18hr^2-4,\quad
a=r\sqrt{2h/5},\quad X=\beta^\ell,\quad
\eta=c+10rZ\sqrt h .
\]
若整数平方测试通过，可取 \(c\ge0\)，且
\[
\eta-L/\eta=a(X-X^{-1}).
\]
任取在 \(\mathbb Z[\sqrt h]\) 中范数为一的单位 \(\epsilon>1\)。令 \(\rho=\log\epsilon\)，归一化 \(\eta=\gamma\epsilon^n\)，其中 \(\sqrt L\le\gamma<\epsilon\sqrt L\)，并令 \(V=\rho+1+\log h+\log r\)。

把 \(\log(\gamma/a)\) 放在 Matveev 加权参数的最后一项。三个高度参数可取 \(2\rho,40,20V\)，对应 \(\epsilon,\beta,\gamma/a\)。由 \(\eta/\sqrt L\le1+X\) 得 \(2n\rho\le2\log(1+X)<40\ell\)，因此加权系数界可取
\[
B=\max(1,2\ell/V).
\]
当 \(146hr^2X^{-2}\le1/2\) 时，整数见证必须满足
\[
\boxed{\displaystyle
2\ell\log\beta-\log(292h)-2\log r
<
1.6\cdot10^{19}\rho V
\left[1+\log\max(1,2\ell/V)\right].
}
\]
这里 \(\eta/(aX)\ne1\)，否则原恒等式给出 \(L=a^2\)。因此对数式确实非零。该推导允许对数之间存在依赖，也没有对近抵消设额外假设。[Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314)

对 \(h=17\)，用 \(\epsilon=33+8\sqrt{17}\)，有 \(\rho<5\)。在冻结起点 \(\ell\ge2R>10^{116}\) 处及其以后，若 \(\log r\le10^{-22}\ell\)，则 \(V<2\cdot10^{-22}\ell\)。函数 \(v[1+\log\max(1,2\ell/v)]\) 随 \(v\) 单调增加，故右端小于 \(0.848\ell\)，左端大于 \(\ell\)。这给出上面的逐点排除，比仅用未加权的 \(1+\log\ell\) 更强。

### 七门对 \(h,r\) 的实际约束

令 \(x=hr^2\bmod p\)，\(F_p(x)=11x^2+B_px-4\)。原保护给出前六门 \(B_p=18\)，而 \(e=73\) 门给出 \(B_{4259}=380\)。由于 \(h,r\) 都是这些素数处的单位，\(x\) 的平方类恰为 \(\left(\frac hp\right)\)。

下表每格为 **（使 \(F_p(x)\) 成为单位平方的 \(x\) 个数，使 \(F_p(x)=0\) 的 \(x\) 个数）**。

| \(p\) | \(x\) 为平方 | \(x\) 为非平方 |
|---:|---:|---:|
| 3 | \((1,0)\) | \((1,0)\) |
| 7 | \((1,0)\) | \((2,0)\) |
| 11 | \((3,0)\) | \((2,1)\) |
| 19 | \((6,1)\) | \((2,1)\) |
| 23 | \((4,0)\) | \((8,0)\) |
| 31 | \((9,2)\) | \((6,0)\) |
| 4259 | \((1057,0)\) | \((1072,0)\) |

若某格为 \((u,z)\)，则固定 \(h\) 后，通过该门的 \(r\) 在 \(\mathbb Z_p^\times\) 中的归一化 Haar 测度恰为
\[
\frac{2u+z/(p+1)}{p-1}.
\]
单位平方项直接提升。零项都是简单根，且 \(r\) 为单位，所以在每个零余类内，右端均匀分布于 \(p\mathbb Z_p\)。其中平方的比例为 \(1/[2(p+1)]\)。

**七门不能单独排除某个 \(h\)。** 每一格都有单位平方。对任意固定的允许 \(h\)，在每个 \(p\) 选一个匹配平方类的 \(x\)，便能选定 \(r\bmod p\)。甚至可以要求 \(r\) 本身只有分裂素因子：将这些非零 \(r\) 余数写成有限域范数 \(u^2+v^2\bmod p\)，再用 CRT 选择异奇偶且互素的整数 \(u,v\)。固定非零 \(v\) 后，只需对其在七门外的素因子另加 \(u\not\equiv0\) 的条件。于是 \(r=u^2+v^2\) 给出无穷多个合法乘子，并在每个冻结点通过七门。

一个小的实际控制是 \(h=17,r=457\)，此时 \(D=7100866\)，七门右端依次为 \(1,4,1,4,4,25,1125\)，均为单位平方。它被新高度界排除。反过来，取
\[
r=457^{\,1+2107710j}.
\]
七门读数保持相同。对每个足够大的冻结 \(\ell\)，可选 \(j\) 使 \(\log r=\ell+O(1)\)。这仍低于 \(D=O(Z^2)\) 的整数搜索上界，但上述对数不等式在这个尺度不产生矛盾。这是一族明确的未决参数，不能据此认定有整数坐标。

### 完整复验入口

将下列代码保存为 `check.py`，运行 `python3 -I -B check.py verify_nine.py verify.py`。两个输入均由原始 SHA-256 固定。我已复跑，得到 `PASS: 9 integer identities +47 coprime negative blocks`，首 48 门通过，且实际 \(e=73\) 仍为 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。[固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

See `check.py` for the corrected exact replay. The finite gate counts are for unit parameters at the seven primes.

Root checked the weighted coefficient ordering against Matveev's Corollary 2.3 and equation (1.3). For the actual heights in that order, the last coefficient is 1 and each other weighted numerator is below 40ℓ. The replay verifies the first six coefficients as 18 reduced modulo p, both original pinned verifiers, and the protected e73. The logarithmic bound is not an existence result for the surviving corridor.
