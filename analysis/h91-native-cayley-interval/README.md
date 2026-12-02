# Native Cayley intervals: exact endpoint square-class exclusions

From the actual H91 frozen orbit and residual integer R. This proves that the two named endpoints cannot both be squares modulo R. It does not identify which endpoint fails or decide the separate (7,44) question. The negative product detects a genuinely nonequal edge at the stated location and not merely a transported copy of the old edge.

**原 16 步区间 \([2,18]\) 给出双端否决。** 固定 \(j=7,\ n_i=44+50000i\)，一次整段 Jacobi 计算就证明 \((7,100044)\) 与 \((7,900044)\) 的原纵坐标平方值不能同时为模 \(R\) 平方。两端的单独符号未求，\((7,44)\) 也仍未判定。

### 从原递推取出双端平方类

保留字面 \(f\)、有限 Hensel 中心 \(r\) 和原式
\[
4F_i\equiv(a_i-rb_i)^2\,31^{2j}V_i\pmod R .
\]
令 \(H=\beta^{50000}\)、\(z=H+H^{-1}\)，沿用原中点字 \(W_i\) 和边字 \(E_i=W_i^2-K\)。相邻中点的迹相加给出新的边界因子
\[
S_i=W_{i-1}+W_i=2DzV_i,\qquad S_iS_{i+1}=z^2E_i,\qquad D=250.
\]
因此
\[
z^{32}\prod_{i=2}^{17}E_i
=S_2S_{18}\left(\prod_{i=3}^{17}S_i\right)^2\pmod R.
\]
实算 \(z\)、区间积及 17 个节点因子均为单位，区间积 Jacobi 为 \(-1\)。这给出双端否决，无需逐点求符号。也可只取 \(W_9,W_{10}\)，用四次迹倍增求 \(z_{16}\)，直接得到同一个 \(S_2S_{18}\)。[迹倍增的 Chebyshev 恒等式](https://dlmf.nist.gov/18.18.E21)

用四次子积判定 \(+,+,+,-\)，从负区间定位到**实际第 16 边** \((7,800044)\leftrightarrow(7,850044)\)。复验还得到
\[
\gcd\!\left(R,\prod_{i=2}^{17}(E_i-E_0)\right)=1.
\]
故新负边在每个残余素数上都与旧负边 \(E_0\) 不等值。保持模 \(R\) 的实际步进核，并把原局部粗格细分为 \(3M,3N\) 后，两种边值同时出现在无限多实际移位上。


Run `python3 -I -B check.py`. Exact antecedent #2539.
