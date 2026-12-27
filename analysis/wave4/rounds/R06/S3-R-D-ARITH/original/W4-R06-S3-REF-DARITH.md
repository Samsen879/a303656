# A303656 · W4-R06-S3 · REF-DARITH

## 1. 裁决与精确命题

**ACCEPT。W4-R05-S2 / D-ARITH 的第一张盲审票（1 of 2）。** 原稿 RESULT CARD 在所列条件下成立。决定裁决的一步是对每个素数幂分别计算四角商的赋值。由此可判定一个素数在此格是否首次出现，以及它在共同因子中的全部重数。两个已点名的原生素数均有 \(m=1\)，没有一个能为 (10c) 的严格补集提供实例。

**PROVED · VERIFIED。** 固定整数 \(k\ge2,\ 1\le s<k,\ \epsilon=\pm1\)，令 \(H=3^k,\ h=3^s,\ N=3h,\ \Lambda=H/N\)。按 R04 §7 的有序坐标，\(\epsilon=+1\) 取 \((u,v)=(k,k-s)\)，\(\epsilon=-1\) 取 \((k-s,k)\)。\(C_\epsilon=C^*_{u,v}\) 是该格的原生四角商；星号去尽 \(2,3,5\)。取唯一满足 \(r^2+2=0\bmod N,\ 1+\epsilon r=0\bmod3\) 的 \(0\le r<N\)。在 \(r\bmod h\) 的其余两个提升中，以 \((d_i^2+2)/h=i\bmod3\) 定名 \(d_i\)，\(0\le d_i<N,\ i=1,2\)。

对 \((b,c)\in\{(9,25),(-3,5),(-3,-5)\}\)，置
\[
 \Phi_H(T)=T^{2H/3}+T^{H/3}+1,\quad F=\Phi_H(b),\quad
 x=b^\Lambda,\quad y=c^\Lambda,\quad z=x^r.
\]
审查通过的三个整数等式为
\[
 \begin{split}
 D(b,c)&=\gcd(F,y^2+yz+z^2)=E_1(b,c)E_2(b,c),\\
 E_i(b,c)&=\gcd(F,|y-x^{d_i}|),\qquad \gcd(E_1,E_2)=1,\\
 D(9,25)&=C_\epsilon,\qquad
 D(-3,\kappa5)=\gcd(C_\epsilon,\Phi_H(-3),\Phi_H(\kappa5))
 \quad(\kappa=\pm1).
 \end{split} \tag{A}
\]
所有 gcd 取正值。对 \(q\mid E_i\)，原生两阶恰为 \(H\)，\(25=9^{d_q}\bmod q\) 的唯一指数 \(d_q\bmod H\) 满足 \(d_q=d_i\bmod N\)；在整个 \(E_i\) 上有 \(25^\Lambda=(9^\Lambda)^{d_i}\)。每个惰性 \(p\mid C_\epsilon\) 的整个 \(p\)-部分归入唯一 \(\kappa=\chi_5(p)\)，其中 \(\chi_5(1),\chi_5(2),\chi_5(3),\chi_5(4)=1,-1,-1,1\)。两个带符号整数互素。对 \(p\equiv1\bmod4\) 的可能因子，适用 (A) 的共同整除判定；原稿只对惰性因子声称两个符号合起来收全。

**PROVED · VERIFIED。** (10c) 有两层量词。先固定一个带符号分量、它的一个已认证正因子 \(D\)（可取整个分量），以及指定的 \(a\)。对每个满足 \(p\mid D,\ p<D\) 和 §6 条件的实际惰性素因子，原式 (8) 给出 \(Q=P^+(m)\) 的必要上界。某个已认证子因子上的排除仅涉及该子因子。再与 (10c) 的严格补集比较，只有 §6 的排除条件成立时才排除该 \(D,a\) 的全部合格真素因子。五次剩余类检查的计数适用于求 \(\delta\)；它没有包括生成 \(D\)、认证整除、素性、求 \(\varphi(a)\) 或认证实数比较的工作。

原稿卡片的假设原文如下。

> k≥2、1≤s<k 为整数，ε∈{−1,+1}，(b,c)∈{(9,25),(−3,5),(−3,−5)}。Cε 对 ε=+1 取 C*_(k,k−s)，对 ε=−1 取 C*_(k−s,k)。应用 (10c) 时 X=10^7，K≥0、J≥1、λ≥1 为整数，p>X 为惰性素数，ord_p 9=ord_p 25=H，m=(p−1)/(2H)>1，Q=P⁺(m)，a=m/Q，并保留冻结准入条件及其余五行删除。式 (8) 要求 p∣D 且 p<D，D 为指定带符号分量或其已证正因子。

## 2. 下一位的两个标签与标量分解

**PROVED · VERIFIED（R05 §§3.1–3.2）。** 写 \((1+t)^j=A_j+B_jt,\ t^2=-2\)。乘以 \(1+t\) 把 \((A,B)\) 送到 \((A-2B,A+B)\)。范数是 \(A_j^2+2B_j^2=3^j\)。从 \((A_1,B_1)=(1,1)\) 起，模 3 的两项一直相等且可逆，因为 \((v,v)\) 变为 \((-v,-v)\)。

在 \(1+\epsilon d=0\bmod3\) 的分支，\(A_j-\epsilon B_jd\equiv2A_j\ne0\bmod3\)。它乘 \(A_j+\epsilon B_jd\) 得 \(3^j-B_j^2(d^2+2)\)。故该分支模 \(3^j\) 的根唯一，为 \(-\epsilon A_j/B_j\)。记 \(A=A_s,\ B=B_s\)，在模 \(N\) 下取
\[
 r=-\epsilon A_{s+1}/B_{s+1},\qquad d_1=-\epsilon A/B,\qquad d_2=2\epsilon B/A .
\]
\(d_1,d_2\) 的误差分别同余于 \(h/B^2,2h/A^2\bmod N\)。两个分母模 3 都是 1。故模 \(h\) 它们与 \(r\) 同根，下一位的误差分别为 \(1,2\)；\(r\) 的误差为 0。三个数互异且已用尽三个提升。由于 \(N\mid H\)，\(d_q\bmod H\) 的代表选择不会改变误差位。

**PROVED · VERIFIED。** \(F>0\) 为奇数，模 3 等于 1。若 \(5\mid F\) 则 \(b^H=1\bmod5\)，而 \(9,-3\) 模 5 的阶分别为 \(2,4\)，均不整除 \(H\)。故 \(\gcd(F,30)=1\)，且 \(b,c\) 为模 \(F\) 的单位。对每个 \(q^e\mid F,\ e\ge1\)，\(b^H=1\bmod q^e\)。若 \(b^{H/3}=1\bmod q\) 则 \(q\mid3\)，矛盾。\(H\) 是 3 的幂，故模 \(q\) 和模 \(q^e\) 的阶均为 \(H\)，相应的 \(x\) 的阶为 \(N\)。

在环 \(\mathbb Z/F\) 中，\(\omega=x^h\) 满足 \(\omega^2+\omega+1=0,\ \omega^3=1\)。两个误差提升就是 \(r+h,r+2h\) 的无序对，指数按 \(N\) 取模。于是
\[
 (y-x^{d_1})(y-x^{d_2})=y^2+yz+z^2\pmod F,\qquad
 (x^{d_1}-x^{d_2})^2=-3z^2\pmod F.                  \tag{B}
\]
第二式来自 \((\omega-\omega^2)^2=-3\)。右边是单位，所以对每个 \(q\mid F\)，两个线性因子至多一个被 \(q\) 整除。如果其赋值为 \(v\)，二次式和 \(F\) 的 gcd 在该素数的赋值恰为 \(\min(v,v_q(F))\)。这同时证明 (A) 的乘积和互素性；只用不同零点在模 \(F\) 下“不相等”不足以得到这一结论。

若 \(q^e\mid E_i\)，则 \(y=x^{d_i}\bmod q^e\) 且 \(3\nmid d_i\)，所以 \(y\) 的阶为 \(N\)（模 \(q\) 亦然）。由 \(y=c^\Lambda,\ H=\Lambda N\) 得 \(c^H=1\bmod q^e,\ c^{H/3}\ne1\bmod q\)。分解 \(c^H-1=(c^{H/3}-1)\Phi_H(c)\) 遂给出 \(q^e\mid\Phi_H(c)\)。这解释了公式何以只须把第一个底数的 \(\Phi_H\) 写入最初的 gcd。

**PROVED · VERIFIED（相邻深度商）。** 以 \(r_j\) 表示模 \(3^j\) 的继续根，取 \(j=s,s+1\)。原稿 \(\mathcal G_s,\mathcal G_{s+1}\) 的第二输入模 \(F\) 分别等价于 \(y^3-z^3,\ y-z\)，因为 \(x^N=1,\ r\equiv r_s\bmod h\)。对 \(q\mid F\)，若 \(q\mid y-z\)，二次因子模 \(q\) 等于 \(3z^2\ne0\)。所以两项的 gcd 赋值在每个 \(q\) 上互斥，\(\mathcal G_s=\mathcal G_{s+1}D(b,c)\)。

## 3. 从 R04 的格定义重建四角商

**PROVED · VERIFIED（R04 §7 的局部接口）。** 令 \(\mathcal O=\mathbb Z[t]\)，\(\pi_\pm=1\pm t\)。原生字符 \(\chi(a+bt)=9^a25^b\) 取非零有理数值。对基向量 \(v_1,v_2\) 生成的格 \(I\)，R04 的整数 \(D^*(I)\) 是两个 \(|\operatorname{num}\chi(v_i)-\operatorname{den}\chi(v_i)|\) 的 gcd 去尽 \(2,3,5\)。分数先既约。对 \(q>5\)，分母可逆，\(q^e\mid D^*(I)\) 当且仅当 \(\chi\) 在 \(I\) 上恒为 \(1\bmod q^e\)。基向量足够，因为字符在加法及取负下变为乘法及取逆。

