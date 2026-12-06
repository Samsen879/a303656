# Cubic elimination of native forward and reversed 2:3 inventory planes

The same two small integer norm certificates work in all three original phases. Only relation pairs whose actual row span contains this stock-plane relation are excluded. This is not a full-top classification and no H_B conclusion is claimed. The checker independently reconstructs the ring determinant and verifies both literal physical gcds, treating the full giant physical row by modular Dickson evaluation.

**两个整数 Bézout 证书排除了一整类短关系对，覆盖两个字面块的全部三个相位。** 被排除的是强制两条谱库存成正向或反向 \(2:3\) 比例的关系对。每块只需一次固定三次消元，无需枚举短对、斜率或候选素数。其余全顶支撑和 \(H_B\) 仍未知。

### 可直接用于短关系对的判据

沿用原相位的 \(s_i=-2,4,1\)、伴随参数 \(c=20,-25\)、\(h=11-c\)，令 \(\gamma=s_i h/9\)。在同根共同深度上，
\[
x^h=bw^{-c},\qquad y^h=G^\gamma w^{11}/b.
\]
对 \(\varepsilon=\pm1\)，定义
\[
R_\varepsilon=(-3c-22\varepsilon,\ 3+2\varepsilon,\ -2\varepsilon\gamma).
\]

**若短关系对 \(A,B\) 在每个库存素数 \(q\mid d\) 上的行张成空间都包含 \(R_\varepsilon\bmod q\)，则该短对可排除。** 这个测试也适用于秩一坐标。理由是 CRT 将 \(R_\varepsilon\) 确认为同深度关系，其对应单位是 \((x^3y^{-2\varepsilon})^h\)。由于 \(h/9\) 与 \(9d\) 互素，\(z=x^3y^{-2\varepsilon}\) 满足 \(z^9=1\)。而字面原点方向给出
\[
z^{3d}=\omega^{-2\varepsilon},\qquad
\omega=x^{3d}=y^{3d}=(\beta^E)^{3d},
\]
右端是原始三次单位。因此 \(z\) 必为精确 9 阶，其迹满足 \(\Psi_9(Z)=Z^3-3Z+1=0\)。

这类条件在阶模型中有实际内容。每个符号对应 \(\varphi(d)\) 个满库存形式记录
\[
x^9=G^{2t},\qquad y^9=G^{3\varepsilon t},
\qquad t\in(\mathbb Z/d)^\times.
\]
例如 \(t=1\) 给出短对 \((9,0,s_i-2-3\varepsilon)\)、\((-c,1,-2h/9)\)，其叉积内容为 1，并通过两条库存非零检验。下述整数证书排除它们的**实际算术命中**；这些形式记录未被用作原全顶样本。

### 同一三次消元覆盖两向和三相位

在原迹环 \(R=\mathbb Z[T]/(T^2+356T+49284)\) 中，置
\[
X=D_{3\cdot5^a}(T),\qquad Y=D_{22}(-356-T),\qquad
f(Z)=Z^2-XYZ+X^2+Y^2-4 .
\]
两个方向共用这一个相对迹二次式。记 \(b_0=-XY,\ c_0=X^2+Y^2-4\)。模 \(\Psi_9\) 时，乘以 \(f\) 的矩阵有三列
\[
(c_0,b_0,1),\quad(-1,c_0+3,b_0),\quad(-b_0,3b_0-1,c_0+3).
\]
取伴随矩阵第一列并作首一除法，得到逐系数核验过的恒等式
\[
B(Z)f(Z)+Q(Z)\Psi_9(Z)=r_a\in R.
\]
两个 \(M_a=r_a\overline r_a\) 分别有 **2058、7015 位**，与原负签名 \(V=D_{15gd}(38)-1\) 的 gcd 都是 1。若 \(V=kM_a+v\)，取整数 \(u,t\) 使 \(uv+tM_a=1\)，便有实际整数证书
\[
1=uV+(t-uk)\overline r_a\bigl(Bf+Q\Psi_9\bigr).
\]
商 \(k\) 由 Dickson 进位电路给出。这个恒等式在原有序根的任一共同深度上都禁止两行同时命中。


Run `python3 -I -B check.py`. Antecedent #2548.
