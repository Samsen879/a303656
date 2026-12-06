**固定原 \(\Xi\) 已有一条从整范数候选到两组整数坐标的精确算法。** 它把搜索变量改为较小的余块互补范数，把两侧取向恢复压缩成两次普通整数欧几里得下降。原生候选数从 **146396 位**降到 **74746 位**。这个计数仍太大，未做全扫，也没有找到新的合格分划。

### 搜索较小的互补范数

沿用两个已剥离已知高斯因子的余块 \(Q_1,Q_2\)，令
\[
C_i=N(Q_i),\qquad C=C_1C_2=N/P,\qquad
P=353\cdot1093\cdot3557\cdot2956614893 .
\]
若已知因子的选入范数为 \(u\mid P\)，余块互补范数为 \(E\mid C\)，则真实选入范数为 \(D=uC/E\)。因此精确普通高度及两头条件等价于
\[
\left\lceil\frac{uC}{H}\right\rceil\le E\le
\left\lfloor\frac{uC}{\ell}\right\rfloor,\qquad
E\equiv uC\,d^{-1}\pmod{96},\quad d\in\{37,49\},
\]
再附上 \(E\mid C\)。这里 \(D\equiv37,49\bmod96\) 正是原二进、三进两头的联合条件。

16 个 \(u\) 各给两个步长为 96 的窗口。用整数端点逐对核验，**32 个窗口内的整数互不重复**。精确计数表明，相对于直接枚举普通高度内通过两头的整数 \(D\)，候选数减少超过 \(3^{45220}/3{,}000{,}000\) 倍。两边计数都在真实整除检验之前取值。

### 一次阈值穿越恢复一块取向

对通过 \(E\mid C\) 的候选，先取
\[
e_1=\gcd(E,C_1),\qquad e_2=E/e_1 .
\]
由于 \(C_1,C_2\) 互素，这一步精确分开两块。若 \(Q_i=x_i+iy_i\)，每块只须预先计算一次
\[
r_i=-x_i y_i^{-1}\pmod{C_i}.
\]
对任意真因子 \(m=e_i>1\)，直接将 \(r_i\) 约化模 \(m\)。令 \(r\) 为该约化值。从 \((m,r)\) 开始做整数欧几里得下降，同时跟踪每个余数 \(s\) 的系数 \(a\)，使得 \(s\equiv ra\bmod m\)。在**第一个** \(s^2\le m\) 处停止，取 \(a+is\) 的首要单位代表，便得到唯一物理取向的互补因子 \(\beta_i\)。

其完备性来自相邻余数恒等式。第一次穿越时，前一个余数 \(s_{\rm prev}>\sqrt m\)，且
\[
s_{\rm prev}|a|+s|a_{\rm prev}|=m.
\]
故 \(|a|<\sqrt m\)。由于 \(r^2\equiv-1\bmod m\)，\(a^2+s^2\) 是 \(m\) 的正倍数，又严格小于 \(2m\)，只能等于 \(m\)。同余关系随后保证 \(\beta_i\mid Q_i\)。这一步既给确切范数，也保留原高斯取向。

```python
def crossing(m, root):
    if m == 1:
        return 1, 0
    r, s = m, root % m
    a0, a = 0, 1
    assert (s*s + 1) % m == 0
    while s*s > m:
        q, t = divmod(r, s)
        r, s = s, t
        a0, a = a, a0 - q*a
    assert a*a + s*s == m
    for x, y in ((a,s), (-s,a), (-a,-s), (s,-a)):
        if x % 2 and (x+y) % 4 == 1:
            return x, y
    raise AssertionError("no primary associate")
```

## Independent exact replay

Run `python3 -I -B verify.py`. The verifier builds the two literal Gaussian blocks and strips their four known oriented prime factors. It verifies all 32 residue-progressions are pairwise disjoint as sets of integers, the precise bit-length change of the pre-divisibility counts, and the independent two-sided Cornacchia control for the real but out-of-height divisor D=1093 (15 iterations on each side).

After genuine divisibility, the residual factors and original Gaussian blocks can be recombined and exactly divided. The seven lifted physical rows and six inert screens are additional checks for any proposed original row. The factorization and a qualifying split have not been found; no sixth row. Depends on #1752, #1756, #1761 and #1766.