置 \(g=\pi_+^{u-1}\pi_-^{v-1}=\Lambda(1+\epsilon t)^s\)。祖格、两个父格、子格依次为 \(I_0=g\mathcal O,\ I_\pm=g\pi_\pm\mathcal O,\ I_*=3g\mathcal O\)。四角商为
\[
 C_\epsilon=D^*(I_*)D^*(I_0)/(D^*(I_+)D^*(I_-)).
\]
对上述任意一条边，\(3I\subset I'\subset I\)。假定 \(q\mid D^*(I)\)。对在 \(I\) 上的基值 \(T\)，\(T^2+T+1=3\bmod q\) 可逆，故 \(v_q(T^3-1)=v_q(T-1)\)。因此 \(D^*(3I),D^*(I)\) 的 \(q\)-赋值相同，夹在两者之间的 \(D^*(I')\) 也相同。两父格之和为祖格，因为 \((1+t,1-t)\) 同时含其和 2 与其积 3，因而含 1。于是有以下完整的赋值表。表内 \(v>0\)，父格可以互换。

| 模 \(q\) 上字符消去的格 | 祖格 | 父一 | 父二 | 子格 | \(v_q(C_\epsilon)\) |
|---|---:|---:|---:|---:|---:|
| 无 | 0 | 0 | 0 | 0 | 0 |
| 仅子格 | 0 | 0 | 0 | \(v\) | \(v\) |
| 一父与子格 | 0 | \(v\) | 0 | \(v\) | 0 |
| 两父（故祖、子亦被消去） | \(v\) | \(v\) | \(v\) | \(v\) | 0 |

表首先证明商为整数，再证明对任何与 30 互素的正模数 \(M_0\)，先把四角各与 \(M_0\) 取 gcd 再作商，所得为 \(\gcd(M_0,C_\epsilon)\)。逐列把 \(v\) 换为 \(\min(v,v_q(M_0))\) 即可。这是原稿在给定模数上重放四角的理由；一般的整数商并无这条截断性质。

写 \(X=\chi(g),Y=\chi(tg)\)。子格消去到 \(q^e\) 恰指 \(X^3=Y^3=1\bmod q^e\)。两父格的基值分别为 \((XY,X^{-2}Y)\) 和 \((X/Y,X^2Y)\)。在模 \(q\) 的域中，若 \(X,Y\) 都是非平凡三次根，则 \(Y=X\) 或 \(X^{-1}\)，两种情形各消去一个父格。若两者都为 1，则两父格均消去。若恰一者为 1，另一者非平凡，则两父格均未消去。且一个三次根模 \(q\) 为 1，便由上述因子 \(T^2+T+1\) 可逆而模 \(q^e\) 也为 1。故对每个 \(e\ge1\) 有
\[
 q^e\mid C_\epsilon\quad\Longleftrightarrow\quad
 \{X,Y\}\bmod q^e=\{1,\xi\},\quad \xi^3=1\bmod q^e,\ \xi\ne1\bmod q .       \tag{C}
\]
这里选择哪一项为 1 是逐素数的，整除 \(C_\epsilon\) 的不同素数可以选择不同项。

## 4. 逐素数幂接上标量公式

**PROVED · VERIFIED。** 对 §1 中任一对底数，置
\[
 U=x^A y^{\epsilon B},\qquad V=x^{-2\epsilon B}y^A.
\]
指数矩阵的行列式恰为 \(h\)，乘伴随矩阵给
\[
 x^h=U^A V^{-\epsilon B},\qquad y^h=U^{2\epsilon B}V^A.          \tag{D}
\]
对 \(q^e\mid E_1\) 代入 \(y=x^{d_1}\)，得 \(U=1,\ V=x^{-\epsilon h/B}\)；对 \(q^e\mid E_2\) 得 \(V=1,\ U=x^{h/A}\)。指数中的除法在模 \(N\) 下进行。\(x\) 的阶为 \(3h\)，两种保留的非平凡值在模 \(q\) 和 \(q^e\) 的阶均为 3。

反向，设 \(U,V\) 满足 (C) 右侧的轴条件。由于 \(A,B,2\) 模 3 均为单位，(D) 表明 \(x^h,y^h\) 均为模 \(q^e\) 的三次根且模 \(q\) 非平凡。因而 \(b,c\) 在两个模数上都恰有阶 \(H\)，\(q^e\mid F\)。现在 \(x^N=y^N=1\bmod q^e\)。在 \(U=1\) 的情形对指数 \(\epsilon B\) 取模 \(N\) 逆元，在 \(V=1\) 的情形对 \(A\) 取逆元，便分别给出 \(q^e\mid E_1,E_2\)。对 \((9,25)\)，正有 \((U,V)=(X,Y)\)。对每个 \(q>5,e\ge1\) 此判定与 (C) 相同，而两整数均与 30 互素，故 \(D(9,25)=C_\epsilon\)。

**PROVED · VERIFIED（重数交叉推导）。** 定义 \(d_q\) 只需模 \(q\) 的域。若原生两阶均为 \(H\)，则 9 的 \(H\) 个不同幂已经穷尽 \(T^H-1\) 的根，从而 \(d_q\) 唯一。对每个 \(q>5\)，若两阶均为 \(H\) 且 \(d_q\equiv d_i\bmod N\)，则
\[
 v_q(E_i(9,25))=\min\{v_q(9^H-1),\,v_q(25^H-1)\}.                \tag{E}
\]
不满足这些条件时该赋值是 0。上界由 §2。为证下界，令 \(q^e\) 同时整除两个幂差。\(T=25^\Lambda9^{-\Lambda d_i}\) 模 \(q\) 为 1 且 \(T^H=1\bmod q^e\)。而 \(1+T+\cdots+T^{H-1}=H\ne0\bmod q\)，故 \(T=1\bmod q^e\)。同理 \(q^e\mid F\)，下界得证。这一推导直接指出“全部重数”是哪个整数，不要求两个幂差本身具有相同的赋值。对固定 \(E_i\)，在各个素数幂上取同一截短标签，合并即得 §1 的整分量同余。整分量上的完整离散对数可能不存在，见 §8 的 CRT 对照。

**PROVED · VERIFIED（有序坐标的独立核对）。** 在 \(\mathbb Z/H\) 里取 \(\eta^2=-2,\ \eta=-1\bmod3\) 的根，§2 的 norm 构造对 \(j=k\) 给出它。映射 \(x+yt\mapsto(w_+,w_-)=(x+\eta y,x-\eta y)\) 是环同构 \(\mathcal O/H\mathcal O\cong(\mathbb Z/H)^2\)，逆映射的分母 \(2,2\eta\) 可逆。因为 \((1+\eta)(1-\eta)=3\bmod H\)，\(1-\eta\) 为单位，\(1+\eta\) 生成理想 \((3)\)。从而 \(I_{u,v}\) 的两个坐标独立地遍历 \((3^u),(3^v)\)。模 \(q\) 的关系指数 \(x+d_q y\) 在这两个坐标上的系数为
\[
 c_\pm=(1\pm d_q/\eta)/2,\qquad c_++c_-=1,\quad c_+c_-=(d_q^2+2)/8\bmod H .
\]
当 \(v_3(d_q^2+2)=s<k\)，两系数的截断赋值恰为 \(0,s\)。若 \(d_q=-1\bmod3\)，\(c_+\) 为单位，所以首次消去须 \(u\ge k,v\ge k-s\)，最小格为 \((k,k-s)\)。若 \(d_q=1\bmod3\)，两指标交换，最小格为 \((k-s,k)\)。这独立核对了符号和坐标的对应，也解释了审核时必须保留离散对数的底数顺序。

**PROVED · VERIFIED（直接按整数格消元）。** 还可以从两个线性 gcd 直接读出四角商。定义
\[
 L_i=\langle(H,0),(-\Lambda d_i,\Lambda)\rangle,\qquad
 J_1=I_*+\mathbb Zg,\quad J_2=I_*+\mathbb Z(tg).
\]
这里把格向量 \(a+bt\) 写成 \((a,b)\)。向量 \((a,b)\in L_i\) 恰当 \(\Lambda\mid b,\ H\mid a+d_i b\)。按 §2 的标签等式，\(g\in L_1,\ tg\in L_2\)；另一基向量的该线性式除以 \(\Lambda\) 后分别为 \(-\epsilon h/B,\ h/A\bmod N\)，乘 3 后为 0。因此 \(J_i\subseteq L_i\)。在 \(g,tg\) 坐标中，\(I_*=3I_0\)，两个 \(J_i\) 都是 \(I_0\) 的指数 3 子格，而 \([\mathbb Z^2:I_0]=\Lambda^2h\)。于是 \([\mathbb Z^2:J_i]=3\Lambda^2h=H\Lambda=[\mathbb Z^2:L_i]\)，故 \(J_i=L_i\)。又
\[
 (H/3,0)=A g-\epsilon B(tg).
\]
右边两系数模 3 非零；添加此向量到任一 \(L_i\) 后得到 \(I_0\)。具体基可以把 \((H,0)\) 换成 \((H/3,0)\)，保留第二基向量。

