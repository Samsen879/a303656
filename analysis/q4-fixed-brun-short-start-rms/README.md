# Native Q4 short start-average mean square for a fixed Brun divisor

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is the fixed original divisor 65 and content 6, and a short **start-average RMS** result, not every-start or all-divisor cancellation. Run `python3 -I -B replay.py` for exact original Brun support, phase and full-modulus fibre counts.

固定 $d=65,\ g=6$ 的整个光滑宽层，可以在宽度 **$S=X^{117/125}$** 的起点区间上取得原带符号和的均方根节省
$
\left(\frac1S\int \psi\!\left(\frac{Z-Z_0}{S}\right)
|\mathcal E_\alpha(Z)|^2\,dZ\right)^{1/2}
\ll_{\epsilon,\psi} H X^{-1/800+\epsilon}.
$
这里 $\psi\ge0$ 是积分为 $1$ 的固定光滑函数，支撑在 $(0,1)$，且 $[Z_0,Z_0+S]\subset[X/3,X]$。$\mathcal E_\alpha$ 保留原 $X/32<q\le X/16$、$K=X^{1/5}$、原 Brun 系数、全模底行纤维和每个起点的字面窗口宽度 $H=CX^{2/3}$。两相位 $73,181\bmod216$ 分别成立。原小 $E$、$|r|>X^{3/10}$ 的带符号二阶矩切片，在更短的 **$S=X^{463/500}$** 上已有任意幂次的平均节省。[原宽层与频率格](https://github.com/Samsen879/a303656/pull/2434)

### 起点平均如何支付长滞后

令 $R=X^{-1/40}$、$\Lambda=XR^2$、$A_w=H/(XR)$。把每行上下端点差写成原来的两段指数积分。对每一对完整纤维和每组端点参数，频带内的配对相位 $\Phi$ 满足
$
|\Phi'(Z)|\asymp
\begin{cases}
K|r|/(aXR^3),&\text{同号且 }|r|>X^{29/100},\\
K/(XR),&\text{异号}.
\end{cases}
$
同号下界来自 $\partial_q\partial_Y U\asymp X^{-2}R^{-3}>0$；两个端点参数独立所带来的相对误差为 $O(H/(a|r|))$。继续微分给出 $|\partial_Z^j\Phi'|\ll_j|\Phi'|\Lambda^{-j}$，固定配对权的 $j$ 阶导数则为 $O_j(A_w^2\Lambda^{-j})$。

在 $S=X^{117/125}$ 上，同号长滞后有 $S|\Phi'|\gg X^{1/1000}$，异号项在所有滞后上都有更大的下界。反复分部积分给出逐纤维对的任意幂次节省，足以吸收原频率、角向格和纤维的多项式计数。若只取 $|r|>X^{3/10}$，同一论证在 $S=X^{463/500}$ 上仍有 $X^{1/1000}$ 的消振余量。这也适用于保留距零不超过 $X^\tau$ 的双侧近区，任意固定 $\tau>0$ 下，光滑频带核在其补集上有任意幂次衰减。

### 如何补齐固定除子的短滞后

取 $J=X^{29/100}$。异号项已经由起点平均支付。剩余的同号短滞后，在长度 $aR^2$ 的角向支撑上作离散 $H^1$ 插值，得到 Fourier $\ell^1$ 界
$
\ll A_w^2\sqrt{1+K|r|/(aR)}.
$
这里用的是两行角向导数之差。原硬 $q$ 带是区间掩码，只添一个对数。固定 $d=65$ 的全模相关完成，在每个非零工作频率和滞后上对 $a$ 求和，为 $O_\epsilon(X^{3/4+\epsilon})$，包括共享素数的完整幂次。因此同号非零短滞后二阶矩至多为
$
A_w^2 X^{\,3/4+1/5+29/100+(29/100-11/40)/2+\epsilon}
=A_w^2 X^{499/400+\epsilon}.
$
同号对角为 $O(A_w^2 X^{23/20})$。折回原和的 Cauchy 因子平方为 $O(X^{7/10})$，给出上面的均方根界。[固定除子全模相关与角向插值](https://github.com/Samsen879/a303656/pull/2435)

长滞后的节省来自**不同起点间的相位移动**。均方根界允许少量起点出现更大的值，因此逐起点近侧补偿仍待证。整个宽层的均方根结论限于固定 $d=65$，跨除子混合项和完整 Boolean 目标仍待证。

### 实际 Brun 支撑计数复验

下面的 Python 复验使用上一轮的四行。此时 $13\le v=X^{1/2000}<17$，原 Brun 箱各只有一个素数 $5,13$，所以实际支撑是 $1,5,13,65$，且 $\rho(65)y_0(65)=28/75$。两相位的全模计数均为 `[520, 312, 160, 96]`，按原周期 $P$ 计，匹配边的零偏移有 24 对，全模中有 384 对。代码已运行通过。[原 Brun 箱构造](https://github.com/Samsen879/a303656/pull/2276)


Dependencies: #2276, #2434, #2435, #2439.
