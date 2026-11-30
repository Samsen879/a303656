# Effective bounds on the original Pell +9 degenerate correction

在原冻结 Pell-250 轨道上，设 \(q=79^h\)、\(h\ge5\)、\(\|C\|_F\le100\)、\(\det C\ne0\)，且 \(\delta=-\det(P^TC+C^TP)=0\)。我复验了上一轮 \(D\le10^{10}\) 的排除，并得到两项加强。

- **允许 \(D\) 随 \(h\) 变化。** 任何整数命中必须满足
  \[
  79^h>\frac{m}{10^{23}(\log m)^5},\qquad m=R+Mk.
  \]
  将它与原轨道的唯一 79 进根逐位联用，先得 \(h\ge43\)，再经两次精确反馈得到 **\(h\ge294,\ k\ge10^{1113}\)**。这是对整个上述矩阵分支的初始区间排除。
- **固定平方自由部分的排除加强至 \(D\le10^{34}\)。** 改进来自基本 Pell 单位的约化连分数计数。若 \(q\le m\)，还必须有 \(D>m/[2\cdot10^{21}(\log m)^5]\)。

两个原生对照使用同一退化矩阵，分别在 \(h=5,7\) 通过 \(2,3,5,31,79\) 的全深度局部检查。第二个的 \(D=38407817972029\) 超出上一轮 \(10^{10}\) 的范围，现被新界严格排除为该矩阵的整数命中。原冻结九个正项和 47 个负门在复验中全部通过，包括 \(v_{4259}(2t+73)=1\)。**\(+9\) 的整数两平方状态仍未解决。**

## 技术报告

### 1. 冻结轨道与退化正规形

令 \(\beta=39480499+2496966\sqrt{250}\)，取下方脚本由原负门重建的 \(m=R+Mk\)，\(k\ge0\)。记
\[
y+w\sqrt{250}=\beta^m,\qquad
Y+Z\sqrt{250}=\beta^{2m},\qquad
U=Z/3.
\]
于是 \(Z=2yw,\ Y^2=1+2250U^2\)。原目标 \(t=500Z^4+180Z^2\) 满足
\[
t+9=9AB,\qquad A=1+30U^2,\qquad B=1+150U^2=5A-4.
\]

取
\[
P=\begin{pmatrix}1&-2\\2&1\end{pmatrix},\qquad
S=P^TC+C^TP,\qquad F=qS+C^TC .
\]
整数命中的精确定义为存在 \(z\in\mathbb Z^2\) 满足 \(q^2z^Tz=A\) 和 \(z^TFz=-4\)。第二个范数向量是 \((qP+C)z\)，其平方范数为 \(B\)。

因 \(\det S=0\)，若 \(S\) 半正定，则 \(F\) 正定，无法取值 \(-4\)。剩余情形写成 \(S=-2\mu\ell\ell^T\)，其中 \(\ell\) 是本原整数向量，\(\mu>0\) 是整数。整性来自 \(S\) 的偶对角和 \(\ell\) 的本原性。令 \(J_0\) 为逆时针直角旋转，写 \(P^TC=-\mu\ell\ell^T+uJ_0\)。取行列式得 \(u^2=5\det C\)，故 \(u=5s\)，\(\det C=5s^2\ne0\)。