对原生字符，记 \(\ell_i=|25^\Lambda-9^{\Lambda d_i}|\)。由于分母只含 3 或 5，对每个 \(q>5\)，\(D^*(L_i)\) 与 \(\gcd(9^H-1,\ell_i)\) 有相同赋值，\(D^*(I_0)\) 与 \(\gcd(9^{H/3}-1,\ell_i)\) 有相同赋值。\(9^{H/3}-1\) 与 \(F\) 的 gcd 整除 3，又 \(3\nmid F\)，故
\[
 \frac{D^*(L_i)}{D^*(I_0)}=\gcd(F,\ell_i)=E_i(9,25).
\]
在 \(I_0/I_*=\mathbb F_3^2\) 中，两个父格给两条对角线，\(J_1,J_2\) 给两条坐标轴，正是全部四条一维子空间。子格消去时，非零三次字符的核恰有一条线；祖格也消去时四条线全在核内。结合 §3 的赋值平台，四角商只给两条坐标轴相应的两个商，每个质因子的重数保持不变。这给出 \(C_\epsilon=E_1E_2\) 的另一条整数证明，同时解释了 §8 group-ring 检验所比较的两个表达式。

**PROVED · VERIFIED（有符号的共同因子）。** 对 \(b=-3,c=\kappa5\)，有 \((U^2,V^2)=(X,Y)\)。轴条件平方后仍成立，§2 又给出两个 \(\Phi_H\) 的整除，故 \(D(-3,\kappa5)\) 整除 (A) 右边。反向，固定同时整除右边三个整数的 \(q^e\)。两个 \(\Phi_H\) 条件给 \(b^H=c^H=1\bmod q^e\)，从而 \(U,V\) 属于 \(H\) 次单位根子群。此群上平方的逆为 \(T\mapsto T^{(H+1)/2}\)。因此 (C) 对 \((X,Y)\) 成立便对 \((U,V)\) 成立；非平凡三次根的非平凡性模 \(q\) 保持。由 (D) 的反向即得 \(q^e\mid D(-3,\kappa5)\)。这一步逐 \(q^e\) 成立，足以证明共同因子的整数相等。

独立的符号检查也可用 \(\Phi_H(t^2)=\Phi_H(t)\Phi_H(-t)\)。两个因子的差为 \(2t^{H/3}\)，两因子均为奇数并与 \(t\) 互素，所以它们互素。这说明一旦选定底数的正确符号，该 \(\Phi_H\) 就收下它在 \(\Phi_H(t^2)\) 中的整个素数幂。

## 5. 哪个符号收下惰性素数

**PROVED · VERIFIED（R05 §4）。** 固定 \(p\mid C_\epsilon,\ p\equiv3\bmod4\)。由 §4，\(H\mid p-1\)，故 \(p=1+2Hm\)，\(m\) 为正奇数。对 \(\omega=9^{H/3}\)，有 \((2\omega+1)^2=-3\bmod p\)。若 \(-1\) 是平方，域中便有阶 4 的元素，与 \(4\nmid p-1\) 矛盾。因此 3 为非平方。又 \(3^{2H}=1\)，而 \(3^H=1\) 将使 \(3=(3^{(H+1)/2})^2\)，故 \(3^H=-1,\ (-3)^H=1\bmod p\)。

对任一奇素数 \(q\ne5\)，验证 \(5^{(q-1)/2}=\chi_5(q)\bmod q\) 可不调用任何外部互反律。在分裂域中取本原五次根 \(\xi\)，\(\xi+\xi^{-1},\xi^2+\xi^{-2}\) 是 \(T^2+T-1\) 的两根。两根不同，否则由和与积（积为 1）确定的无序对 \(\{\xi,\xi^{-1}\}\) 和 \(\{\xi^2,\xi^{-2}\}\) 会相同。Frobenius 固定第一个和，恰当 \(q\equiv\pm1\bmod5\)。这是二次式在域内有根、即 5 为平方的充要条件。域中非零平方共 \((q-1)/2\) 个，正好是 \(T^{(q-1)/2}=1\) 的全部根（乘法群的元素阶整除群阶，由生成子群的陪集计数即得）。其余单位的该次幂为 \(-1\)，公式得证。

对惰性 \(p\)，\(5^{2H}=1,\ 5^H=\pm1\bmod p\)，且
\(5^{(p-1)/2}=(5^H)^m=5^H\)，故 \((\kappa5)^H=1\) 恰选 \(\kappa=\chi_5(p)\)。若 \(p^e\mid C_\epsilon\)，§4 已给 \(9^H=25^H=1\bmod p^e\)。在奇素数幂上 \(T^2=1\) 只有 \(\pm1\) 两根，因为 \(T-1\) 和 \(T+1\) 不可能同时被 \(p\) 整除。因此两个 \(H\) 次幂的符号由模 \(p\) 唯一提升到模 \(p^e\)，且 \(H/3\) 次幂模 \(p\) 非平凡，后一事实可平方检查。代入 (A) 即证惰性 \(p\) 的完整赋值落在正确符号。若两个符号 gcd 有公共素因子 \(q\)，则 \(5^H\) 模此奇素数同时等于 \(1,-1\)，矛盾。

## 6. 严格 (10c) 的逻辑与端点

### 6.1 集合与准入

**PROVED · VERIFIED（定义核对）。** R04 §7.2 的 \(\mathcal E_k\) 是 R04 §2 的 \((*)\) 窗口内，经 §2.1 原六行依次删除之后的**实际素数**。未在其上额外执行 R04 的新条件 (1)。固定 \(X=10^7,\ K,J,\lambda\) 如 §1，引入 \(h_3=\operatorname{ord}_p9,h_5=\operatorname{ord}_p25\)。primitive 指 \(p\mid G_k/G_{k-1}\)，\(G_k=\gcd(9^{3^k}-1,25^{3^k}-1)\)。这里取两阶同为 \(H\) 的截面，因而 primitive 自动成立。若两阶不等，冻结定义置 \(r_p=0\)；若两阶相等，\(r_p=\min(k,v_3(d_p^2+2))\)。本卡只处理 \(1\le r_p=s<k\)。

为明确“其余准入”包括哪些测试，沿用 R04 §2 的记号。令 \(j(n)=\lfloor\log_2 n\rfloor,\ j=j(H),\ i=j(\min(h_3,h_5)),\ g(n)=1+\lfloor j(n)/2\rfloor\)；
\(L_j=1+\lceil\log_2(j+1)\rceil,\ T_j=\lambda(j+1)L_j^2,\ y_j=\max(3,\lfloor\sqrt{j+1}\rfloor)\)，
\[
 P_j=\prod_{3\le r\le y_j,\ r\ {\rm prime}}\left(1+\left\lfloor(T_j-1)/j(r)\right\rfloor\right),\qquad
 W_j=\frac{2^j}{\lambda(j+1)^2P_j}.
\]
\(R_y(m)=\prod_{r>y}r^{v_r(m)}\)（素数 \(r\)），\(U_j\) 是 \(32\lambda L_j^2 U_j^3\le2^j\) 的最大非负整数解。写 \((p-1)/2=d_0\,3^\alpha5^\beta,\ (d_0,30)=1\)，\(w_{d_0}=\min\{w\ge1:3^{2w}\ge(2d_0)^3\}\)（整数 \(w\)）。取 \(f(1)=1,\ f(n)=2^{j(n)}j(n)(j(n)+1)\) 对 \(n>1\)，\(\eta(1)=2,\ \eta(n)=f(n)\) 对 \(n>1\)，\(n_X=\max(\lambda,9)\)。\(\rho(p)\) 为 \(9^x25^y=1\bmod p\) 的非零整数关系的最小无穷范数。

除 \(p>X\)、惰性、primitive、\(\min(h_3,h_5)\ge2^J\) 外，须有
\[
 \alpha+\beta\le n_Xw_{d_0}f(d_0),\quad
 \begin{cases}m^8>H,&K=1,\\m>K,&K\ne1,\end{cases}
\]
\[
 mT_j>Hg(m),\quad H j(p)<\min(h_3,h_5)T_i,\quad R_{y_j}(m)>W_j,\quad \rho(p)>U_j .
\]
在 \(m>1\) 的本截面，\(Q=P^+(m),\ a=m/Q,\ J(a)=2304(a/\varphi(a))^2+160\)，并须满足 \(\eta(a)J(a)QT_j>Hg(Q)^2\)。参数 \(J\) 与函数 \(J(a)\) 分属不同定义。

留在 \(\mathcal E_k\) 还须避开 R04 §2.1 全部六行。第 1 行是指定生成形状／高重数规则（含 \(m=1\)）；第 2 行是指定单素数形状或 \(k\)-full 规则；第 3 行是下述 (10c)；第 4 行只自 \(2^{26}\) 起采用主选参数；第 5 行的 (10)、(10a)、(10b) 各自从原文起点生效；第 6 行是阶比和两个短方向测试 (10d)、(10e)、(10f)。此处对这五行的谓词及各自起点均以附件 R04 §2.1 的完整原定义为准。第 4 行起点之前可选的 (13) 没有启用。四角恒等式本身没有这些筛选参数；在 (10c) 后的剩余集合中计素数时它们全部有效。

**冻结集合的逐行谓词。** 为便于独立使用，这里附上 R04 §2.1 的定义原文。该段中的 \(D\) 是第 4 行的筛参数，\(E_k\) 是重数阈值，均与本报告的 gcd 分量另行记号。

