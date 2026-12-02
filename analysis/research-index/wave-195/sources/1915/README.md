# Certify a deep joint H91 1439-adic obstruction and exact single-prime density

Actual frozen pairs at distance 385826307 share valuation ≥3 in two full start classes, but cannot both be two-square because the distance caps at 3. Computes exact passing density at this single inert prime, not global positive density. Original deep controls and 9/47/e73 replayed; no tenth positive. Independent proof queued.

**在真实冻结 H91 上，固定距离 \(d=385826307\) 后，有两个完整的模 \(719\cdot1439^2\) 起始类，两个原目标都被 \(1439^3\) 整除，却不可能同时成为两平方和。** 两个起始类是
\[
t\equiv238977830,\ 1463853418\pmod{1488848399}.
\]
这里 \(1439\equiv3\bmod4\)。两端若都是真两平方和，赋值就都必须至少为四，但这个距离的四次式赋值恰为三，排除了这种联合提升。

我还算出了该距离在 **全部冻结参数**上通过 \(1439\) 单素数联合偶赋值门的精确自然密度：
\[
\boxed{\frac{531515772361}{535985423640}}.
\]
它只衡量一个素数上的双目标条件。九个受保护整数正项、47 个负门和 \(e=73\) 原否决已重跑。第十个整数正项仍未知。

### 从距离算出两个根的分离深度

记 \(F_t=W(Z_{E+St})\)。设 \(p\equiv3\bmod4\)，实际步长阶为 \(T\)，且 \(\gamma^{ST}\) 模 \(p^2\) 的偏移恰有一次 \(p\)-赋值。在同一个 \(t=a+Tz\) 根类中，如果两个端点的原始下一位斜率都是单位，则逐位提升给出唯一的 \(\alpha,\beta\in\mathbf Z_p\)，满足
\[
v_p(F_{a+Tz})=1+v_p(z-\alpha),\qquad
v_p(F_{a+Tz+d})=1+v_p(z-\beta).
\]
这里用到 \(\gamma^{STp^j}\equiv1+p^{j+1}U\bmod p^{j+2}\)，所以单位斜率在每一层保持。

在跨迹分支中，可直接由固定距离算出 \(h=v_p(\alpha-\beta)\)。取第一端的精确 \(p\)-进根，即 \(z=\alpha\)，并记
\[
g=Sd,\quad x=X_g,\quad y=X_{2n+g},\quad r=X_{2n},\quad L=xy+89.
\]
第一端满足 \(r^2+178r+12321=0\)。由 \((r-xy)^2=(x^2-1)(y^2-1)\)，得到
\[
C(x)=x^4-12322x^2+7921
     =L(2rx^2+178-L).
\]
若 \(2rx^2+178\) 及原差值中的两个 Pell \(Z\) 因子都是单位，就有
\[
v_p(C(X_{Sd}))=v_p(L)=v_p(F_{a+T\alpha+d})=1+h.
\]
这从**距离单独确定**两个真实提升根的分离深度。

对本例，\(p=1439,\ T=719\)。四个原根类为 \(205,327,335,457\bmod719\)。固定 \(d\) 后，两个共同根类是 \(205\to327\) 和 \(335\to457\)。相应斜率是 \((516,791)\)、\((648,923)\)，距离因子的两个单位读数为 \(456,1201\)。原距离计算给出
\[
C(X_{Sd})\equiv179p^3\pmod{p^4}.
\]
所以两个共同根类都有 \(h=2\)。在共享的深度二圆盘内，至少一端的 \(z\)-距离赋值恰为二，故相应原 \(F\) 的赋值恰为三。下列实整数读数覆盖了这一结论的不同边界：

| \(t\) | \(\bigl(v_{1439}(F_t),v_{1439}(F_{t+d})\bigr)\) |
|---:|:---:|
| 2045041 | \((2,2)\) |
| 238977830 | \((3,3)\) |
| 1197273090626 | \((4,3)\) |
| 406694590757 | \((3,4)\) |
| 1463853418 | \((3,3)\) |
| 1058546216708 | \((4,3)\) |
| 267967716839 | \((3,4)\) |

### 精确联合密度

在一个共同根类，把 \(z\) 当作均匀 \(p\)-进参数。两端都通过，等价于 \(v_p(z-\alpha)\) 与 \(v_p(z-\beta)\) 都为奇数。在分离深度 \(h\) 之前，两个赋值相同；在共享深度 \(h\) 的圆盘内，至少一个赋值恰为 \(h\)。因此条件密度为
\[
(1-p^{-1})\sum_{\substack{1\le j<h\\j\ {\rm odd}}}p^{-j}
+\mathbf1_{h\ {\rm odd}}p^{-h}\frac{p-1}{p+1}.
\]
本例 \(h=2\)，共同根类内的联合通过率为 \((p-1)/p^2\)。在 719 个起始类中，713 个两端都不命中，4 个只命中一端，2 个共同命中。单端命中类的通过率为 \(1/(p+1)\)，故全轨密度为
\[
\frac{713+4/(p+1)+2(p-1)/p^2}{719}.
\]
将估值截断到有限深度即可用整数余类计数，未决定的尾圆盘密度趋于零，所以这里得到的是自然密度。

### 离线复验

将此前完整标准库复验保存为 `h91_crossphase.py`，下方保存为 `joint_power.py`，运行 `python3 joint_power.py h91_crossphase.py`。入口先重跑 9/47/e73，再核对冻结常量、全部 719 个首层地址、两个深层圆盘及原 \(W\) 的高位估值。

Run `python3 -I -B joint_power.py h91_crossphase.py`. The second file is the pinned protected input.