若 \(5\mid\mu\)，则 \(C\) 是 \(P\) 乘整数矩阵，迫使 \(5\mid B\)，与 \(B\equiv1\bmod5\) 冲突。故 \(5\nmid\mu\)。由 \(C=(P/5)(-\mu\ell\ell^T+5sJ_0)\) 得 \(5\mid P\ell\)，即在高斯整数记号下 \(\ell=(1-2i)\ell'\)。令 \(b=\mu\|\ell'\|^2\)。直接计算得
\[
\|C\|_F^2=5b^2+10s^2,\qquad
\Delta=-\det F=25s^2(2bq-s^2).
\]
例如行列式公式可由秩一更新得到，其中 \(\ell^T\operatorname{adj}(C^TC)\ell=\|CJ_0\ell\|^2=25s^2\|\ell'\|^2\)。因此 \(1\le b\le44,\ 1\le |s|\le31\)，且 \(\Delta>0\)。唯一写成
\[
2bq-s^2=Dd_0^2,\qquad D\text{ 正平方自由},\quad d_0>0.
\]
这里 \(79\nmid Dd_0\)，并且 \((D/79)=-1\)，因为 \(Dd_0^2\equiv-s^2\bmod79\)。特别地 \(D\ne1,10\)，且 \(D<88q\)。

### 2. 上一轮 \(D\le10^{10}\) 的两次有效比较

下文使用 Matveev 的实数域乘积形式。对非零 \(\Gamma=\prod_i\alpha_i^{b_i}-1\)，正实代数数 \(\alpha_i\)，可用
\[
\log|\Gamma|>
-1.4\,30^{a+3} a^{4.5}f^2(1+\log f)(1+\log B_*)\prod_i L_i ,
\]
其中 \(a\) 是因子数，\(f\) 是实数域的次数，\(B_*\ge\max_i|b_i|\)，\(L_i\ge\max(fh_{\rm Weil}(\alpha_i),|\log\alpha_i|,0.16)\)。在这里 \(a\le3,f\le4\)，前置常数小于 \(10^{14}\)。[Matveev 原文](https://www.mathnet.ru/eng/im314) · [乘积形式定理 2.1](https://real.mtak.hu/104757/1/AMI_50_from131to144.pdf)

**第一次比较控制 \(q\)。** 写 \(h=2j+\iota\)，\(Q=79^j\)，\(H=2b79^\iota<10^4\)。精确方程给出
\[
(HQ)^2-HDd_0^2=Hs^2.
\]
若 \(HD\) 为平方，左侧的两个正整数因子中较大者超过 \(HQ\)，故 \(Q<s^2\)。这与 \(j\ge2\) 矛盾。否则令 \(E=\operatorname{sf}(HD)\)，取 **\(\mathbb Z[\sqrt E]\) 中最小的正范数一单位** \(\epsilon_E>1\)。具体由 \(\sqrt E\) 的周期 \(\ell_E\) 得出，偶周期取第 \(\ell_E-1\) 个收敛分数，奇周期取第 \(2\ell_E-1\) 个，下标自零起。此处使用这个整环的单位就足够，因为 \(d_0\sqrt{HD}\in\mathbb Z[\sqrt E]\)，并不需要把它认作最大整环的基本单位。

设 \(\Theta_1=HQ+d_0\sqrt{HD}=\rho_1\epsilon_E^{n_1}\)，其中 \(1\le\rho_1<\epsilon_E\)。则
\[
\Gamma_1=\frac{\rho_1\epsilon_E^{n_1}}{2H}\,79^{-j}-1
=-\frac{s^2}{2Q\Theta_1}\ne0.
\]
共轭 \(\bar\rho_1=Hs^2/\rho_1\)，且 \(n_1<200j\)。若 \(D\le10^{10}\)，则 \(E\le10^{14}\)。约化完全商的分子位移至多 \(\lfloor\sqrt E\rfloor\)，分母至多 \(E\)，故 \(\ell_E\le(\lfloor\sqrt E\rfloor+1)E\)。连分数递推给出
\(\log\epsilon_E<(2\ell_E+3)\log(2\sqrt E+1)<10^{23}\)。
对 \(79,\epsilon_E,\rho_1/(2H)\)，高度参数可取 \(10,10^{24},10^{24}\)。因此
\[
\log|\Gamma_1|>-10^{63}(1+\log(200j)),
\qquad
\log|\Gamma_1|<21-2j.
\]
比较得 \(j<10^{67}\)、\(\log q<2\cdot10^{68}\)。例如在 \(j=10^{67}\) 已矛盾，且 \(j/(1+\log(200j))\) 递增。

**第二次比较控制冻结指数。** 令 \(T=\operatorname{tr}F\)，\(V=q^2|\det(z,Fz)|\)。Cayley–Hamilton 恒等式给出
\[
V^2=\Delta A^2-4Tq^2 A-16q^4.
\]
令 \(L=\Delta A-2Tq^2\)，\(\Theta_2=L+V\sqrt\Delta\)。它的范数是
\[
N=4q^4(T^2+4\Delta)>0 .
\]
令 \(\lambda=\beta^4,\ X=\lambda^m\)，则 \(300A=X+X^{-1}+298\)。矩阵界给出
\[
\|F\|_F<500q,\quad |T|<1000q,\quad
\Delta<10^6q^2,\quad N<10^8q^6.
\]
对上一段得到的 \(q\) 界和实际 \(m\ge R>10^{116}\)，有 \(L>1\)。写 \(\Theta_2=\rho_2\epsilon_D^{n_2}\)，\(1\le\rho_2<\epsilon_D\)。由 \(1<\log\lambda<100\) 与 \(\Theta_2\le2L\) 得 \(n_2<200m\)。使用 \(\Theta_2=2L-N/\Theta_2\)，得到
\[
\Gamma_2=\frac{150\rho_2}{\Delta}\epsilon_D^{n_2}\lambda^{-m}-1,\qquad
|\Gamma_2|\le \frac{299+600|T|q^2+150N}{X}<e^{-m/2}.
\]

**零线性型已分别检查。** 第一式的误差严格为负，因为 \(s\ne0\)。第二式若为零，就有 \(\lambda^m\in\mathbb Q(\sqrt D)\cap\mathbb Q(\sqrt{10})=\mathbb Q\)，但其共轭是 \(\lambda^{-m}\ne\lambda^m\)。这也覆盖 \(V=0\) 的情形。若单位指数为零或某个底数等于 \(1\)，先删去该因子，再用同一保守常数。两个乘积均为正实数，故乘积减一为零与相应实对数线性型为零完全等价。

当 \(D\le10^{10}\)，同一连分数界给 \(\log\epsilon_D<10^{17}\)。由 \(\bar\rho_2=N/\rho_2\)，可取次数四的高度参数 \(10^3,10^{18},10^{70}\)。例如
\[
4h_{\rm Weil}(150\rho_2/\Delta)
\le 2(\log\epsilon_D+\log N)+4\log\max(150,\Delta).
\]
这样要求 \(m/2<10^{105}(1+\log(200m))\)，在 \(m\ge10^{109}\) 已不成立。实际 \(R>10^{116}\)，完成上一轮排除。脚本还独立复验 \(h=5\) 对照的两枚基本单位：\(E=158\cdot6154112509\) 的周期是 \(117168\)，单位系数模 \(79^3\) 为 \((276183,60126)\)。\(D=6154112509\) 的对应结果是 \(42222\) 和 \((70549,309469)\)。

### 3. 增量：平方自由部分移动时仍受原轨道控制

**更紧的基本单位界。** 对平方自由 \(E>1\)，周期内的约化完全商 \((\sqrt E+u)/v\) 满足
\[
0<v<2\sqrt E,\quad \sqrt E-v<u<\sqrt E,\quad u^2\equiv E\bmod v .
\]
在该宽度为 \(v\) 的开区间内，每个根至多对应一个 \(u\)。模奇素数幂，非分歧时至多两根，分歧时仅一次幂可能有根。模 2 的幂至多四根。因此模 \(v\) 至多 \(4\cdot2^{\omega(v)}\) 根，利用 \(2^{\omega(v)}\le\tau(v)\) 和 \(\sum_{v\le x}\tau(v)\le x(1+\log x)\)，有
\[
\ell_E\le8\sqrt E(1+\log(2\sqrt E)),\qquad
\log\epsilon_E<(2\ell_E+3)\log(2\sqrt E+1).
\]
把它代入原两次比较，可直接将平方自由范围推进至 \(D\le10^{34}\)。第一步用 \(E\le10^{38}\)、\(\log\epsilon_E<10^{24}\)，高度参数 \(10,10^{25},10^{25}\)，得到 \(j<10^{68}\)、\(\log q<2\cdot10^{69}\)。第二步用 \(\log\epsilon_D<10^{22}\)，高度参数 \(10^3,10^{23},10^{71}\)，最终要求 \(m/2<10^{111}(1+\log(200m))\)，在 \(m\ge10^{115}\) 矛盾。两处非零证明均沿用原式。

**对 \(D\) 无固定上限。** 若 \(q>m\)，所报 \(q\) 下界自动成立。否则 \(q\le m\)，仍有 \(L>1,\ n_2<200m,\ |\Gamma_2|<e^{-m/2}\)。用 \(D<88q\)、\(\log q>20\)，上式给 \(\ell_D<60\sqrt q\log q\)、\(\log\epsilon_D<100\sqrt q(\log q)^2\)。又有 \(\log N<8\log q\)、\(\log\max(150,\Delta)<3\log q\)，故第二个乘积可取高度参数
\[
10^3,\quad 500\sqrt q(\log q)^2,\quad 500\sqrt q(\log q)^2.
\]
比较并用 \(1+\log(200m)<2\log m\)，即得 \(q>m/[10^{23}(\log m)^5]\)。若保留 \(D\) 而用 \(\log m\) 界住各对数，则 \(\log\epsilon_D<20\sqrt D(\log m)^2\)，后两个参数可改用 \(40\sqrt D(\log m)^2\) 和 \(100\sqrt D(\log m)^2\)。这给出了 \(q\le m\) 时所报的 \(D\) 下界，也直接限制 \(d_0^2<176\cdot10^{21}q(\log m)^5/m\)。

**与原冻结指数合并。** 复验得 \(\beta^{2M}\equiv1+34\cdot79\sqrt{250}\bmod79^2\)，且 \((Y,U)\equiv(20,34)\bmod79\) 在整个冻结类上恒定。二项式展开给出
\[
A(k+d\,79^j)\equiv A(k)+13d\,79^{j+1}\pmod{79^{j+2}}
\quad(j\ge0).
\]
由于 \(A(k)\equiv0\bmod79\)，条件 \(79^{r+1}\mid A(k)\) 恰给出一个 \(k\bmod79^r\) 类。整数向量强制 \(q^2\mid A(k)\)，所以必须取 \(r=2h-1\)。

用 \(10^{116}<R<10^{117}\)、\(\log R<351\) 及 \(10^{23}351^5\,79^{42}<10^{116}\)，得到 \(h\ge43\)。取对应类的最小非负代表 \(K_0\)，则 \(m\ge R+MK_0\)。函数 \(m/(\log m)^5\) 在此范围递增。用这个新最低指数再计算所需深度及其最小代表，就得到两次反馈。复验结果为
```text
h >= 43: unique necessary class modulo 79^85
bootstrap: h >= 127 and k >= 10^479
bootstrap: h >= 294 and k >= 10^1113
literal k, h, squarefree D: 475615042029447126 5 6154112509
literal k, h, squarefree D: 316926446537731234617742133 7 38407817972029
fundamental units, both local controls, all original gates: PASS
```

这里完成的是两次反馈。进一步要排除所有 \(k\)，必须控制该唯一 79 进根的截断代表相对于模数的大小，或利用未用完的范数方程给出更强的约束。有限次反馈无法保证以后没有一长串零数字。上述界也没有覆盖 \(\delta\ne0\) 或较大矩阵。

## 完整标准库复验 `replay.py`

运行 `python -u replay.py`。脚本重建原 CRT，检查九条真范数恒等式、全部 47 个负门、整数常数、两枚基本单位、两次反馈与两个原生局部对照。解析比较的证明在上文。

See `replay.py`.