> 为便于单独使用本报告，以下只列集合。写 $s_n=1+\log n,\ t_n=1+\log s_n,\ w(n)=1/(n s_n t_n^2)$，$E_k=\lceil2000s_k t_k^2\rceil$。记 $b_{30}(u)$ 为从 $u$ 去尽 2、3、5 的结果，$R(Y,D)=\prod_{q\mid m,\ q>Y,\ b_{30}(q-1)>D}q$ 只取不同素数。以下任何一行命中即在原处取走；同一行内按书写顺序取走。
>
> 1. 每个 $q\mid m$ 形如 $1+2\cdot3^a$（$a\ge0$），或 $v_q(m)\ge\min(12k,E_k)$。空积情形包括 $m=1$。
> 2. $m$ 本身是 $1+2\cdot3^a5^b$ 形的素数（$a,b\ge0$），或每个 $q\mid m$ 均有 $v_q(m)\ge k$。
> 3. 对 $m>1$，$J(a)Q/(1+\log Q)^2\le H w(k)w(a)/100$，此处 $a=m/Q$。
> 4. 只在 $k\ge2^{26}$，取 $Y=(k/8)^2,\ D=\max(\sqrt k,2^{-40}Y)$，且 $m\le H^{3/2},\ R(Y,D)\le\sqrt H$ 同时成立。
> 5. 依次取以下三项，各只在自己的起点以上生效。第一项 $R(k,\sqrt k)\le\sqrt H$，起点为 $\lceil\max(2^{32},2^8,\exp(2\log2/\zeta_1),(22/\zeta_1)^8)\rceil$，$\zeta_1=((\log3)/2-1/4)/4$。第二项 $R(k,k/[(\log k)^2(\log\log k)^7])\le\sqrt H$，起点为 $\lceil\exp(\max(2^{16},\exp(2000/\zeta_2),(100/\zeta_2)^4))\rceil$，$\zeta_2=(\log3)/8$。第三项 $\prod_{q\mid m,\ v_q(m)<k}q\le\sqrt H$，起点为 $\lceil\exp(\max(16,16/\zeta_2))\rceil$。
> 6. $H/\min(h_3,h_5)\ge243s_k t_k^2$；或有非零 $(a,b)$ 的半径 $R=\max(|a|,|b|)\le1$ 满足 $\operatorname{ord}_p(9^a25^b)\le H/(2048s_kt_k^2)$；或有非零 $(a,b)$ 满足 $\operatorname{ord}_p(9^a25^b)\le H/(2500s_kt_k^2 R^3s_Rt_R^2)$。

### 6.2 可用于全部因子的特征与余类

**PROVED · VERIFIED。** 取指定 \(\kappa\) 和经认证的整数 \(D\mid D(-3,\kappa5)\)。对其任一素因子 \(q\)，两原生阶给出 \(q=1+2Hc_q\)，且 \(5^H=\kappa\bmod q\)。§5 的字符恒等式现给 \(\chi_5(q)=\kappa^{c_q}\)，此处 \(c_q\) 可为偶数。任一正因子 \(d'\)（含 1）均为 \(1+2Hc\)，\(\chi_5(d')=\kappa^c\)。确实，两因子的指标在乘积处合成为 \(c_1+c_2+2Hc_1c_2\)，奇偶性相加；模 5 的字符乘法性可由四个单位 \(1,2,2^2,2^3\) 检查。逐因子相乘包括重复因子。

令 \(u=Hc\bmod10\)。由于 \(H\) 奇，\(u\equiv c\bmod2\)。只需对 \(u=0,\ldots,9\) 解 \(\chi_5(1+2u)=\kappa^u\)，结果为

| \(\kappa\) | 所有因子的 \(u\in R_\kappa\) | 惰性 \(p\) 对应的 \(HaQ\bmod10\) |
|---|---|---|
| \(+1\) | \(0,4,5,9\) | \(5,9\) |
| \(-1\) | \(0,1,3,4\) | \(1,3\) |

最后一列使用 \(p=1+2HaQ\equiv3\bmod4\)，故 \(aQ=m\) 奇。这也是 \(Q\ge3\) 和 \(a\) 为正奇数的来源。\(Q\) 在 \(m=aQ\) 中只被取走一次；\(Q\mid a\) 完全允许。

### 6.3 真因子上界、正符号细化及严格端点

**PROVED · VERIFIED。** 对 \(p\mid D,\ p<D\) 令 \(D/p=1+2Hc\)。由于 \(D/p>1\)，有 \(c\ge1\)。令 \(M=(D-1)/(2H)\)。展开乘积得到
\[
 M=c+aQ(1+2Hc),\qquad c\equiv M-a\bmod 2a.
\]
即使 \(p^2\mid D\)，\(D/p\) 也是上表适用的正因子。令 \(c_0=1+((M-a-1)\bmod2a)\)（非负余数）。在 \(c_0+2aj,\ j=0,1,2,3,4\) 中取使 \(Hc\bmod10\in R_\kappa\) 的首个值 \(\delta\)。因 \(5(2aH)=0\bmod10\)，此处覆盖一个完整周期；若没有合格值则无这样的 \(p\)。否则 \(c\ge\delta\)，而
\[
 \frac{M-\delta}{a(1+2H\delta)}-\frac{M-c}{a(1+2Hc)}
 =\frac{(c-\delta)D}{a(1+2H\delta)(1+2Hc)}\ge0 .
\]
所以 \(Q\le B=\lfloor(M-\delta)/(a(1+2H\delta))\rfloor\)，即原式 (8)。此取整允许没有合格整数解；在 \(\delta\) 处右边未必整除。\(D=1\) 时为空。若 \(p=D\) 则 \(c=0\)，须独立检查 \(D\) 的素性、惰性、原生条件、\(m=M>1\)、真实最大素因子及窗口、删除条件。合数 \(D\) 的 \(M\) 只属于整个乘积。另有 \(Q\ge1+\lfloor(X-1)/(2Ha)\rfloor\)；若 \(a>1\)，亦有 \(Q\ge P^+(a)\)。

在正符号且 \(5\nmid a,\ Q\ne5\) 时，\(\chi_5(p)=+1,\ p\not\equiv1\bmod5\) 强迫 \(p\equiv-1\bmod5\)。由 \(D/p\equiv-D\bmod5\) 得 \(c\equiv-M-H^{-1}\bmod5\)。与原模 \(2a\) 的条件合并，在上述五项中恰有一个 \(\delta'\)，代入同一取整式得 \(B'\)。一般上界为 \(\min(B,\max(5,B'))\)。若此处的 \(a\) 不是 \(3^t\ (t\ge0)\)，它为奇数且与 5 互素，必有素因子至少 7，因此 \(Q\ne5\)，可直接用 \(B'\)。当 \(5\mid a\) 时不能对 \(2a\) 模 5 取逆；当 \(Q=5\) 时不能把 \(p\) 的模 5 类换成 \(-1\)。

冻结第 3 行命中时取走的谓词是
\[
 \frac{J(a)Q}{(1+\ln Q)^2}\ \le\ \frac{H w(k)w(a)}{100},\qquad
 w(u)=\frac1{u(1+\ln u)[1+\ln(1+\ln u)]^2},\quad\varphi(1)=1.
\]
所以其余集的关系是严格 \(>\)（R05 (7)）。若 \(B<3\) 则无候选；否则，令 \(f_0(x)=x/(1+\ln x)^2\)。有
\(f_0'(x)=(\ln x-1)/(1+\ln x)^3>0\) 对 \(x\ge3\) 成立，因为 \(e=\sum_{n\ge0}1/n!<3\)（从 \(n=2\) 起以 \(2^{1-n}\) 控制且 \(n\ge3\) 时严格）。因此
\[
 J(a) f_0(B)\le H w(k)w(a)/100
 \quad\Longrightarrow\quad
 \text{所有上述真素因子均被 (10c) 排除。}
\]
等号也排除；上界大于门槛只留下可能性。使用程序时 \(\varphi(a)\) 必须准确。原稿对数区间相交时返回待定，此精度下没有证书；它没有假定提高精度必能识别精确等号。

**PROVED · VERIFIED（计数口径）。** 对固定 \(k,s\)，
\[
 \sum_{p\in\mathcal E_k,\ r_p=s}\log_3p
 =
 \sum_{\epsilon=\pm1}\sum_{\kappa=\pm1}\sum_{i=1}^2
 \sum_{\substack{p\in\mathcal E_k\\p\mid E_i(-3,\kappa5)}}\log_3p .
\]
两边均数不同素数。左到右用 \(1+\epsilon d_p=0\bmod3\) 的唯一取向、唯一非零误差位及唯一惰性符号。右到左用 (A) 与标签，确保恰在深度 \(s\)。入选仅靠右边的显式 \(\mathcal E_k\) 条件。将整数的对数（连重数）、所有符号因子或仅具备同一余类的模型整数直接代入右边，都会改变量词。

## 7. 算法、依赖与命题逐项审定

| 原稿步骤 | 标签 | 审定 | 核验依据 |
|---|---|---|---|
| §§2、3.1 构造继续根与误差标签 | PROVED | VERIFIED | §2 的 norm 与三个不同的误差类 |
| §3.2 标量二次式、相邻商 | PROVED | VERIFIED | (B) 给出单位判别式，逐素数计赋值 |
| §3.3 原生四角商与 (5) | PROVED | VERIFIED | §3 的四行赋值表及两个父格生成元 |
| §§3.3–4 signed gcd、重数与惰性符号 | PROVED | VERIFIED | (C)、(D)、(E) 及两次符号选择 |
| §5 严格 (10c)、(8) 和带 \(Q=5\) 例外的细化 | PROVED | VERIFIED | §6 展开正因子的指标，再作单调比较 |
| §6.1 标量及短格求值 | PROVED | VERIFIED | 下述高度与运算界 |
| §6.2 有理包络 | PROVED | VERIFIED | 下述余项与舍入方向 |
| §7 的逐项输出 | FINITE COMPUTATION | VERIFIED | §8、附录程序，保留各自的输入域 |
| §8 所指出的真实深度平均 | UNRESOLVED | VERIFIED（状态） | 等式只分组；没有有效常数、起点和相应桥段费用 |

**PROVED · VERIFIED（求值与短格公式）。** 原式 (9) 令 \(L(A/B)=|A-B|,\ P(A/B)=A^2+AB+B^2\)，采用既约的带符号分子、正分母。对 \(\theta=\pm1\)，令 \(W=L(U)L(V)/4\)。若 \(q>5\) 同时整除两个线性项，\(UV^\theta=1\bmod q\)，此时 \(P(UV^\theta)=3\) 乘一个单位模 \(q\)。若只整除一项，则 \(q^e\mid W\) 强迫该项独自容纳全部 \(q^e\)；\(q^e\mid P(UV^\theta)\) 随即要求另一项为本原三次根（取逆无影响）。反向亦然。格坐标 \(A,B,-2B\) 均非零并且 \(3,5\) 为不同素数，故两半差为非零整数、与 \(15\) 互素；混合输入的分子分母为奇数，故 \(P\) 为奇数。由轴条件，\(\gcd(W,P(UV^\theta))=D(b,c)\)，并有 \(E_1=\gcd(D,L(U)/2),\ E_2=D/E_1\)。

原稿对标量求值的 \(20k+4\) 次乘法计数有明确口径。给定小整数指数，普通二进制乘幂每次至多 \(4k\) 次，因 \(H<2^{2k}\)。五次幂分别计算 \(b^{H/3},x,y,x^r,x^{d_1}\)，其余为两个多项式共四次乘法，另计两次 gcd、一次整除。标签递推与小整数求逆单列。标量整数 \(F\le3|b|^{2H/3}\)，故 \(2+\lceil8H/3\rceil\) bits 足够。

短格版本令 \(X+Yt=g,\ R^2=X^2+2Y^2=3^{2k-2-s}\)，\(\gamma=\log_3 5<3/2\)。带符号的 \(3^i5^j\) 的 height（分子绝对值与分母较大者的 \(\log_3\)）是 \(\max(|i|,\gamma|j|,|i+\gamma j|)\)。两半差各至多为对应 height 的反对数。对 \((X,Y),(-2Y,X)\) 按 \(XY\) 的符号相加，得到 \(\log_3 W\) 至多是两式 \((1+\gamma)|X|+2|Y|\)、\(\gamma|X|+(2+\gamma)|Y|\) 的较大者。这里同号时和为 \(|X|+\gamma|Y|+\max(2|Y|,\gamma|X|)\)；异号时为 \(\max(|X|,\gamma|Y|)+2|Y|+\gamma|X|\)。对 \(u|X|+v|Y|\) 应用平方界 \((u^2+v^2/2)R^2\)，两系数分别小于 \(66/8,67/8\)。所以 \(\log_3W\le\sqrt{67/8}\,R<3^{k-s/2}\)，原生底数的界加倍。四个原坐标及两个混合坐标的绝对值均不超过 \(\sqrt3 R\le3^{k-1}\)（混合第二坐标至多 \(\sqrt{3/2}R\)）。至多六次整数或模幂；各线性项构造及混合二次值共至多十次额外乘法，得到原稿的 \(24k+10\) 口径。这些是整数操作次数，不是固定字长的 bit complexity。

**PROVED · VERIFIED（严格比较的舍入）。** 令 \(Z(u)=(1+\ln u)[1+\ln(1+\ln u)]^2\)。比较量为 \(100J(a)BkaZ(k)Z(a)\) 与 \(H(1+\ln B)^2\)。原码将输入除以 \(2^j\) 缩放进 \([1,2)\)，对 \(t\in[1,2]\) 用 \(v=(t-1)/(t+1)\)。由 \(2\int_0^v dz/(1-z^2)\) 减去前 \(n\) 项，余项介于 0 和 \(2v^{2n+1}/[(2n+1)(1-v^2)]\) 之间。上端对被积函数中 \(1/(1-z^2)\) 取 \(1/(1-v^2)\) 即得。各乘数非负，外层对数单调，dyadic 上下端向外舍入，\(j\ln2\) 的误差也计入。用左上界比较右下界作排除，方向正确。§8 另以指数函数的 Taylor 包络检验四个点，使用不同的数值实现。

## 8. 证据分层与独立小对照

**FINITE COMPUTATION · VERIFIED（作者程序重放）。** 从 R05 报告 §9 的唯一 Python 代码块逐字节提取，SHA-256 为 \(\texttt{60cdb23790bd6691e62f203371975eef7f3ec600f07e8d13344b321816be93d7}\)，与作者登记值相同。使用 CPython 3.12.16、隔离模式、禁用 site、附带 fibrekit，退出码 0，末行 PASS。下表中的“每分支”计数不能作为新增原生素数的数量。

| 对象 | 确切范围 | 结果与解释 |
|---|---|---|
| 三进制提升 | \(1\le s\le128\)，每深度两取向、每取向三提升 | 256 个分支、768 个提升；根与两个误差位及多项式两系数通过 |
| 形式群 \(C_{540}\) | 全部 \(540^2\) 个有序底数对，在两个符号下分支检查 \(k=3,\ s=1,2\) | 每个 \(\kappa\) 的四格计数 \(108,108,36,36\) |
| 模 \(19^2\) 的任意单位 | 两个 \(\epsilon\) 各枚举 \(342^2=116964\) 对，比较四角与标量 | 对 \(D=1,19,361\) 各得 \(112632,4320,12\) 对 |
| 定点 prime-power 与 CRT | 模 \(19^e,\ e=1,2,3\)，以及两组模 \(19^3\cdot37^2\) 的形式输入 | 含两个 \(\theta\) 的 144 次比较有 48 次命中；两组 \((D,E_1,E_2)\) 为 \((494209,361,1369),(361,361,1)\) |
| 短格公式 | 模 49、169，任意两单位，各取两种 \(\theta\) | 各 \(\theta\) 的 1764、24336 对均各有四对命中；另重放 \((k,s,\epsilon,\kappa)=(2,1,+1,-1)\) 的半差例 |
| cofactor 与严格比较 | 纯整数 4000 组、正字符细化 640 组、模 5 分类 64 组、模 10 周期 100 组，以及四个固定比较端点 | 全通过；\(k=16,a=1,B=3\) 在 2-bit 精度保留 overlap |
| 已点名原生底数 | 仅下表两行，30 与 58 个有序格；每格两 \(\kappa\)、两 \(\theta\) | 88 格、352 次带符号比较，全与原四角投影一致 |

**PROVED · VERIFIED（对枚举计数的解析核对）。** 在 \(C_{540}\) 内，阶 27 的生成元有 \(\varphi(27)=18\) 个。每个取向在 \(s=1\) 有 \(2\cdot(27/9)=6\) 个允许的模 27 指数，在 \(s=2\) 有 \(2\cdot(27/27)=2\) 个，故相应计数为 \(108,36\)。模 19 时，对每取向可先选 6 个阶 9 的第一底数，再选两个误差指数，得到 12 对。这里 \(4\bmod19\) 阶为 9，给出了 9 个九次根，取模 9 可逆的 6 个指数即得全部生成元。每对模 19 数据在模 361 有 \(19^2\) 个提升。方程 \(v^9=1\) 在每个单位根剩余类中恰有一个模 361 提升，因为 \((v+19t)^9\equiv v^9+19t(9v^8)\bmod361\)，括号内系数可逆。两底各选此唯一提升，原相对指数自动保持，正好 12 对保留 \(19^2\)；恰只保留 19 的有 \(12(19^2-1)=4320\) 对，余下 \(342^2-12\cdot19^2=112632\) 对。这些频数的分母是任意有序单位底数对。它们对固定的整数底数 \(9,25\) 没有频率推论。

**FINITE COMPUTATION · VERIFIED（原生控制）。** “命中”在下表专指模给定 \(p\) 的格点投影。

| \(p\) | \(k\) | 重建的 \(d_p\) | \((s,\epsilon,\kappa)\) | \(r,d_1,d_2\bmod N\) | \(d_p\bmod N\) | \(m\) |
|---:|---:|---:|---|---|---:|---:|
| 86,093,443 | 16 | 24,212,572 | \((1,-1,-1)\) | \(4,1,7\) | 7 | 1 |
| 411,782,264,189,299 | 30 | 84,686,327,651,192 | \((2,+1,+1)\) | \(5,14,23\) | 23 | 1 |

独立程序在两行另从低到高重建全部 16、30 个 trits。若已知 \(d_0\bmod3^j\)，计算 \((25\,9^{-d_0})^{H/3^{j+1}}\)，与 \(1,9^{H/3},9^{2H/3}\) 对照即给下一位。两数都满足 \(9^H=1\bmod p,\ \gcd(9^{H/3}-1,p)=1,\ (H+1)^2>p\)。每个素因子都至少为 \(H+1\)，故最后一个不等式认证了素性；fibrekit 的 inertness 和有序 periods 与之相符。两行只观察到误差位 2，均在原第一行删除；数据没有给出完整大 \(D\) 的因数分解，也没有观察到真实余集中通过 (7) 的素数。

**FINITE COMPUTATION · VERIFIED（另写的反例测试）。** 附录程序独立构造 \(I_{u,v}\) 的两个基向量，逐 trit 生成 \(r,d_1,d_2\)，并从原整数定义或模群运算计算下列定点对照。原生输入限于上述两行与 dossier 已给的两个小 torus。

原稿已有的单个小格 \((k,s,\epsilon)=(2,1,+1)\) 还可作一次无需指定模数的原生整值检查。独立程序在 \((1,0),(2,0),(1,1),(2,1)\) 分别用原始有理数的两基向量计算，四个 raw gcd 均为 56，去尽 \(2,3,5\) 后均为 7，故四角商为 1。标量两输入为 \(532171,3488261251\)，其 gcd 也为 1。这里实际覆盖了旧赋值四角相消的情形。

1. **三个素数幂层级。** 对固定 \((q,k)=(19,2),(163,3)\)，工作模数为 \(q^3\)。取已验证的阶 \(H\) 的 \(t\)，用 \(b=t(1+q^{l_b}),\ c=t^d(1+q^{l_c})\)，令 \(d=0,\ldots,H-1\)，\((l_b,l_c)\) 依次取 \((1,3),(2,3),(3,1),(3,2),(2,2),(3,3)\)。检查每个 \(1\le s<k\)、两个 \(\epsilon\) 和两底各自的两种符号。共 \(432+2592=3024\) 次。逐项比较平方底数的四角商、两个 cyclotomic 条件、标量及标签。对命中的指数，预期截断值为 \(q^{\min(l_b,l_c)}\)，因为 \(q\nmid H\) 时 \((1+q^l)^H-1\) 在未截断处有赋值 \(l\)；其余给 1。实际完全相符。每个误差位上，保留 \(q,q^2,q^3\) 的次数分别为 \(4,6,2\)（19）与 \(16,24,8\)（163）。
2. **符号反向必须带两个守卫条件。** 固定 \(k=2,s=1,\epsilon=-1\)，在模 19 取形式底数 \((-4,4)\) 或 \((4,-4)\)。平方底数的四角商投影在两例均为 19，两个 cyclotomic 投影分别是 \((1,19)\)、\((19,1)\)，带符号的 \(D\) 投影两例都为 1。这两个小例逐个击破“省掉任意一个共同因子仍可逆向取平方根”的读法。原稿两项都保留。
3. **整分量上相同的只有所声称的截短指数。** 固定形式模数 \(163\cdot487=79381,\ H=27,\ \Lambda=3,\ s=1,\epsilon=-1\)。取 \(b=18157,c=32990\)。在两个分量，\(b\) 均为阶 27，\(c\) 的相对指数分别为 1 和 10。四角与标量给 \((D,E_1,E_2)\) 的投影为 \((79381,79381,1)\)，且 \(c^3=b^3\)。检查 \(0\le d<27\) 的全部 27 个值，没有 \(c=b^d\bmod79381\)。这与 §1 所接受的整分量同余完全吻合。
4. **\(p^2\mid D\)、\(Q\mid a\)、\(Q=5\) 与 \(p=D\)。** 只检验整数余类条件。取 \(H=9,a=3,Q=5,\kappa=+1,\ p=271,\ D=p^2=73441\)，则 \(M=4080,\delta=15,\ B=5\)，真实指标 \(c=15\) 达到上界。误用 \(Q\ne5\) 的式子得到 \(\delta'=21,\ B'=3\)，漏掉 5。改取同一形状的 \(D=p\)，则正确 \(c=0\)，误用真因子分支却给 \(B=0\)。另取 \(a=Q=3,\kappa=-1,\ p=163,\ D=p^2=26569\)，得到 \(M=1476,\delta=9,B=3\)。这明确检验了 \(Q\mid a\) 且 \(p\mid D/p\) 的边界。两组形状都没有被认证为原生带符号分量的正因子。另对 \(H=9,27,\ a=1,3,5,7,9,15,\ \kappa=\pm1,\ 1\le M\le10a\) 共 1600 个纯整数输入，用三个周期的直接取最大值核验五步公式。
5. **有理端点。** 独立程序用 \(e^x\) 的正 Taylor 和及几何尾界认证 \(\ln\) 的区间。对 \(0\le x\le4\)，截至第 28 项的和为下界，余项最多为 \((x^{29}/29!)/(1-x/30)\)。据此二分，再向外舍入。令 \(\mathcal T=100J(a)BkaZ(k)Z(a)/[H(1+\ln B)^2]\)。下表数值均为包含真值的有理闭区间，没有浮点比较。

| \((k,a,B)\) | \(\mathcal T\) 的认证区间 | 结论 |
|---|---|---|
| \((16,1,3)\) | \([1.2752,1.2753]\) | 此上界不能排除 |
| \((17,1,3)\) | \([0.4652,0.4653]\) | 排除 |
| \((20,5,5)\) | \([1.8028,1.8029]\) | 此上界不能排除 |
| \((21,5,5)\) | \([0.6452,0.6453]\) | 排除 |

**FINITE COMPUTATION · VERIFIED（有限 group ring 的系数对照）。** 在 \(G=(\mathbb Z/n)^2\) 中对每个子群 \(L\) 取 \(e(L)=|L|^{-1}\sum_{v\in L}[v]\)。有 \(e(L)e(J)=e(L+J)\)，因为和映射 \(L\times J\to L+J\) 的每个纤维大小相同。对 field character 求值时，\(e(L)\) 正是该字符在 \(L\) 上恒为 1 的指标（若某生成元非平凡，用它平移求和即得 0，特征零即可）。因此四角首次出现的指标可用子格减去两父格再加祖格表示。在标量侧，令 \(L_i=\langle\Lambda(-d_i,1)\rangle\)，误差位 \(i\) 的指标为 \(e(L_i)-e(L_i+\langle(H/3,0)\rangle)\)，第二项扣除第一底数的阶不足 \(H\)。

程序在 \(H=9,27\) 的全部六个有序内部格，分别取 \(n=H,2H\)。第一种取原格；第二种用两倍格向量代表平方，并在等式两侧均加入 \(\langle(H,0),(0,H)\rangle\) 的消去条件，检验两个 signed 守卫条件同时在场时的共同因子。直接生成每个子群并以 \(n^2\) 清掉分母，共比较 \(2(9^2+18^2)+4(27^2+54^2)=15390\) 个整数系数，全相等。此检验不选模素数、不使用离散对数，也不把有限 \(H\) 的结果用于其他 \(k\)。

## 9. dossier 陷阱、来源与状态

**FINITE COMPUTATION · VERIFIED。** 对 \(p=7,c=(0,1),z=0\)，fibrekit 给出三点 \((0,1),(1,0),(2,2)\)，正是全线 \(u=1+2v\bmod3\)。对 \(p=19,c=(0,0),z=2\)，九阶 torus 上的五点为 \((0,0),(2,8),(5,5),(7,2),(8,4)\)。模 3 投影有四点；截面 \(\{0,7,8\}\times\{0,4,2\}\) 各选一个低位代表，有三个命中；固定低位 \((2,2)\) 的 terminal block 有两个命中。这分别核对 P-z0、P-proj。对 (A) 所做的 gcd 投影是 §3 的逐素数赋值截断，和此处的 torus 点集投影是不同运算。

**PROVED · VERIFIED（依赖范围）。** 审查的命题中无纤维目标 \(z_p\)；标量 \(z=x^r\) 是分圆公式的输入。所有论证只分类 actual prime divisors，未改变跨行固定目标，也未选择逐素数拼接的避点。它不需要关于所有目标的统一纤维估计，不推出共同避点，更不使用 single-class converse。原稿没有重开固定测度、ppm、点态平均、joint-Wieferich 或其他关闭路线。全程无外部数学定理依赖；母稿中 (11a) 的所需部分在 §§3–4 从定义重建。dossier 的 Miller–Rabin 实现只作对照，两个实际输入的素性有独立阶证书。没有采信 R04 的预算或沿用它的 referee 状态作为引理。

| 实际核对的冻结来源 | SHA-256 或标识 | 用途 |
|---|---|---|
| R06 assembled prompt | e9fdd2215765557b1482fb2d77e621f511feb2b0c9c95e7ee0f42038daf30781 | TASK、P00、referee 模板 |
| R05 S2 report | 87a138555799f9054cf23f45f05fe2ffc436d39c19997ef220c37fd703386740 | 被审证明与 §9 程序 |
| R05 S2 RESULT CARD | 52312c8f3899efb8ebb98b252ac3e2f5dc5f84f9d8e1f0126c6b84a612467c51 | 被审命题及假设 |
| R04 S2 report | f2306986ae29a45b34ac79c440a33b1d1aa72fc4865461d2028b5381b459b3f6 | §§2、2.1、7、7.2、8 的接口与给定输入 |
| dossier／frontier／fibrekit | d090ae70686b87d27ac9743966231dbce73dea2e06608d4f1e37f216e4933660 ／ 2ef4e864380a3039342a73c1327f6fc4c08488412b6a52c805cfba70634db3b9 ／ ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674 | 状态、定义、数值对照 |

dossier 列出的 ACP handoff 为 4548059e32dbbec29cc6bf597bea3591698a380c，Wave 3 integration 为 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa。此处据附件记录这两个标识。R05 的旧 intake／历史运行时间／未附的 R04 card 和 X06 仅是来源记录，本票未独立核验。未查阅其他 referee、外部网页、D-TAIL 或其他轮槽的额外材料；没有重跑 mixed G6 或扩大原生候选池。

**UNRESOLVED。** R04 §7.2 (12) 要求在随 \(k\) 增长的 \(d_k\) 内对 \(A_{k,j}=3^{j/2-k}\sum_{p\in\mathcal E_k,\ r_p\ge j}\log_3p\) 作带有效 \(K_0,C,\eta\) 的统一估计。§6 的恒等式只按**准确深度**重排真实素数，它没有给出这种累计对数质量节省，亦没有给出相应有限桥段的费用。D-ARITH 维持 PARTIAL，(N) 及 A303656 维持 UNRESOLVED。此票仅代表本次第一位 AI referee，尚无第二票或人类审查结论。

## 10. 运行边界及复核程序

本次审查的会话时钟从 2026-12-08 00:20:42 UTC 至 2026-12-08 00:39:38 UTC 的核验跨度为 18 分 56 秒，未达到请求的 90 分钟。此数是实际时钟跨度；平台没有单独的净数学思考计时。本次小型核验均正常结束，没有观察到强制超时或内存上限。原稿的历史工时、并行回放时长以及交付时间均未叠加计费。

单独运行独立小对照只需 Python 标准库。加上两个原附件可同时核对参考定义并重放原 §9。下面命令假定读者将附件在本地命名为 fibrekit.py 和 R05-report.md。所有测试范围都在代码内固定；运行时请保留 assert。

```bash
python3 -I -S W4-R06-S3-verify.py --fibrekit fibrekit.py --r05 R05-report.md
```

独立程序 SHA-256 为 d48b375e872215cdff6e4466d9717dc4b956ff6adc73581dd0a19d90955d99f0。以下代码与单独交付的 .py 文件字节一致。

```python
#!/usr/bin/env python3
"""Independent small exact controls. Optional inputs: fibrekit file, R05 report."""
import argparse
import hashlib
import re
import runpy
import subprocess
import sys
import tempfile
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c - 2*b*d, a*d + b*c


def ideal(u, v):
    # Multiply ideal generators in the order they occur in R04.
    z = (1, 0)
    for factor in [(1, 1)]*u + [(1, -1)]*v:
        z = multiply(z, factor)
    return z


def corner_data(b, c, m, k, s, sign):
    u, v = (k, k-s) if sign == 1 else (k-s, k)

    def lattice(i, j):
        x, y = ideal(i, j)
        def word(u, v):
            return pow(b, u, m)*pow(c, v, m) % m
        return gcd(m, gcd(word(x, y)-1, word(-2*y, x)-1))

    return tuple(lattice(i, j) for i, j in
                 [(u-1, v-1), (u, v-1), (u-1, v), (u, v)])


def corner(b, c, m, k, s, sign):
    a, p, t, z = corner_data(b, c, m, k, s, sign)
    value, rem = divmod(a*z, p*t)
    assert rem == 0
    return value


def labels(s, sign):
    # Lift one trit at a time, with no use of A_s or B_s.
    root, h = (-sign) % 3, 3
    for level in range(1, s+1):
        digit = {((j*j+2)//h) % 3: j for j in [root, root+h, root+2*h]}
        assert len(digit) == 3 and all((j*j+2) % h == 0 for j in digit.values())
        root, h = digit[0], 3*h
    return digit[0], digit[1], digit[2]


def phi(b, H, m):
    u = pow(b, H//3, m)
    return (u*u+u+1) % m


def scalar(b, c, m, k, s, sign):
    H, n = 3**k, 3**(s+1)
    r, d1, d2 = labels(s, sign)
    F = gcd(m, phi(b, H, m))
    x, y = pow(b, H//n, m), pow(c, H//n, m)
    z = pow(x, r, m)
    D = gcd(F, y*y+y*z+z*z)
    factors = [gcd(F, y-pow(x, d, m)) for d in (d1, d2)]
    assert gcd(*factors) == 1 and factors[0]*factors[1] == D
    # Discriminant certificate for separation of the two roots modulo F.
    delta = pow(x, d1, m)-pow(x, d2, m)
    assert (delta*delta+3*z*z) % F == 0
    return D, *factors


def finite_lifts():
    clipped = Counter()
    comparisons = 0
    depth_pairs = [(1, 3), (2, 3), (3, 1), (3, 2), (2, 2), (3, 3)]
    for q, k in [(19, 2), (163, 3)]:
        m, H = q**3, 3**k
        assert all(q % j for j in range(2, q))
        t = pow(2, q*q*((q-1)//H), m)
        assert pow(t, H, m) == 1 and pow(t, H//3, q) != 1
        for d in range(H):
            for ib, ic in depth_pairs:
                b = t*(1+q**ib) % m
                c = pow(t, d, m)*(1+q**ic) % m
                for s in range(1, k):
                    h = 3**s
                    digit = (d*d+2)//h % 3
                    for sign in (-1, 1):
                        match = ((1+sign*d) % 3 == 0 and
                                 (d*d+2) % h == 0 and digit != 0 and d % 3 != 0)
                        valuation = min(ib, ic) if match else 0
                        wanted = q**valuation
                        src = corner(b*b, c*c, m, k, s, sign)
                        assert src == wanted
                        assert scalar(b*b, c*c, m, k, s, sign)[0] == wanted
                        for sb, sc in [(1,1), (-1,1), (1,-1), (-1,-1)]:
                            D, e1, e2 = scalar(sb*b, sc*c, m, k, s, sign)
                            common = gcd(src, gcd(phi(sb*b, H, m), phi(sc*c, H, m)))
                            assert D == common == (wanted if (sb, sc) == (1, 1) else 1)
                            assert (e1, e2) == (D if digit == 1 else 1,
                                                D if digit == 2 else 1)
                            if D > 1:
                                clipped[q, valuation, digit] += 1
                            comparisons += 1
    print("synthetic signed prime-power comparisons", comparisons)
    print("nontrivial cells by (q, exponent, digit)", sorted(clipped.items()))


def group_ring_controls():
    # Coefficients of averages in Q[(Z/n)^2], scaled by n^2.
    # A product of two subgroup averages is the average of their sum.
    checks = 0
    for k in (2,3):
        H = 3**k
        for signed in (False, True):
            n = 2*H if signed else H
            guards = [(H,0),(0,H)] if signed else []
            def average(gens):
                seen, queue = {(0,0)}, [(0,0)]
                while queue:
                    x,y = queue.pop()
                    for a,b in gens:
                        v = (x+a) % n, (y+b) % n
                        if v not in seen:
                            seen.add(v)
                            queue.append(v)
                coeff, rem = divmod(n*n,len(seen))
                assert rem == 0
                return Counter({v: coeff for v in seen})
            for s in range(1,k):
                scale = 3**(k-s-1)
                for sign in (-1,1):
                    u,v = (k,k-s) if sign == 1 else (k-s,k)
                    lhs = Counter()
                    for i,j,weight in [(u,v,1),(u-1,v,-1),(u,v-1,-1),(u-1,v-1,1)]:
                        A,B = ideal(i,j)
                        z = 2 if signed else 1
                        vec = average(guards+[(z*A,z*B),(-2*z*B,z*A)])
                        for idx,coef in vec.items():
                            lhs[idx] += weight*coef
                    rhs = Counter()
                    for d in labels(s,sign)[1:]:
                        linear = guards+[(-d*scale,scale)]
                        rhs.update(average(linear))
                        rhs.subtract(average(linear+[(H//3,0)]))
                    assert all(lhs[idx] == rhs[idx] for idx in lhs.keys() | rhs.keys())
                    checks += n*n
    assert checks == 15390
    print("group-ring coefficient equalities", checks, "on six oriented cells, two versions")


def raw_named_cell():
    # Full integers for the one tiny native cell already in the supplied report.
    stars = []
    for u,v in [(1,0),(2,0),(1,1),(2,1)]:
        x,y = ideal(u,v)
        def difference(i,j):
            f = Fraction(9)**i * Fraction(25)**j
            return abs(f.numerator-f.denominator)
        raw = gcd(difference(x,y),difference(-2*y,x))
        assert raw == 56
        for q in (2,3,5):
            while raw % q == 0:
                raw //= q
        stars.append(raw)
    r,d1,d2 = labels(1,1)
    F = 9**6+9**3+1
    polynomial = 25**2+25*9**r+9**(2*r)
    assert (r,d1,d2) == (5,8,2)
    assert (stars,F,polynomial,gcd(F,polynomial)) == ([7]*4,532171,3488261251,1)
    assert stars[0]*stars[3] == stars[1]*stars[2]*gcd(F,polynomial)
    print("raw pinned native cell", stars,F,polynomial,gcd(F,polynomial))


def signed_guards():
    # If either scalar guard is removed, squaring can hide a minus sign.
    m, k, s, sign, H = 19, 2, 1, -1, 9
    for b, c in [(-4,4), (4,-4)]:
        old = corner(b*b, c*c, m, k, s, sign)
        guards = tuple(gcd(m, phi(z, H, m)) for z in (b,c))
        assert old == m and sorted(guards) == [1,m]
        assert scalar(b,c,m,k,s,sign)[0] == 1
        print("formal twist", (b,c), "squared-input corner", old, "scalar guards", guards)


def digits_and_tori(path):
    for sign in (-1, 1):
        for s in range(1, 17):
            r, d1, d2 = labels(s, sign)
            n = 3**(s+1)
            a, b = ideal(s, 0)
            aa, bb = ideal(s+1, 0)
            assert (aa + sign*bb*r) % n == 0
            assert (a + sign*b*d1) % n == 0
            assert (a*d2 - 2*sign*b) % n == 0
    if path is None:
        return
    ref = runpy.run_path(str(path))
    zero = set(ref['fibre'](7, (0,1), 0))
    assert zero == {((1+2*v) % 3, v) for v in range(3)}
    points = set(ref['fibre'](19, (0,0), 2))
    low = {(u % 3, v % 3) for u, v in points}
    section = points.intersection((u, v) for u in (0,7,8) for v in (0,4,2))
    counts = Counter((u % 3, v % 3) for u,v in points)
    assert (len(points), len(low), len(section), max(counts.values())) == (5,4,3,2)
    print("fibrekit trap controls", sorted(zero), sorted(points), sorted(counts.items()))
    for p,k,d in [(86093443,16,24212572),(411782264189299,30,84686327651192)]:
        H = 3**k
        assert pow(9,H,p) == 1 and gcd(pow(9,H//3,p)-1,p) == 1
        assert (H+1)**2 > p and ref['is_inert'](p)
        assert ref['periods'](p) == (H,H) and p == 1+2*H
        assert pow(9,d,p) == 25 and 0 <= d < H and d % 3
        # Recover the frozen logarithm afresh, one base-3 digit at a time.
        cube = pow(9,H//3,p)
        trits = {pow(cube,j,p): j for j in range(3)}
        recovered, place = 0,1
        for _ in range(k):
            residual = (25*pow(9,-recovered,p)) % p
            delta = trits[pow(residual,H//(3*place),p)]
            recovered += delta*place
            place *= 3
        assert recovered == d
        result = []
        for s in range(1,k):
            for sign in (-1,1):
                old = corner(9,25,p,k,s,sign)
                assert old == scalar(9,25,p,k,s,sign)[0]
                for kappa in (-1,1):
                    D, e1, e2 = scalar(-3,5*kappa,p,k,s,sign)
                    assert D == gcd(old, gcd(phi(-3,H,p), phi(5*kappa,H,p)))
                    if D > 1:
                        result.append((s,sign,kappa,1 if e1 == p else 2))
        assert result == ([(1,-1,-1,2)] if k == 16 else [(2,1,1,2)])
        print("named p", p, "cells", 2*(k-1), "signed hits", result)


def crt_slope():
    # Both components carry digit 1. Their higher digits are incompatible.
    q, p, H = 163, 487, 27
    for mod in (q,p):
        assert all(mod % n for n in range(2,23) if n*n <= mod)
    t, u = pow(2,6,q), pow(2,18,p)
    for gen, mod in [(t,q),(u,p)]:
        assert pow(gen,H,mod) == 1 and pow(gen,H//3,mod) != 1
    def join(left,right):
        return left + q*((right-left)*pow(q,-1,p) % p)
    b, c, m = join(t,u), join(t,pow(u,10,p)), q*p
    assert corner(b,c,m,3,1,-1) == m
    assert scalar(b,c,m,3,1,-1) == (m,m,1)
    assert pow(c,3,m) == pow(b,3,m)
    assert all(pow(b,d,m) != c for d in range(H))
    print("formal CRT: common scaled digit, no full slope", m,b,c)


@lru_cache(None)
def exp_box(x):
    # For 0 <= x <= 4 the ratio past term 29 is at most x/30.
    assert 0 <= x <= 4
    term = total = Fraction(1)
    for j in range(1,29):
        term *= x/j
        total += term
    return total, total + (term*x/29)/(1-x/30)


@lru_cache(None)
def log_box(value):
    if value == 1:
        return Fraction(0),Fraction(0)
    assert 1 < value < exp_box(Fraction(4))[0]
    # Bracket log(value) through bounds for exp, without a library logarithm.
    lo, hi = Fraction(0),Fraction(4)
    for _ in range(26):
        mid = (lo+hi)/2
        low, high = exp_box(mid)
        if high < value:
            lo = mid
        elif low > value:
            hi = mid
        else:
            break
    return lo,hi


def strict_certificates():
    def Z(value):
        l,h = log_box(Fraction(value))
        return ((1+l)*(1+log_box(1+l)[0])**2,
                (1+h)*(1+log_box(1+h)[1])**2)
    for k,a,B,expected in [(16,1,3,1),(17,1,3,-1),(20,5,5,1),(21,5,5,-1)]:
        phi_a = sum(gcd(a,j) == 1 for j in range(1,a+1))
        scale = 100*(2304*Fraction(a,phi_a)**2+160)*B*k*a / 3**k
        kl, kh = Z(k)
        al, ah = Z(a)
        bl, bh = log_box(Fraction(B))
        low, high = scale*kl*al/(1+bh)**2, scale*kh*ah/(1+bl)**2
        low_int = int(10000*low)
        high_int = -((-10000*high)//1)
        if expected > 0:
            assert low_int > 10000
        else:
            assert high_int < 10000
        print("strict ratio enclosure /10000", k,a,B,low_int,high_int)


def cofactor_edges():
    # Arithmetic shapes only, fixed integers. D is not certified as a divisor
    # of a native component. The toy p's are taken from the frozen packet.
    for a, Q, sg, expected_bound in [(3,5,1,5),(3,3,-1,3)]:
        H = 9
        p = 1+2*H*a*Q
        D = p*p
        M = (D-1)//(2*H)
        assert p in (271,163) and Q == max(q for q in (3,5) if a*Q % q == 0)
        chi = (0,1,-1,-1,1)
        assert chi[p%5] == sg and chi[D%5] == 1
        residue = {i for i in range(10) if chi[(1+2*i)%5] == sg**i}
        c = next(i for i in range(1,10*a+1)
                 if (i-M+a) % (2*a) == 0 and H*i % 10 in residue)
        B = (M-c)//(a*(1+2*H*c))
        assert c == a*Q and B == Q == expected_bound
        print("proper repeated shape", p, D, M, c, B)
        if Q == 5:
            cp = next(i for i in range(1,10*a+1)
                      if (i-M+a) % (2*a) == 0 and (H*(i+M)+1) % 5 == 0)
            Bp = (M-cp)//(a*(1+2*H*cp))
            assert (cp,Bp) == (21,3)
            print("without Q=5 rescue", cp,Bp)
            # Using D=p makes c=0. Misapplying the proper-divisor formula to
            # the whole p would yield a spurious upper bound zero.
            Ms = (p-1)//(2*H)
            cs = next(i for i in range(1,10*a+1)
                      if (i-Ms+a) % (2*a) == 0 and H*i % 10 in residue)
            assert (Ms,cs,(Ms-cs)//(a*(1+2*H*cs))) == (15,6,0)

    for sg in (-1,1):
        allowed = ({0,1,3,4} if sg == -1 else {0,4,5,9})
        for h in (9,27):
            for a in (1,3,5,7,9,15):
                for M in range(1,10*a+1):
                    c0 = 1+(M-a-1) % (2*a)
                    fast = [c0+2*a*j for j in range(5)
                            if h*(c0+2*a*j) % 10 in allowed]
                    direct = [c for c in range(1,30*a+1)
                              if (c-M+a) % (2*a) == 0 and h*c % 10 in allowed]
                    assert bool(fast) == bool(direct)
                    if direct:
                        bound = lambda x: (M-x)//(a*(1+2*h*x))
                        assert min(fast) == min(direct)
                        assert bound(min(fast)) == max(map(bound,direct))


def replay(report, fibrekit):
    content = report.read_bytes()
    blocks = re.findall(rb'^\x60{3}python\n(.*?)^\x60{3}\s*$', content, re.M | re.S)
    assert len(blocks) == 1
    code = blocks[0]
    assert hashlib.sha256(code).hexdigest() == '60cdb23790bd6691e62f203371975eef7f3ec600f07e8d13344b321816be93d7'
    with tempfile.TemporaryDirectory() as folder:
        script = Path(folder)/"r05_frozen.py"
        script.write_bytes(code)
        subprocess.run([sys.executable, "-I", "-S", str(script)] +
                       ([str(fibrekit)] if fibrekit else []), check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fibrekit", type=Path)
    parser.add_argument("--r05", type=Path)
    opts = parser.parse_args()
    finite_lifts()
    group_ring_controls()
    raw_named_cell()
    signed_guards()
    digits_and_tori(opts.fibrekit)
    cofactor_edges()
    crt_slope()
    strict_certificates()
    if opts.r05:
        replay(opts.r05, opts.fibrekit)
    print("INDEPENDENT CHECKS PASS")
```

=== REFEREE CARD ===
Claim ID / target: W4-R05-S2 / D-ARITH（本票 W4-R06-S3，Lane A / A4）
Referee number: 1 of 2
Verdict: ACCEPT
Corrected statement (if any): 无需修正。接受原 RESULT CARD 在 k≥2、1≤s<k、指定取向和底数下的整数等式、逐素数幂重数和惰性符号划分。(8) 在固定 a、已认证的带符号分量或其正因子 D、实际惰性 p∣D 且 p<D 的范围内给 Q=P⁺(m) 的必要上界；进入严格 (10c) 补集及冻结余集仍须通过原判据。
Most dangerous step: 从平方后的原生四角条件反推带符号轴条件。必须对同一个 q^e 同时保留 Cε、Φ_H(−3)、Φ_H(κ5) 的整除，再在 H 次单位根群上逆平方，才能保住全部重数。
Steps marked FALSE or UNJUSTIFIED (list): 无。省略任一 signed cyclotomic 条件、对 Q=5 使用 Q≠5 的细化、将 (8) 用于 p=D，均超出原稿命题。
Numerical tests run (what, result): 原 §9 与 fibrekit 重放 PASS。两个点名原生素数的 88 格、352 次带符号比较一致，均为误差位 2、m=1。模 361 每取向 116964 对中 12 对保留 19²。独立程序的 3024 次形式素数幂比较、15390 项有限 group-ring 系数、两个符号守卫反例、CRT 截短标签、Q=5 与重复因子边界、四个有理端点、两个小 torus 全部通过。
Citations not verified: 数学证明无未核验的外部定理。R05 所记旧 intake、未附 R04 card／X06 的来源和历史工时未独立核验，均未用作前提。
=== END CARD ===
