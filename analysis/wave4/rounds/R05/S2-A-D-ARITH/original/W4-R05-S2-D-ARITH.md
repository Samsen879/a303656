# A303656 · Wave 4 R05 S2 · D-ARITH

## 1. 结果

**PROVED（本槽作者证明，待独立审查）**　固定准确中间深度 \(1\le s<k\) 和一个有序分支。R04 S2 §7 的 first-appearance factor 可以写成**一个分圆多项式的整数值与一个二次式的 gcd**。标量只用第一个底数。二次式只需该分支在模 \(3^{s+1}\) 的一个平方根标签，完全不需要事先知道素因子或它的完整离散对数。在同一个模 \(3^s\) 的根之上，三个提升中有一个继续为根。二次式的两个零点恰好选出另两个提升。这个 gcd 精确分为两个互素整数，分别收集下一位误差为 \(1\) 和 \(2\) 的真实共同素因子，保留所有素数幂。

同一个公式用原生底数 \((9,25)\) 给出整个首次出现整数，用带符号的平方根 \((-3,\kappa5)\) 给出 (10c) 的实际余因子所指定的分量。对后者，给定 \(a=m/P^+(m)\)，式 (8) 可通过至多五次剩余类检查，排除一个已算出分量的全部合格真素因子。它是下述唯一引理在冻结删除规则上的用法。

**UNRESOLVED**　各中间深度同时出现的真实素数有多大对数质量，仍无所需的统一估计。R04 §7.2 式 (12)、D-ARITH 及 A303656 均保持开放。R04 S2 的质量预算在冻结 frontier 中是 Tier A、PENDING 0/2。符号证明从冻结定义出发。两个已点名的素数另在 §7 核验。

## 2. 单个标量 gcd 的首次出现引理

**适用条件**　k≥2、1≤s<k 为整数，ε∈{−1,+1}，(b,c)∈{(9,25),(−3,5),(−3,−5)}。Cε 对 ε=+1 取 C*_(k,k−s)，对 ε=−1 取 C*_(k−s,k)。应用 (10c) 时 X=10^7，K≥0、J≥1、λ≥1 为整数，p>X 为惰性素数，ord_p 9=ord_p 25=H，m=(p−1)/(2H)>1，Q=P⁺(m)，a=m/Q，并保留冻结准入条件及其余五行删除。式 (8) 要求 p∣D 且 p<D，D 为指定带符号分量或其已证正因子。

记
\[
 H=3^k,\qquad N=3^{s+1},\qquad \Lambda=3^{k-s-1},\qquad H=\Lambda N .
\]
在 \(\mathcal O=\mathbb Z[t],\ t^2=-2\) 中令 \((1+t)^j=A_j+B_jt\)。记 \(\pi_\epsilon=1+\epsilon t,\ g=\Lambda\pi_\epsilon^s\)。本报告用 \(C_\epsilon\) 表示 \(\epsilon=+1\) 时的 \(C^*_{k,k-s}\)，或 \(\epsilon=-1\) 时的 \(C^*_{k-s,k}\)。星号剔除 \(2,3,5\) 的全部因子。

定义下列三个标签，均取模 \(N\) 的最小非负代表，除法表示乘逆元。
\[
 r=-\epsilon A_{s+1}/B_{s+1},\qquad
 d_1=-\epsilon A_s/B_s,\qquad d_2=2\epsilon B_s/A_s .               \tag{1}
\]
可取的有序整数底数对只有 \((b,c)=(9,25)\) 或 \((-3,\kappa5)\)，其中 \(\kappa=\pm1\)。记
\[
 F=\Phi_H(b)=b^{2H/3}+b^{H/3}+1,\quad
 x=b^\Lambda,\quad y=c^\Lambda,\quad z=x^r,\quad
 E_i(b,c)=\gcd\big(F,\,|y-x^{d_i}|\big).
\]

**PROVED**　令 \(D(b,c)=\gcd(F,y^2+yz+z^2)\)。则
\[
 \boxed{\begin{aligned}
 D(b,c)&=E_1(b,c)\,E_2(b,c),&\qquad \gcd(E_1,E_2)&=1,\\
 D(9,25)&=C_\epsilon,\\
 D(-3,\kappa5)&=\gcd\big(C_\epsilon,\Phi_H(-3),\Phi_H(\kappa5)\big).
 \end{aligned}}                                                     \tag{2}
\]
对每个素数 \(q\mid E_i\)，两原生底数在同一个 \(\mathbf F_q\) 中均具有准确阶 \(H\)。用 \(25=9^{d_q}\bmod q,\ 0\le d_q<H\) 定义唯一离散对数，则
\[
 d_q\equiv d_i\pmod{3^{s+1}},\qquad
 (d_q^2+2)/3^s\equiv i\pmod3.                                        \tag{3}
\]
冻结深度取 \(r_p=\min(k,v_3(d_p^2+2))\)，两阶不等时另置 \(r_p=0\)。式 (1) 中无下标的 \(r\) 是继续到下一位的根标签。上述分量若大于 \(1\)，还有整个整数上的同余 \(25^\Lambda\equiv(9^\Lambda)^{d_i}\bmod E_i\)。局部阶和整个整数上的同余都包括重复素因子。原生底数 \((9,25)\) 的两个分量收全该格点。带符号的两种 \(\kappa\) 给出互素的 \(D\)，共同收全该格点的每个**惰性**素因子及其重数。这样的 \(p\) 属于唯一的
\[
 \kappa=\chi_5(p)=\chi_5(1+2Hm),\qquad m=(p-1)/(2H),
 \quad (\chi_5(j))_{j=0}^4=(0,1,-1,-1,1),\quad \chi_5(j+5)=\chi_5(j).                      \tag{4}
\]
两种 gcd 都可含非惰性素因子。准确阶、平方根符号以及 \(p>10^7\) 和冻结六行删除都是不同的条件。

## 3. 证明整数等式和误差位

### 3.1 恰好三个提升

**PROVED**　系数从 \((A_0,B_0)=(1,0)\) 依 \((A_{j+1},B_{j+1})=(A_j-2B_j,A_j+B_j)\) 递推。取 norm 得 \(A_j^2+2B_j^2=3^j\)。从 \((1,1)\) 开始，模 \(3\) 的递推把 \((u,u)\) 送到 \((-u,-u)\)，所以 \(A_j\equiv B_j\not\equiv0\bmod3\) 对 \(j\ge1\) 成立。给定取向 \(1+\epsilon d=0\bmod3\)，\(A_j-\epsilon B_jd\) 是 \(3\) 的单位，而
\[
 (A_j+\epsilon B_jd)(A_j-\epsilon B_jd)=3^j-B_j^2(d^2+2).
\]
因此 \(d^2+2=0\bmod3^j\) 在该分支上只有一个解，即 \(-\epsilon A_j/B_j\bmod3^j\)，它也确由 norm 给出。特别地，\(r\) 是这一分支继续到 \(s+1\) 位的解。

又有 \(d_2-d_1=\epsilon3^s/(A_sB_s)\bmod N\)，并且
\[
 d_1^2+2\equiv 3^s/B_s^2\equiv3^s,\qquad
 d_2^2+2\equiv 2\cdot3^s/A_s^2\equiv2\cdot3^s\pmod N .
\]
故 \(r,d_1,d_2\) 同模 \(3^s\)，在模 \(N\) 下互异，正好是全部三个提升。这同时证明 \((d^2+2)/3^s\bmod3\) 在选定标签上只依赖 \(d\bmod N\)。由于 \(s<k\)，可用模 \(H\) 的任何整数代表。

### 3.2 在标量模数中分解

**PROVED**　\(F\) 与 \(30\) 互素。\(b\) 为奇数且被 \(3\) 整除，分别排除 \(2,3\)。若 \(5\mid F\) 则 \(b^H=1\bmod5\)，与 \(9\bmod5\) 的阶 \(2\)、\(-3\bmod5\) 的阶 \(4\) 矛盾。对任意 \(q^e\mid F\)，\(q\) 为素数，\(e\ge1\)，由 \(b^H-1=(b^{H/3}-1)F\) 有 \(b^H=1\bmod q^e\) 且 \(b^{H/3}\ne1\bmod q\)，因为后种等式会给 \(F\equiv3\bmod q\)。于是 \(b\) 模 \(q\) 及模 \(q^e\) 的准确阶均为 \(H\)。\(x\) 的准确阶是 \(N\)。

在模 \(F\) 下置 \(\omega=b^{H/3}=x^{N/3}\)。有 \(1+\omega+\omega^2=0,\ \omega^3=1\)。§3.1 给出无序对 \(\{x^{d_1},x^{d_2}\}=\{z\omega,z\omega^2\}\bmod F\)。从而
\[
 y^2+yz+z^2\equiv(y-x^{d_1})(y-x^{d_2})\pmod F.
\]
对每个 \(q\mid F\)，右边的两个根在 \(\mathbf F_q\) 中不同，因为 \(\omega\) 的阶是 \(3\)。任何 \(q\mid F\) 只能整除至多一个线性项。因此即使 \(q^2\mid F\)，也无跨项累积赋值的情形。这就给出了 (2) 的第一行。进一步，若 \(q^e\mid E_i\)，则 \(y=x^{d_i}\bmod q^e\)。\(d_i\) 是 \(3\) 的单位，故 \(y\) 与 \(x\) 同阶 \(N\)，\(c^H=1\)，而 \(c^{H/3}\) 在模 \(q\) 下非平凡，故 \(q^e\mid\Phi_H(c)\)。这个第二底数条件是单个 gcd 的结论。

这个 gcd 也有一个相邻深度的读法。只对 \(j=s,s+1\)，取 \(r_j=-\epsilon A_j/B_j\bmod3^j\) 的最小非负代表，置 \(\mathcal G_j=\gcd(F,|c^{3^{k-j}}-b^{3^{k-j}r_j}|)\)。因 \(r_{s+1}=r\equiv r_s\bmod3^s\)，模 \(F\) 的 \(y^3-z^3\) 是 \(\mathcal G_s\) 的第二个输入，而 \(y-z\) 是 \(\mathcal G_{s+1}\) 的第二个输入。对 \(q\mid F\)，当 \(y=z\bmod q\) 时，二次因子等于 \(3z^2\ne0\bmod q\)。故 \(\mathcal G_s=\mathcal G_{s+1}D(b,c)\) 是带足重数的准确乘积。直接取二次因子的 gcd 就得到从 \(s\) 到 \(s+1\) 离开该根分支的部分。

### 3.3 和 R04 四角定义逐素数幂对接

**PROVED**　给非零有理数 \(R=A/B\) 取带符号的既约分子及正分母，记 \(L(R)=|A-B|,\ P(R)=A^2+AB+B^2\)。原生格字符为 \(\chi(a+bt)=9^a25^b\)。R04 的 \(D^*_{u,v}\) 是在 \(I_{u,v}=\pi_+^u\pi_-^v\mathcal O\) 的两个基向量上取 \(L(\chi)\) 的 gcd，再剔除 \(2,3,5\)。首次出现整数为
\[
 C^*_{u,v}=D^*_{u,v}D^*_{u-1,v-1}/(D^*_{u-1,v}D^*_{u,v-1}).
\]
本次 \(u,v\ge1\)。因为 \(\pi_+\pi_-=3\)，在所取有序坐标上有 \(\pi_+^{u-1}\pi_-^{v-1}=\Lambda\pi_\epsilon^s=g\)。祖格是 \(g\mathcal O\)，两个父格是 \(g(1\pm t)\mathcal O\)，子格是 \(3g\mathcal O\)。以下仅需 \(q>5\)，所有分母模 \(q^e\) 可逆。一个格的 gcd 被 \(q^e\) 整除，等价于 \(\chi\) 在该格处处为 \(1\bmod q^e\)。父格 \(I\) 与子格 \(I'\) 满足 \(3I\subset I'\subset I\)。若 \(\chi\) 在 \(I\) 上恒为 \(1\bmod q\)，则对每个基值 \(T\)，\(T^2+T+1\equiv3\bmod q\)，故 \(v_q(T^3-1)=v_q(T-1)\)。两格最小赋值一致。祖格到父格也相同。两个父格之和是祖格，因为 \((1+t,1-t)\) 含 \(2,3\)，故含 \(1\)。

于是只有子格已消去、两个父格模 \(q\) 均未消去时，四角商才保留子格的正赋值。写 \(X=\chi(g),Y=\chi(tg)\)。子格要求 \(X^3=Y^3=1\bmod q^e\)。两个父格的基值分别为 \((XY,X^{-2}Y)\)、\((X/Y,X^2Y)\)。在模 \(q\) 的域中两个非平凡三次根互逆。若一个三次根模 \(q\) 为 \(1\)，则由同一分解 \(T^3-1=(T-1)(T^2+T+1)\) 它模 \(q^e\) 也为 \(1\)。由此
\[
 q^e\mid C_\epsilon\iff
 \text{在模 }q^e\text{ 下， } X,Y \text{ 中一个为 }1\text{，另一个为三次根且模 }q\text{ 非平凡。}       \tag{5}
\]

这也说明怎样对给定模数做四角对照。若 \((M_0,30)=1\)，先将四个格的整数分别与 \(M_0\) 取 gcd，再作四角商，结果恰为 \(\gcd(M_0,C_\epsilon)\)。逐素数看，已出现的赋值平台在四角的相等关系经过 \(v\mapsto\min(v,v_q(M_0))\) 后仍相等，首次出现时仅子格一项被截断。这里从格到四角只用了模数上的底数可逆，故可在 §7 的指定抽象单位上独立对照这个步骤。

现在取 §2 的任一对底数，令
\[
 U=x^{A_s}y^{\epsilon B_s},\quad V=x^{-2\epsilon B_s}y^{A_s},\qquad
 x^{3^s}=U^{A_s}V^{-\epsilon B_s},\quad
 y^{3^s}=U^{2\epsilon B_s}V^{A_s}.                                  \tag{6}
\]
最后两式由 norm 直接乘出。若 \(q^e\mid E_1\)，代入 \(y=x^{d_1}\)，则 \(U=1\)，\(V=x^{-\epsilon3^s/B_s}\) 是非平凡三次根。若 \(q^e\mid E_2\)，则 \(V=1\)，\(U=x^{3^s/A_s}\) 是非平凡三次根，指数均按模 \(N\) 计算。反过来，若 \(U,V\) 满足上述二者之一，(6) 使 \(x^{3^s},y^{3^s}\) 模 \(q^e\) 都是三次根且模 \(q\) 非平凡，因而 \(b,c\) 在两种模数上都具有准确阶 \(H\)，特别有 \(q^e\mid F\)。在 \(U=1\) 或 \(V=1\) 这一式中分别对指数 \(\epsilon B_s\) 或 \(A_s\) 取模 \(N\) 逆元，便得 \(y=x^{d_i}\bmod q^e\)。逆指数只在已经证得的 \(N\) 次单位根群中使用。

原生底数有 \((U,V)=(X,Y)\)，故 (5) 即 (2) 第二行。带符号底数有 \((U^2,V^2)=(X,Y)\)，所以带符号条件推出原生条件以及两个标量 \(\Phi_H\) 的整除。反过来，若 \(q^e\mid C_\epsilon,\Phi_H(-3),\Phi_H(\kappa5)\)，带符号的 \(U,V\) 都有 \(H\) 次幂为 \(1\)。在该群上平方可逆，逆映射为 \(T\mapsto T^{(H+1)/2}\)，故 (5) 从 \((X,Y)\) 准确返回 \((U,V)\)。这证明 (2) 第三行及全部重数。

### 3.4 离散对数和分量的意义

**PROVED**　在模 \(q\) 的域内，准确阶 \(H\) 的 \(9\) 的幂遍历 \(T^H=1\) 的全部根，故 \(25=9^{d_q}\) 唯一确定 \(d_q\bmod H\)。对原生底数直接使用 \(y=x^{d_i}\)，对带符号底数将它平方，即得到 (3)。在每个 \(q^e\mid E_i\) 上均有相同的标签，所以同余也在整个 \(E_i\) 上成立。这一步没有假设合数模的单位群循环。

反向，给定两原生阶均为 \(H\) 的 \(q>5\)，若 \(v_3(d_q^2+2)=s<k\)，则按 \(1+\epsilon d_q=0\bmod3\) 唯一选定分支。§3.1 表明 \(d_q\) 必落在 \(d_1,d_2\) 之一。于是 \(q\) 确实整除该原生 \(E_i\)。这给出真因子与准确深度的双向关系。模 \(q\) 的这个反向判定本身只判定一次整除，更高重数已由 §3.3 逐 \(q^e\) 证明。

## 4. 用真实余因子选符号

**PROVED**　若 \(p\mid C_\epsilon\) 且 \(p\equiv3\bmod4\)，则 \(H\mid p-1\) 及 \(H\) 为奇数给 \(p=1+2Hm\)，其中 \(m\) 为奇数。令 \(\omega=9^{H/3}\bmod p\)，则 \((2\omega+1)^2=-3\)。\(-1\) 在此域中是非平方，否则有阶为 \(4\) 的单位，与 \(p\equiv3\bmod4\) 矛盾。故 \(3\) 为非平方，且 \(3^H=-1\bmod p\)。事实上 \(3^{2H}=1\)，若 \(3^H=1\)，则 \(3=(3^{(H+1)/2})^2\)。同理 \(5^H\in\{1,-1\}\)，且 \(5^{(p-1)/2}=(5^H)^m=5^H\bmod p\)。

对任意奇素数 \(q\ne5\)，有 \(5^{(q-1)/2}=\chi_5(q)\bmod q\)。给出所需特殊情形的证明。在 \(\overline{\mathbf F}_q\) 中，\(T^5-1\) 的五个根互异。取一非平凡根 \(\xi\)。由五项等比和，\(\xi+\xi^{-1}\) 和 \(\xi^2+\xi^{-2}\) 为 \(T^2+T-1\) 的两根。它们不同，因为同一和确定同一乘积为 1 的无序根对。它们属于 \(\mathbf F_q\) 当且仅当 \(q\equiv\pm1\bmod5\)，因为第一个和在 \(q\) 次幂下固定（特征 \(q\) 下 \((a+b)^q=a^q+b^q\)）恰要求 \(\{\xi^q,\xi^{-q}\}=\{\xi,\xi^{-1}\}\)，而 \(T^q=T\) 的根正是 \(\mathbf F_q\)。这个二次式有域内根等价于其判别式 \(5\) 为平方。另一方面，单位的平方恰为 \(T^{(q-1)/2}=1\) 的全部根，由平方映射二对一及 \(T^{q-1}=1\) 得到。这里对单位使用的群阶整除性也可由其生成的循环子群的陪集计数直接得到。这就证明 (4) 的符号选择。

对上述惰性素数 \(p\)、\(\kappa=\chi_5(p)\) 和每个 \(p^e\mid C_\epsilon\)，§3.3 使 \(9^H=25^H=1\bmod p^e\)。奇素数幂模上的 \(T^2=1\) 仅有 \(\pm1\) 两根，因为 \(T-1,T+1\) 的公因子整除 \(2\)。因此模 \(p\) 的符号保持至 \(p^e\)，得 \((-3)^H=(\kappa5)^H=1\bmod p^e\)。它们的 \(H/3\) 次幂模 \(p\) 均非平凡，因为其平方分别是准确阶 \(H\) 的 \(9,25\) 的 \(H/3\) 次幂。应用 (2) 即知正确符号收全 \(v_p(C_\epsilon)\)。两个符号分量若有共同素因子，将要求 \(5^H=1=-1\bmod q\) 且 \(q>5\)，矛盾。

## 5. 对 (10c) 严格补集的单分量判据

**PROVED**　冻结集合取 R04 §2、§2.1、§7.2 的定义，窗口 \(X=10^7\)，参数为整数 \(K\ge0,J\ge1,\lambda\ge1\)。\(\mathcal E_k\) 表示在原窗口 \((*)\) 和额外准入条件内、经过原六行删除后留下的实际素数，依原定义也容许两阶不等的项。本引理取 \(r_p=s\ge1\) 的截面，故所选两阶都等于 \(H\)。这里 \(J\) 和下述函数 \(J(a)\) 含义不同。第三行旧称 (10c)。对于 \(m>1,\ Q=P^+(m),\ a=m/Q\)，它的**严格补集**为
\[
 \frac{J(a)Q}{(1+\ln Q)^2}>\frac{H w(k)w(a)}{100},\qquad
 w(u)=\frac{1}{u(1+\ln u)[1+\ln(1+\ln u)]^2},\qquad
 J(a)=2304\left(\frac{a}{\varphi(a)}\right)^2+160 .                  \tag{7}
\]
取 \(\varphi(1)=1\)。这个条件本身适用于全部中间格点，和 \(\lambda\) 无关。分解 \(m=aQ\) 只取走 \(Q\) 的一次幂，允许 \(Q\mid a\)。

在固定的 \(k,s,\epsilon,\kappa\) 下，取 \(D=D(-3,\kappa5)\)，或取其已证明的正因子，特别可取任一 \(E_i(-3,\kappa5)\)。任意素因子 \(q\mid D\) 的准确阶给出 \(q=1+2Hc_q\)。由 (2) 有 \(5^H=\kappa\bmod q\)，所以 \(\chi_5(q)=\kappa^{c_q}\)。当 \(c_q\) 为偶数时，右侧对两个符号都等于 \(1\)。由特征直接读出 \(\kappa\) 的 (4) 只在惰性素数上使用。进而每个正因子都有
\[
 d'=1+2Hc,\qquad \chi_5(d')=\kappa^c .
\]
证明是 \(\chi_5\) 为模 \(5\) 的乘法特征（在四个单位上有 \(\chi_5(2^j)=(-1)^j\)），两因子相乘后新指标为 \(c_1+c_2+2Hc_1c_2\)，奇偶性相加。该证明也覆盖重复素因子。查 \(Hc\bmod10\) 便得下表，第三列另用 \(m\) 为奇数。

| \(\kappa\) | 分量任一因子的 \(Hc\bmod10\)（记作 \(R_\kappa\)） | 惰性素因子 \(p=1+2HaQ\) 的 \(HaQ\bmod10\) |
|---:|---|---|
| \(+1\) | \(0,4,5,9\) | \(5,9\) |
| \(-1\) | \(0,1,3,4\) | \(1,3\) |

例如，若实际 \(m=aQ\) 被 \(5\) 整除，全部中间深度只需考虑 \(\kappa=+1\)。

若 \(D>1\)，令 \(M=(D-1)/(2H)\)。若 \(p<D\) 是该分量中指定 \(a\) 的一个实际惰性素因子，写 \(D/p=1+2Hc\)，则 \(c\ge1\)，且
\[
 M=c+aQ(1+2Hc),\qquad c\equiv M-a\pmod{2a}.
\]
同余用到了 \(Q\) 为奇数。允许 \(p^2\mid D\)，因为上表对正因子 \(D/p\) 仍然成立，推导没有使用 \(p\) 与 \(D/p\) 互素。取 \(c_0=1+((M-a-1)\bmod 2a)\)，其中余数取 \(0,\ldots,2a-1\)。在 \(c_0+2aj,\ 0\le j<5\) 中取第一个使 \(H(c_0+2aj)\bmod10\in R_\kappa\) 的值 \(\delta\)。这覆盖整个周期，因为步长 \(2aH\) 为偶数。若无此值，则没有这样的真素因子。否则
\[
 \boxed{\qquad Q\le B=\left\lfloor\frac{M-\delta}{a(1+2H\delta)}\right\rfloor .\qquad} \tag{8}
\]
确实 \(Q=(M-c)/(a(1+2Hc))\) 且 \(c\ge\delta\)。该函数在 \(\delta\) 处减去在 \(c\) 处的值为 \((c-\delta)D/[a(1+2H\delta)(1+2Hc)]\ge0\)。

正符号还有一个与 \(Q\) 本身为素数有关的细化。如果 \(\kappa=+1,\ 5\nmid a,\ Q\ne5\)，那么 \(p=1+2HaQ\) 模 \(5\) 与 \(1\) 不同，而 \(\chi_5(p)=+1\)，故 \(p\equiv-1\bmod5\)。于是 \(D/p\equiv-D\bmod5\)，即
\[
 c\equiv -M-H^{-1}\pmod5 .
\]
它和 \(c\equiv M-a\bmod2a\) 合起来只有一个模 \(10a\) 的类。取 \(j'=\bigl((-M-H^{-1}-c_0)(2a)^{-1}\bigr)\bmod5\)，令 \(\delta'=c_0+2aj'\)、\(B' =\lfloor(M-\delta')/[a(1+2H\delta')]\rfloor\)。这里两个逆元都只在模 \(5\) 下求。则对 \(Q\ne5\) 可直接用 \(Q\le B'\)。若要覆盖**所有** \(Q\)，可把 (8) 的 \(B\) 收紧为 \(\min(B,\max(5,B'))\)。保留 \(5\) 是因为 \(Q=5\) 时 \(p\equiv1\bmod5\)，这个单一余类会失效。若此处的奇数 \(a\) 不是 \(3\) 的幂（包括 \(3^0=1\) 在幂的范围内），它有大于 \(5\) 的素因子。由 \(Q=P^+(m)\) 可径用 \(B'\)。程序只需从 \(a\) 除尽 \(3\) 来识别这个例外。

若 \(B<3\)，候选为空。若 \(B\ge3\) 且
\[
 \frac{J(a)B}{(1+\ln B)^2}\le\frac{H w(k)w(a)}{100},
\]
则该分量中给定 \(a\) 的全部真素因子都无法通过 (7)。这是因为 \(x/(1+\ln x)^2\) 的导数为 \((\ln x-1)/(1+\ln x)^3>0\) 对 \(x\ge3\) 成立。\(e<3\) 也可由指数级数和 \(1/n!\le 1/2^{n-1}\ (n\ge2)\) 且 \(n\ge3\) 严格得到。等号归入排除一侧。即使通过上界，在最小指标 \(\delta\) 处，\(a(1+2H\delta)\) 也未必整除 \(M-\delta\)。若使用原窗口，还可加 \(Q\ge1+\lfloor (10^7-1)/(2Ha)\rfloor\)，以及当 \(a>1\) 时 \(Q\ge P^+(a)\)。

\(D=1\) 时为空。\(p=D\) 时 \(c=0\)，单独验证 \(D\) 的素性、惰性、窗口、\(M=m>1\)、\(Q=P^+(M)\) 及原判据。对于合数 \(D\)，\(M\) 是整个乘积的指标，用它当作某个素因子的真实 \(m\) 会改写 (7)。通过 (8) 只保留可能性。六行后的余集还须满足其余删除条件。这里没有另行删除 R04 新选条件 (1) 的命中者。

具体地，对每个准确 \(1\le s<k\)，有
\[
 \sum_{\substack{p\in\mathcal E_k\\ r_p=s}}\log_3p
 =\sum_{\epsilon=\pm1}\sum_{\kappa=\pm1}\sum_{i=1}^2
   \sum_{\substack{p\mid E_i(-3,\kappa5)\\p\in\mathcal E_k}}\log_3p .
\]
右侧整数均在相应的 \(k,s,\epsilon\) 处计算，每个实际素数只数一次。其唯一性由 (1)、(3)、(4) 得到。因子带有的重数、非惰性素因子、被删除的惰性素因子均不得计入这个和。对模型整数 \(P=1+2\cdot3^kaQ\)，即使独立指定了抽象阶、所需下一位或同一模 \(10\) 余类，仍欠缺 (2) 对原生整数的共同整除。形状模型不会因此进入上式。

## 6. 求值与严格比较

### 6.1 一次求值的输入、输出及规模

**PROVED**　给定 \(k,s,\epsilon,b,c\)，函数 `scalar_cell` 返回 \((D,E_1,E_2)\)。先计算 \(F\)，把 \(x,y,z\) 及二次式全在模 \(F\) 下取值，求一次 gcd 即得 \(D\)。再对 \(D\) 和第一个线性项求 gcd 得 \(E_1\)，以整除得到 \(E_2\)。\(D=1\) 时输出 \((1,1,1)\)。所需标签只算到 \(s+1\) 位。保留 \(F\) 的完整整数需 \(O(H)\) bits，对两组固定底数这是 \(\Theta(H)\)。指数不超过 \(H\)，二进制乘幂使用 \(O(k)\) 次整数或模乘。标签的模逆运算只涉及 \(O(k)\) bits 的整数。更具体地，取通常二进制乘幂并已给出小整数指数，\(H<2^{2k}\) 使每次幂至多需要 \(4k\) 次乘法（平方也算一次）。求 \((D,E_1,E_2)\) 的上述算法有五次幂和四次构造多项式值的乘法，故至多 \(20k+4\) 次大整数或模乘，另有两次 gcd、一次整除。(1) 中至多三个模 \(N\) 的逆元只涉及 \(2k\) 位。\(0<F\le3|b|^{2H/3}\)，因而 \(F\) 本身至多用 \(2+\lceil8H/3\rceil\) bits。若仅检验已给模数 \(M_0\)，`projected_cell` 直接返回 \((\gcd(M_0,D),\gcd(M_0,E_1),\gcd(M_0,E_2))\)，全程无需展开 \(F\)。

对两种底数，还可使用 §3.3 的短格向量算出同一个整数。固定 \(\theta=1\) 或 \(-1\)。若某素数 \(q>5\) 同时整除 \(L(U),L(V)\)，则 \(P(UV^\theta)\) 模 \(q\) 是 \(3\) 乘一个单位。否则 \(q^e\) 整除 \(L(U)L(V)\) 且整除 \(P(UV^\theta)\)，恰要求一项为 \(1\bmod q^e\)，另一项为非平凡三次根。这里使用 \(\theta=\pm1\)，取逆不改变三次根的阶。按 §3.3，这正是同一个 \(D\) 的条件。因此
\[
 D(b,c)=\gcd\!\left(\frac{L(U)}2\,\frac{L(V)}2,\ P(UV^\theta)\right).             \tag{9}
\]
其中两个半差非零，因为格向量坐标均非零且 \(3,5\) 为不同的素数。二者为整数，因为分子分母为奇数。\(3,5\) 的分子分母各恰在一侧含该素数，故两半差与 \(15\) 互素。\(P\) 是奇数，故除去 \(4\) 不影响 gcd。这样也检查了 (9) 在 \(2,3,5\) 处的取值。

在 `short_cell` 中把 (9) 的第一个输入记为 \(W\)。若 \(W=1\) 则直接结束，否则将 \(UV^\theta\) 的带符号分子 \(A'\) 和正分母 \(B'\) 用非负指数分别算到模 \(W\)，最后只需 \(\gcd(W,(A'^2+A'B'+B'^2)\bmod W)\)。此法以 \(O(k)\) 次整数或模乘和最后一次 gcd 求单个 \(D\)。无需在大模数上取逆。若需要短向量算法单独输出两个误差位，可用 \(\gcd(D,L(U)/2)\) 得 \(E_1\)，再整除得 \(E_2\)，因为 §3.3 已确定线性项和标签的对应。

对带符号底数，其操作数长度可由格向量直接控制。设 \(g=X_0+Y_0t\)，记 \(A=|X_0|,\ B=|Y_0|,\ \gamma=\log_3 5<3/2\)（因 \(25<27\)）。带符号的 \(3^i5^j\) 之既约分子绝对值和正分母中较大者的以 \(3\) 为底的对数为 \(h(i,j)=\max(|i|,\gamma|j|,|i+\gamma j|)\)，由同号和异号分别代入可得。两半差各至多是这个较大者。故
\[
 \log_3 W\le h(X_0,Y_0)+h(-2Y_0,X_0)
 \le \max\big((1+\gamma)A+2B,\ \gamma A+(2+\gamma)B\big)
 \le \sqrt{67/8}\sqrt{A^2+2B^2}<3^{k-s/2}.
\]
中间不等式在 \(X_0Y_0\ge0\) 时来自 \(A+\gamma B+\max(2B,\gamma A)\)，在 \(X_0Y_0\le0\) 时来自 \(\max(A,\gamma B)+2B+\gamma A\)。最后一行对两个线性式使用恒等式 \((u^2+v^2/2)(A^2+2B^2)-(uA+vB)^2=(2uB-vA)^2/2\)。两个常数平方至多 \((1+3/2)^2+2=66/8\) 和 \((3/2)^2+(2+3/2)^2/2=67/8\)，而 \(A^2+2B^2=3^{2k-2-s}\)。所以短格算法用于单格时，整幂输入及模数至多用 \(O(3^{k-s/2})\) bits。令 \(R=\sqrt{A^2+2B^2}\)。六次幂（四次构造半差、两次构造混合输入）所需的指数绝对值均不超过 \(\sqrt3 R\le3^{k-1}\)。其中混合第一坐标用 \(|X_0-2\theta Y_0|\le\sqrt3 R\)，第二坐标用 \(|Y_0+\theta X_0|\le\sqrt{3/2}R\)。据此，当已给出小整数指数时，含形成分子、分母、\(W\) 与二次式的乘法在内，至多 \(24k+10\) 次大整数或模乘。对原生底数 \((9,25)\)，height 的对数加倍，因而有 \(\log_3 W<2\cdot3^{k-s/2}\)。这些是操作数长度上界，真实素因子的加权质量仍须另行控制。

### 6.2 (7) 的数值边界

**PROVED**　(8) 只用整数运算。`cutoff_comparison` 接收 \(k,a,\varphi(a),B\)，其中 \(\varphi(a)\) 须由调用者准确提供。写 \(Z(u)=(1+\ln u)[1+\ln(1+\ln u)]^2\)。当 \(B\ge3\) 时，程序比较
\[
 100J(a)BkaZ(k)Z(a)\quad\text{与}\quad H(1+\ln B)^2 .
\]
只有左端上界小于等于右端下界才输出 `excluded`。左端下界严格大于右端上界时输出 `bound does not exclude`。两个区间相交时输出 `intervals overlap`，可提高精度重算。严格数学判据中的等号已经在 §5 处理，固定精度的程序允许保留边界不确定性。

对每个 \(u\ge1\) 先按 \(u=2^j t,\ 1\le t<2\) 缩放，向两侧取 dyadic 数包住 \(t\)。对 \(1\le t\le2,\ v=(t-1)/(t+1)\)，积分 \(\ln t=2\int_0^v(1-z^2)^{-1}dz\) 给
\[
 0\le\ln t-2\sum_{i=0}^{n-1}\frac{v^{2i+1}}{2i+1}
 \le\frac{2v^{2n+1}}{(2n+1)(1-v^2)} .
\]
因为展开有限几何级数后的余项被积函数为 \(2z^{2n}/(1-z^2)\)。同式用于 \(\ln 2\) 并加回 \(j\ln2\)。所有输入与端点运算是有理数。每次取整分别向下、向上，对再套一层的 \(\ln(1+\ln u)\) 也如此。代码的位数控制向外取整的网格。缩放项 \(j\ln2\) 也贡献区间宽度。默认使用 \(48\) 位 dyadic、\(n=1+\lfloor48/3\rfloor=17\) 项，适用于这里的有界核验。该比较单独通过时仍需施加真实素性及冻结条件。

## 7. 有界核验

### 7.1 两个已有名称的真实素数

**FINITE COMPUTATION**　只取 R04 S2 §8 表中两个等阶输入。对每个给定 \(p,k,d_p\)，检查 \(9^H=1\bmod p\)、\(\gcd(9^{H/3}-1,p)=1\)、\((H+1)^2>p\)。这些检查也给出素性证书。每个素因子 \(q\mid p\) 必有 \(9\bmod q\) 准确阶 \(H\)，故 \(q\ge H+1\)，若 \(p\) 是合数则 \(p\ge(H+1)^2\)。再检查 \(9^{d_p}=25\bmod p\)、\(3\nmid d_p\)、\(p\equiv3\bmod4\)。附件 `fibrekit.py` 的 `is_inert` 和 `periods` 在这两个指定整数上也给出相同的惰性与阶。

| 给定 \(p\) | \(k\) | 冻结 \(d_p\) | 唯一 \((s,\epsilon,\kappa)\) | \(d_p\bmod 3^{s+1}\) | 误差位 | 带符号 \((U,V)\bmod p\) |
|---:|---:|---:|---|---:|---:|---|
| 86,093,443 | 16 | 24,212,572 | \((1,-1,-1)\) | 7 | 2 | \((29\,680\,860,1)\) |
| 411,782,264,189,299 | 30 | 84,686,327,651,192 | \((2,+1,+1)\) | 23 | 2 | \((59\,464\,289\,033\,323,1)\) |

两行的 \((r,d_1,d_2)\) 分别是模 \(9\) 的 \((4,1,7)\) 和模 \(27\) 的 \((5,14,23)\)。程序在两数上分别遍历全部 \(2(k-1)=30,58\) 个有序中间格点。逐格比较原矩形四角商在模 \(p\) 的投影、式 (5)、标量公式及两个误差位。带符号测试的每格另有两个 \(\kappa\) 和两个 \(\theta\)，共 \(352\) 个组合。两个 \(\theta\) 各自复现表中唯一格点。在用已认证子因子 \(D=p\) 检查 (8) 时，\(a=1\) 均给 \(B=-1\)，\(a=5\) 则两行依次为无余类和 \(B=-1\)。这只是对真因子分支的控制。两行实际均有 \(m=1\)，在原冻结第一行已经取走，故不提供 (7) 的任何命中，也不检验完整 \(D\) 的分解。

### 7.2 标签、重数及严格端点

**FINITE COMPUTATION**　下表的形式群和指定模数只核验整数恒等式与实现。所有范围和断言写在 §9。

| 输入 | 所比较的内容 | 结果 |
|---|---|---|
| \(s=1,\ldots,128\)，两个 \(\epsilon\) | 逐位试三个提升，独立对照 (1)，在 \(\mathbb Z[X]/(X^{2\cdot3^s}+X^{3^s}+1)\) 内检查二次分解的两个系数 | 256 个有序深度、768 个提升全符 |
| 抽象循环群 \(C_{540}\)，\(k=3\) | 全部 \(540^2=291600\) 对有序形式底数，在每个 \(\kappa\) 上，对 \(s=1,2\)、两个 \(\epsilon\) 比较真实的群内阶、直接离散对数、格轴条件、两个标量线性项和继续根 | 依 \((s,\epsilon)=(1,-),(1,+),(2,-),(2,+)\)，每个 \(\kappa\) 分别有 \(108,108,36,36\) 项 |
| \(\mathbb Z/361\mathbb Z\)，\(k=2,s=1\) | 全部 \(342^2=116964\) 对任意单位底数，对两个 \(\epsilon\) 分别由四个矩形 gcd 计算角商，并与标量 gcd 及两个线性项逐一比较 | 每个分支，投影值 \(1,19,361\) 的次数依次为 \(112632,4320,12\) |
| \(19^e,\ e=1,2,3\) 上的指定单位 | 输入的模提升在三个不同深度截断，分别取两个误差标签、两个正确符号选择、两种测试符号和两个 \(\theta\) | 144 次带符号比较，48 次命中。标量投影保留的素数幂和预定截断一致 |
| \(19^3\cdot37^2\) 的两组 CRT 输入 | 以不同素数指定两个不同误差位，再将第二个素数改到继续位。直接计算原四角投影 | 两次的 \((D,E_1,E_2)\) 投影依次为 \((494209,361,1369)\)、\((361,361,1)\) |
| 模 \(49,169\) 的任意一对单位 \(U,V\) | 对 (9) 的两个 \(\theta\) 分别枚举 \(1764,24336\) 个有序对，检验两轴与单个二次式 | 每个模数、每个 \(\theta\) 各有 4 对命中 |
| 模 \(10\) 的字符表及 (7) 的输入端点 | 枚举两个 \(\kappa\) 下的余类、各 16 对允许类的乘积、共 100 个五步余类周期。取纯数值输入 \(a=1,B=3, k=16,17\) | 两表与周期吻合。48 位有理包络在 16 给出“此界不能排除”，在 17 给出“排除”。在 16 用 2 位得到“区间相交”。另用 \(a=5,\varphi(a)=4,B=5\) 检查 \(k=20,21\)，两种方向再次出现 |
| 一个整数单元测试 \((k,s,\epsilon)=(2,1,+1)\) | 带符号取 \(\kappa=-1\)，\(U=15,V=-5/9,W=49\)。两个 \(\theta\) 的 \(P\) 分别为 \(559,703\)。在该同一格还对照原生底数的两种求值法 | 两个带符号 gcd 都是 \(1\)，原生求值对照也一致 |

程序还在 \(k=2,3,4,5\)、\(a=1,3,5,7,9\)、两个 \(\kappa\) 及 \(M=M_0\) 或 \(M_0+1000aH,\ 1\le M_0\le10a\) 的共 4000 个纯整数输入上，把 (8) 与 \(1\le c\le20a\) 中两个完整周期的最大值对照。其中 640 个输入也独立核对了正符号且 \(5\nmid aQ\) 的单一余类上界，并检查正符号细化的全部 64 个适用模 \(5\) 余类组合。这里检查的只有余类和取整。

两条真实素数记录只检验了误差位 \(2\)。误差位 \(1\) 以及非平凡重数由恒等式证明，并在形式输入上单独验证。CRT 输入、形式底数及 (7) 的数值输入均没有被计入原生素数余集。

## 8. 依赖、交付状态与运行边界

采用附件中的冻结版本。ACP handoff 为 `4548059e32dbbec29cc6bf597bea3591698a380c`，Wave 3 integration 为 `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa`。这两项标识来自 dossier。R04-X06 提到的 `f9886034b7f5a0f8a2282a2d24aea95d4af0feec` 是其 intake 对照基线。本稿直接按附件 SHA-256 指认所用 R04 文本。

| 附件 | 本稿用途 | 原件 SHA-256 |
|---|---|---|
| assembled prompt | P00、Lane A/A4、TASK 和卡片格式 | `48a036b8727a5c42debaa3a6b0932ab9870b3c84270fb2ea12512cc759f22f6c` |
| 01_PROBLEM_DOSSIER.md | 原问题状态、惰性和阶、冻结出处 | `d090ae70686b87d27ac9743966231dbce73dea2e06608d4f1e37f216e4933660` |
| A.md | D-ARITH 审查状态、一般余项待证 | `2ef4e864380a3039342a73c1327f6fc4c08488412b6a52c805cfba70634db3b9` |
| fibrekit.py | 两个实际输入的惰性与有序阶 | `ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674` |
| W4-R04-S2 report | §§2、2.1、7、7.2 定义及 §8 两个有界输入 | `f2306986ae29a45b34ac79c440a33b1d1aa72fc4865461d2028b5381b459b3f6` |
| W4-R04-S2 card | 旧主张范围和旧版待审元数据 | `8885c8e79b030d2b40f2fb212793ccc350cab5ce995dbf8bccb7e93de4929370` |
| R04-X06.md | 已回放范围与明确未复现部分 | `9bf5df384ce73a4ca64d2d2950a90f52c1bd872a79acacec2763914b1b213a06` |

**PROVED（作者结论）**　本轮已给出的输入是固定 \(k,s,\epsilon\) 的真实共同整数及其准确误差位，以及它和真实 (10c) 余因子之间的必要条件。所用的局部 R04 §7 (11a) 接口已在 §3.3 从定义逐素数幂证明。本证明不调用外部估计，也不需要 R04 未获接受的质量界。

**UNRESOLVED**　若用 \(A_{k,j}=3^{j/2-k}\sum_{p\in\mathcal E_k,\ r_p\ge j}\log_3p\)，写 \(S(k)=1+\ln(\max(k,18)/18),\ T(k)=1+\ln S(k),\ U_0(k)=1+\ln T(k)\)，并置 \(d_k=\min(k,\lceil2\log_3[3^9 S(k)T(k)^2U_0(k)]\rceil)\)。仍缺给定常数 \(K_0\ge19,\ C>0,\ \eta>0\)，使每个 \(k\ge K_0\) 都有
\[
 \sum_{j=0}^{d_k} A_{k,j}\le\frac{C\,T(k)}{[1+\ln U_0(k)]^{1+\eta}},
\]
也缺相应有限桥段的费用。这正是 R04 §7.2 (12) 在增长的深度范围内所需的有效统一上界。已给出的精确整数可作为该估计的输入。D-ARITH 建议状态为 PARTIAL，本卡是作者提交，尚无本卡的独立 referee 票或人类审查。

本槽会话时钟在 2026-12-07 20:00:59 UTC 记下起点，在 21:33:32 UTC 再次读数，跨度 92 分 33 秒。20:55:22 UTC 时已得到两个误差位标签，21:08:43 UTC 前完成模 361 的四角商对照，21:18:56 UTC 前完成正符号余因子单一剩余类的核验。21:30:31 UTC 的断线前读数对应 89 分 32 秒。此后工作区短暂离线，恢复后复核了最终文件。会话跨度含重连和交付，平台不提供独立的净数学思考计时。等待和并行时长没有另计为研究工时。

§9 的完整有限 verifier 在 CPython 3.12.16、标准库隔离模式下成功退出，一次实测耗时 2.77 秒，子进程 CPU 2.77 秒。本槽核验未触发超时或内存上限。R04-X06 记载的两次 exit 137 属于旧的混合 G6 回放，本槽没有重试。研究只用随附材料和本地数学计算，未扩大原生素数筛。

## 9. 可复核程序

使用 Python 3.8 或以上版本的标准库。在保存程序的目录执行 `python3 -I W4-R05-S2-verify.py` 即可运行主体。若要连同 §7.1 的参考定义对照一起重放，在命令末尾追加附件 `fibrekit.py` 的本地路径，可同时使用 `-S` 跳过第三方包。输出逐项列出枚举规模、误差位、重数、实际命中格点与最终的 `PASS`。默认输入与范围全部固定。两个大模数只执行模幂，完整整数求值仅在 §7.2 点名的小格演示。

程序 SHA-256 为 `60cdb23790bd6691e62f203371975eef7f3ec600f07e8d13344b321816be93d7`。

```python
#!/usr/bin/env python3
"""Checks for the single W4-R05-S2 lemma. Python 3.8+, standard library."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd
from runpy import run_path
import sys


def coeffs(s):
    a, b = 1, 0
    for _ in range(s):
        a, b = a - 2*b, a + b
    return a, b


def labels(s, eps):
    N = 3**(s+1)
    A, B = coeffs(s)
    C, D = A-2*B, A+B
    r = -eps*C*pow(D, -1, N) % N
    first = -eps*A*pow(B, -1, N) % N
    second = 2*eps*B*pow(A, -1, N) % N
    return r, first, second


def digit_controls():
    # Independent digit lifting. No prime moduli, integer factors or sieves.
    for eps in (-1, 1):
        previous = -eps % 3
        power = 3
        for s in range(1,129):
            lifts = [previous+j*power for j in range(3)]
            by_error = {((d*d+2)//power) % 3:d for d in lifts}
            r, d1, d2 = labels(s,eps)
            assert by_error == {0:r,1:d1,2:d2}
            # Check the two coefficients in the quotient by Phi_(3*power)(X).
            # The constant monomials agree after using X^(3*power)=1.
            assert (d1+d2-2*r) % (3*power) == 0
            remainder = {}
            for exponent in (r,d1,d2):
                if exponent < 2*power:
                    remainder[exponent] = remainder.get(exponent,0)+1
                else:
                    for t in (exponent-2*power, exponent-power):
                        remainder[t] = remainder.get(t,0)-1
            assert all(value == 0 for value in remainder.values())
            previous, power = r, 3*power
    print("digit lifts: 256 oriented levels 1..128, 768 lifts, both polynomial coefficients")


def scalar_cell(k, s, eps, b, c):
    """Return D and its two labelled factors for one actual cell."""
    if not (1 <= s < k and eps in (-1,1) and (b,c) in ((9,25),(-3,5),(-3,-5))):
        raise ValueError("expected one native or signed interior cell")
    H = 3**k
    scale = 3**(k-s-1)
    r, d1, _ = labels(s, eps)
    unit = b**(H//3)
    F = unit*unit + unit + 1
    x, y = pow(b, scale, F), pow(c, scale, F)
    z = pow(x, r, F)
    D = gcd(F, (y*y+y*z+z*z) % F)
    # Mod D every surviving prime power belongs to a unique linear factor.
    E1 = gcd(D, y-pow(x, d1, D))
    return D, E1, D//E1


def projected_cell(k, s, eps, b, c, modulus):
    """Intersect the integer formula with a supplied modulus. Works for test bases too."""
    H = 3**k
    scale = 3**(k-s-1)
    u = pow(b, H//3, modulus)
    F = u*u+u+1
    x, y = pow(b, scale, modulus), pow(c, scale, modulus)
    r, d1, d2 = labels(s, eps)
    z = pow(x, r, modulus)
    D = gcd(modulus, gcd(F, y*y+y*z+z*z))
    E1 = gcd(modulus, gcd(F, y-pow(x, d1, modulus)))
    E2 = gcd(modulus, gcd(F, y-pow(x, d2, modulus)))
    return D, E1, E2


def word(bases, exponents, modulus):
    a, b = bases
    x, y = exponents
    return pow(a, x, modulus) * pow(b, y, modulus) % modulus


def primitive_cube(x, p, modulus):
    return pow(x, 3, modulus) == 1 and x % p != 1


def axes(u, v, p, modulus):
    return ((u == 1 and primitive_cube(v, p, modulus)) or
            (v == 1 and primitive_cube(u, p, modulus)))


def merged_test(u, v, theta, modulus):
    z = u * pow(v, theta, modulus) % modulus
    return ((z*z+z+1) % modulus == 0 and
            (u-1)*(v-1) % modulus == 0)


def half_difference(bases, exponents):
    # The two absolute bases have disjoint prime supports, so the fraction is reduced.
    numerator, denominator = 1, 1
    for base, power in zip(bases, exponents):
        if power < 0:
            denominator *= abs(base)**(-power)
            if base < 0 and power % 2:
                numerator = -numerator
        else:
            numerator *= base**power
    return abs(numerator-denominator)//2


def homogeneous_value(bases, exponents, modulus):
    """num^2+num*den+den^2 modulo modulus, avoiding modular division."""
    numerator, denominator = 1, 1
    for b, power in zip(bases, exponents):
        if b < 0 and power % 2:
            numerator = -numerator
        factor = pow(abs(b), abs(power), modulus)
        if power < 0:
            denominator = denominator * factor % modulus
        else:
            numerator = numerator * factor % modulus
    return (numerator**2 + numerator*denominator + denominator**2) % modulus


def short_cell(k, s, eps, b, c, theta=1):
    """Exact short-lattice evaluator for D and both digits, without trial division."""
    if not (1 <= s < k and eps in (-1,1) and theta in (-1,1) and
            (b,c) in ((9,25),(-3,5),(-3,-5))):
        raise ValueError("not an oriented interior cell")
    A, B = coeffs(s)
    scale = 3**(k-s-1)
    g = (scale*A, scale*eps*B)
    tg = (-2*g[1], g[0])
    bases = (b,c)
    half_u = half_difference(bases, g)
    W = half_u * half_difference(bases, tg)
    if W == 1:
        return 1, 1, 1
    mixed = (g[0]+theta*tg[0], g[1]+theta*tg[1])
    D = gcd(W, homogeneous_value(bases, mixed, W))
    E1 = gcd(D, half_u)
    return D, E1, D//E1


def character5(n):
    return (0, 1, -1, -1, 1)[n % 5]


def local_controls():
    # Arbitrary units, independent of the native bases 3 and 5.
    for p in (7, 13):
        modulus = p*p
        units = [u for u in range(1, modulus) if u % p]
        for theta in (-1, 1):
            n_hits = 0
            for u, v in product(units, repeat=2):
                expected = axes(u, v, p, modulus)
                assert merged_test(u, v, theta, modulus) == expected
                n_hits += expected
            assert n_hits == 4
            print(f"abstract mod {modulus}: theta={theta:+d}, {len(units)**2} pairs, {n_hits} hits")


def abstract_conductor_control():
    """All formal base pairs in one cyclic group; no field-prime enumeration."""
    N, H, k = 540, 27, 3
    cubes = {N//3, 2*N//3}
    neg = N//2
    primitive = {z for z in range(N) if N//gcd(z, N) == H}
    exact = {}
    counts = []
    for kappa in (-1, 1):
        # Work with the signed bases' exponents. Their squares undo the signs.
        for u in primitive:
            for v in primitive:
                d = (v//(N//H))*pow(u//(N//H), -1, H) % H
                depth = 0
                while depth < k and (d*d+2) % (3**(depth+1)) == 0:
                    depth += 1
                if 1 <= depth < k:
                    eps = -1 if d % 3 == 1 else 1
                    exact[(u, v, kappa)] = (depth, eps)
        for depth in (1, 2):
            A, B = coeffs(depth)
            scale = 3**(k-depth-1)
            for eps in (-1, 1):
                # Express each independent formal base 3,5 through its signed base.
                r, d1, d2 = labels(depth, eps)
                multiplicities = 0
                for a in range(N):
                    u = (a+neg) % N
                    first_u = scale*A*u
                    second_u = -2*scale*eps*B*u
                    for b in range(N):
                        v = (b + (neg if kappa == -1 else 0)) % N
                        first = (first_u + scale*eps*B*v) % N
                        second = (second_u + scale*A*v) % N
                        have_axis = first == 0 or second == 0
                        expected = exact.get((u,v,kappa)) == (depth, eps)
                        assert (have_axis and (first+second) % N in cubes) == expected
                        assert (have_axis and (first-second) % N in cubes) == expected
                        # The scalar gcd translated into formal group exponents.
                        pin1 = u in primitive and (scale*(v-u*d1)) % N == 0
                        pin2 = u in primitive and (scale*(v-u*d2)) % N == 0
                        continuing = (scale*(v-u*r)) % N
                        assert (pin1 or pin2) == expected
                        assert (u in primitive and continuing in cubes) == expected
                        if expected:
                            assert (first == 0, second == 0) == (pin1, pin2)
                        multiplicities += expected
                counts.append(multiplicities)
    assert counts == [108,108,36,36]*2
    print(f"formal C_540: 291600 ordered base pairs, signed cell counts={counts}")


def prescribed_lift_control():
    # Constructed units at one fixed modulus. Neither input is asserted to be 3 or 5.
    p, H = 19, 9
    q3 = p**3
    xi = pow(4, p*p, q3)
    assert pow(xi, H, q3) == 1 and pow(xi, H//3, p) != 1
    comparisons, positives = 0, 0
    for d in (1, 7):
        for depth_of_lift in (1, 2, 3):
            for intended in (-1, 1):
                base1 = -xi
                base2 = intended * pow(xi, d, q3) * (1+p**depth_of_lift)
                for e in (1, 2, 3):
                    modulus = p**e
                    for kappa in (-1, 1):
                        signed = (-base1, kappa*base2)
                        u = word(signed, (1,-1), modulus)
                        v = word(signed, (2,1), modulus)
                        X, Y = u*u % modulus, v*v % modulus
                        old = axes(X, Y, p, modulus)
                        scalar = all(pow(base, H, modulus) == 1 for base in signed)
                        expected = intended == kappa and e <= depth_of_lift
                        assert (old and scalar) == expected
                        D, E1, E2 = projected_cell(2, 1, -1, *signed, modulus)
                        clipped = p**min(e, depth_of_lift) if intended == kappa else 1
                        assert D == clipped == E1*E2 and gcd(E1,E2) == 1
                        assert (E1 if d == 1 else E2) == clipped
                        if old:
                            digit = ((d*d+2)//3) % 3
                            assert (X == 1, Y == 1) == (digit == 1, digit == 2)
                        for theta in (-1, 1):
                            assert merged_test(u, v, theta, modulus) == expected
                            comparisons += 1
                            positives += expected
    assert (comparisons, positives) == (144, 48)
    print("constructed mod 19^e: 144 signed comparisons, 48 hits, e=1,2,3")


def rectangle_projection(u, v, b, c, modulus):
    """R04 two-basis gcd, intersected with this finite modulus."""
    A, B = coeffs(abs(u-v))
    scale = 3**min(u,v)
    g = (scale*A, scale*B if u >= v else -scale*B)
    tg = (-2*g[1], g[0])
    return gcd(modulus, gcd(word((b,c),g,modulus)-1, word((b,c),tg,modulus)-1))


def rectangle_corner(k, s, eps, b, c, modulus):
    u, v = (k, k-s) if eps == 1 else (k-s, k)
    def at(a, h):
        return rectangle_projection(a, h, b, c, modulus)
    numerator = at(u,v)*at(u-1,v-1)
    denominator = at(u-1,v)*at(u,v-1)
    assert numerator % denominator == 0
    return numerator//denominator


def complete_square_control():
    # Fixed abstract input ring, with arbitrary bases. q is not an output.
    p, modulus = 19, 19**2
    units = [a for a in range(1, modulus) if a % p]
    for eps in (-1, 1):
        r, d1, d2 = labels(1, eps)
        counts = {1:0, p:0, modulus:0}
        for b in units:
            F = (pow(b,6,modulus) + pow(b,3,modulus) + 1) % modulus
            z, w1, w2 = (pow(b,d,modulus) for d in (r,d1,d2))
            for c in units:
                D = gcd(modulus,gcd(F,c*c+c*z+z*z))
                E1 = gcd(modulus,gcd(F,c-w1))
                E2 = gcd(modulus,gcd(F,c-w2))
                assert E1*E2 == D and gcd(E1,E2) == 1
                assert rectangle_corner(2,1,eps,b,c,modulus) == D
                counts[D] += 1
        assert counts == {1:112632, 19:4320, 361:12}
        print(f"arbitrary bases mod 361: eps={eps:+d}, 116964 pairs, D counts={counts}")


def composite_control():
    # Explicit CRT data testing two different digits and repeated prime factors.
    # The synthetic bases b,c are not the native inputs (9,25) or (-3,+/-5).
    q1, q2 = 19**3, 37**2
    modulus = q1*q2
    x1, x2 = pow(4,19**2,q1), pow(2,4*37,q2)
    assert pow(x1,9,q1) == 1 and pow(x1,3,19) != 1
    assert pow(x2,9,q2) == 1 and pow(x2,3,37) != 1
    def join(a,b):
        return a + q1*((b-a)*pow(q1,-1,q2) % q2)
    b = join(x1,x2)
    y1 = pow(x1,1,q1)*(1+19**2) % q1
    labels_used = (7,4)  # second error digit, then the continuing digit
    expected = [(19**2*37**2,19**2,37**2), (19**2,19**2,1)]
    observed = []
    for d in labels_used:
        c = join(y1,pow(x2,d,q2))
        D, E1, E2 = projected_cell(2,1,-1,b,c,modulus)
        assert rectangle_corner(2,1,-1,b,c,modulus) == D
        assert D == E1*E2 and gcd(E1,E2) == 1
        observed.append((D,E1,E2))
    assert observed == expected
    print(f"prescribed CRT mod 19^3*37^2: (D,E1,E2)={observed}")


def native_control(p, k, d, exact_s, exact_sign):
    H = 3**k
    # Any prime dividing p has ord(9)=H, so each is at least H+1.
    assert pow(9, H, p) == 1 and gcd(pow(9, H//3, p)-1, p) == 1
    assert (H+1)**2 > p and p > 5 and p % 4 == 3
    assert 0 <= d < H and d % 3 and pow(9, d, p) == 25 % p
    assert (d*d+2) % (3**exact_s) == 0
    assert (d*d+2) % (3**(exact_s+1)) != 0
    assert p == 1+2*H       # These frozen controls are outside (10c).
    sign5 = character5(p)
    assert pow(3,H,p) == p-1 and pow(5,H,p) == sign5 % p
    hits = []
    for s in range(1, k):
        A, B = coeffs(s)
        assert A*A+2*B*B == 3**s
        assert A % 3 == B % 3 != 0
        scale = 3**(k-s-1)
        for eps in (-1, 1):
            g = (scale*A, scale*eps*B)
            tg = (-2*g[1], g[0])
            X = word((9,25), g, p)
            Y = word((9,25), tg, p)
            old = axes(X, Y, p, p)
            D0, I1, I2 = projected_cell(k, s, eps, 9, 25, p)
            assert D0 == rectangle_corner(k,s,eps,9,25,p)
            assert D0 == (p if old else 1) and D0 == I1*I2
            if old:
                modulus_d = 3**(s+1)
                du = (-eps*A*pow(B, -1, modulus_d)) % modulus_d
                dv = (2*eps*B*pow(A, -1, modulus_d)) % modulus_d
                assert (X == 1, Y == 1) == (d % modulus_d == du, d % modulus_d == dv)
                digit = ((d*d+2)//(3**s)) % 3
                assert (X == 1, Y == 1) == (digit == 1, digit == 2)
            for kappa in (-1, 1):
                u = word((-3, kappa*5), g, p)
                v = word((-3, kappa*5), tg, p)
                assert (u*u % p, v*v % p) == (X, Y)
                D, E1, E2 = projected_cell(k, s, eps, -3, kappa*5, p)
                assert D == (D0 if kappa == sign5 else 1)
                assert (E1, E2) == ((I1,I2) if kappa == sign5 else (1,1))
                assert E1 == (p if D == p and X == 1 else 1)
                assert E2 == (p if D == p and Y == 1 else 1)
                for theta in (-1, 1):
                    actual = merged_test(u, v, theta, p)
                    assert actual == (old and kappa == sign5)
                    if actual:
                        hits.append((s, eps, kappa, theta, u, v))
    assert [(s,e,c,t) for s,e,c,t,u,v in hits] == [
        (exact_s,exact_sign,sign5,-1), (exact_s,exact_sign,sign5,1)]
    # p itself is a certified subfactor, not the unknown entire signed component.
    a1 = proper_divisor_bound(p, H, 1, sign5)
    a5 = proper_divisor_bound(p, H, 5, sign5)
    assert a1 == -1 and a5 == (None if sign5 == -1 else -1)
    print(f"native p={p}, k={k}, m=1, cells={2*(k-1)}, hits={hits}")


def residue_set(kappa):
    return {0, 4, 5, 9} if kappa == 1 else {0, 1, 3, 4}


def proper_divisor_bound(D, H, a, kappa):
    """Upper bound on Q for a proper divisor; None excludes all such divisors.

    The caller must supply a signed component or a certified divisor of it.
    Its integer shape alone does not establish that precondition.
    """
    if not (H > 0 and gcd(H, 10) == 1 and a > 0 and a % 2 and
            D > 0 and (D-1) % (2*H) == 0 and kappa in (-1, 1)):
        raise ValueError("invalid input shape")
    if D == 1:
        return None
    M = (D-1)//(2*H)
    generic = cofactor_bound_value(M,H,a,kappa)
    if generic is None or kappa < 0 or a % 5 == 0:
        return generic
    # Q=5, with odd a coprime to 5, is possible only for a power of 3.
    stripped = a
    while stripped % 3 == 0:
        stripped //= 3
    unit = positive_unit_bound(M,H,a)
    return min(generic,max(5,unit) if stripped == 1 else unit)


def positive_unit_bound(M, H, a):
    """Additional upper bound for kappa=+1, 5 not dividing a, and Q != 5."""
    first = 1 + (M-a-1) % (2*a)
    j = ((-M-pow(H,-1,5)-first)*pow(2*a,-1,5)) % 5
    delta = first+2*a*j
    return (M-delta)//(a*(1+2*H*delta))


def cofactor_bound_value(M, H, a, kappa):
    """Pure integer formula (8), without any claim about native divisors."""
    first = 1 + (M-a-1) % (2*a)
    allowed = residue_set(kappa)
    for j in range(5):
        delta = first + 2*a*j
        if H*delta % 10 in allowed:
            return (M-delta)//(a*(1+2*H*delta))
    return None


def floor_dyadic(x, bits):
    unit = 1 << bits
    return Fraction((x.numerator*unit)//x.denominator, unit)


def ceil_dyadic(x, bits):
    return -floor_dyadic(-x, bits)


@lru_cache(maxsize=32)
def log_unit(t, terms):
    """Rational bounds for log(t), 1 <= t <= 2."""
    t = Fraction(t)
    if not (1 <= t <= 2 and isinstance(terms,int) and terms >= 1):
        raise ValueError("invalid reduced logarithm input")
    v = (t-1)/(t+1)
    step = v*v
    power = v
    total = Fraction(0)
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= step
    return total, total + 2*power/((2*terms+1)*(1-step))


def log_interval(x, bits):
    """Outward dyadic enclosure, x a rational at least 1."""
    x = Fraction(x)
    if x < 1 or bits < 2:
        raise ValueError("log enclosure needs x >= 1 and bits >= 2")
    n, d = x.numerator, x.denominator
    exponent = n.bit_length()-d.bit_length()
    if n < (d << exponent):
        exponent -= 1
    unit = Fraction(n, d << exponent)
    terms = 1 + bits//3
    lo2, hi2 = log_unit(Fraction(2), terms)
    lo = exponent*lo2 + log_unit(floor_dyadic(unit,bits), terms)[0]
    hi = exponent*hi2 + log_unit(ceil_dyadic(unit,bits), terms)[1]
    return floor_dyadic(lo,bits), ceil_dyadic(hi,bits)


def weight_denominator_interval(x, bits):
    lo, hi = log_interval(x,bits)
    s_lo, s_hi = 1+lo, 1+hi
    t_lo = 1+log_interval(s_lo,bits)[0]
    t_hi = 1+log_interval(s_hi,bits)[1]
    return s_lo*t_lo**2, s_hi*t_hi**2


def cutoff_comparison(k, a, phi_a, B, bits=48):
    """Compare (7) at a certified upper bound B. phi_a is a supplied exact totient."""
    if (any(type(v) is not int for v in (k,a,phi_a,bits)) or bits < 2 or
            (B is not None and type(B) is not int) or
            k < 2 or a < 1 or a % 2 == 0 or not 1 <= phi_a <= a):
        raise ValueError("invalid k, a or supplied totient")
    if B is None or B < 3:
        return "excluded"
    H = 3**k
    factor = 100*(2304*Fraction(a,phi_a)**2+160)*B*k*a
    k_lo, k_hi = weight_denominator_interval(k,bits)
    a_lo, a_hi = weight_denominator_interval(a,bits)
    lo, hi = log_interval(B,bits)
    if factor*k_hi*a_hi <= H*(1+lo)**2:
        return "excluded"
    if factor*k_lo*a_lo > H*(1+hi)**2:
        return "bound does not exclude"
    return "intervals overlap"


def comparison_controls():
    # Only the inequality in integer variable B. Neither B is taken from a prime.
    tests = [(16,1,1,3), (17,1,1,3)]
    status = [cutoff_comparison(*args) for args in tests]
    assert status == ["bound does not exclude", "excluded"]
    for k,a,phi_a,B in tests:
        for n in (8, 16, 32):
            b_lo, b_hi = log_interval(B,n)
            c_lo, c_hi = log_interval(B,2*n)
            assert b_lo <= c_lo <= c_hi <= b_hi
    nontrivial_a = [cutoff_comparison(k,5,4,5) for k in (20,21)]
    assert nontrivial_a == ["bound does not exclude", "excluded"]
    assert log_interval(1,32) == (0,0)
    assert cutoff_comparison(16,1,1,3,bits=2) == "intervals overlap"
    print(f"strict (10c): a=1,B=3,k=16,17 => {status}; 2-bit overlap retained")
    print(f"strict (10c): a=5,phi=4,B=5,k=20,21 => {nontrivial_a}")


def residue_controls():
    # A finite residue-ring identity. This does not evaluate any new native prime.
    for kappa in (-1, 1):
        allowed = residue_set(kappa)
        assert {r for r in range(10)
                if character5(1+2*r) == kappa**r} == allowed
        # Normalized multiplication for factors 1+2r modulo 20.
        assert all((r+t+2*r*t) % 10 in allowed
                   for r, t in product(allowed, repeat=2))
        for initial in range(10):
            for step in (0, 2, 4, 6, 8):
                screened = [j for j in range(5)
                            if (initial+j*step) % 10 in allowed]
                assert screened == [j for j in range(5)
                                    if (initial+(j+5)*step) % 10 in allowed]
    print("mod 10: both 4-class tables, multiplication and all 100 progression periods")
    count, unit_count = 0, 0
    for k, a, kappa in product(range(2,6), (1,3,5,7,9), (-1,1)):
        H = 3**k
        for base_M in range(1,10*a+1):
            for M in (base_M, base_M+1000*a*H):
                # Compare the integer maximum over two periods of c > 0.
                # Neither M nor c is certified as arising from an actual prime.
                values = [(M-c)//(a*(1+2*H*c)) for c in range(1,20*a+1)
                          if (M-c-a) % (2*a) == 0 and (H*c) % 10 in residue_set(kappa)]
                assert cofactor_bound_value(M,H,a,kappa) == max(values, default=None)
                if kappa == 1 and a % 5 and character5(1+2*H*M) == 1:
                    unit_values = [(M-c)//(a*(1+2*H*c)) for c in range(1,20*a+1)
                                   if (M-c-a) % (2*a) == 0 and (M-c) % 5 and
                                   character5(1+2*H*c) == 1]
                    assert positive_unit_bound(M,H,a) == max(unit_values)
                    unit_count += 1
                count += 1
    assert count == 4000
    assert unit_count == 640
    print("proper-divisor bound: 4000 generic and 640 positive-unit maxima, no primality tests")
    count = 0
    for h,a,M,c in product(range(1,5),range(1,5),range(5),range(5)):
        D, divisor = (1+2*h*M) % 5, (1+2*h*c) % 5
        if character5(D) != 1 or character5(divisor) != 1:
            continue
        formal_p = D*pow(divisor,-1,5) % 5
        q_class = (formal_p-1)*pow(2*h*a,-1,5) % 5
        assert (q_class != 0) == ((c+M+pow(h,-1,5)) % 5 == 0)
        count += 1
    assert count == 64
    print("positive character with 5 not dividing a: 64 residue cases for Q != 5")


if __name__ == "__main__":
    # Tiny arithmetic unit test: U=15, V=-5/9, W=49. No factor search.
    assert half_difference((-3,-5), (1,1)) == 7
    assert half_difference((-3,-5), (-2,1)) == 7
    assert gcd(49,559) == gcd(49,703) == 1
    assert short_cell(2,1,1,-3,-5,1) == short_cell(2,1,1,-3,-5,-1) == (1,1,1)
    assert scalar_cell(2,1,1,-3,-5) == (1,1,1)
    assert short_cell(2,1,1,9,25) == scalar_cell(2,1,1,9,25)
    digit_controls()
    local_controls()
    residue_controls()
    comparison_controls()
    abstract_conductor_control()
    prescribed_lift_control()
    complete_square_control()
    composite_control()
    native_control(86093443, 16, 24212572, 1, -1)
    native_control(411782264189299, 30, 84686327651192, 2, 1)
    if len(sys.argv) == 2:
        reference = run_path(sys.argv[1])
        for p,k in [(86093443,16), (411782264189299,30)]:
            assert reference["is_inert"](p)
            assert reference["periods"](p) == (3**k,3**k)
        print("fibrekit: two supplied inertness and period pairs agree")
    elif len(sys.argv) != 1:
        raise SystemExit("usage: python3 -I W4-R05-S2-verify.py [fibrekit.py]")
    print("PASS")
```

=== RESULT CARD ===
Claim ID: W4-R05-S2
Lane / sub-task / target: A / A4 / D-ARITH
Headline (one sentence): 每个准确中间深度的原生首次出现整数等于一个标量 cyclotomic integer 和一个二次式的 gcd，其两个互素分量按真实离散对数的下一位误差分开并保留全部重数。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): H=3^k，N=3^(s+1)，Λ=H/N。取 r²+2≡0 (mod N)、1+εr≡0 (mod 3) 的唯一标签 0≤r<N，令 Φ_H(w)=w^(2H/3)+w^(H/3)+1，x=b^Λ，y=c^Λ，z=x^r，D(b,c)=gcd(Φ_H(b),y²+yz+z²)。则 D(9,25)=Cε，D(−3,κ5)=gcd(Cε,Φ_H(−3),Φ_H(κ5))。D=E₁E₂，Eᵢ=gcd(Φ_H(b),|y−x^dᵢ|) 两两互素，其中 0≤dᵢ<N 是 r mod 3^s 的提升，满足 (dᵢ²+2)/3^s≡i (mod 3)，i=1,2。每个实际惰性 p∣Cε 的完整 p 部分进入唯一 κ=χ₅(p)，χ₅ 在模 5 的 1、4 类上为 +1，在 2、3 类上为 −1。在认证的带符号分量上，式 (8) 给出指定 a 的全部真素因子的 Q 上界，可对 (10c) 严格补集作一次排除。
Hypotheses / conditions (verbatim): k≥2、1≤s<k 为整数，ε∈{−1,+1}，(b,c)∈{(9,25),(−3,5),(−3,−5)}。Cε 对 ε=+1 取 C*_(k,k−s)，对 ε=−1 取 C*_(k−s,k)。应用 (10c) 时 X=10^7，K≥0、J≥1、λ≥1 为整数，p>X 为惰性素数，ord_p 9=ord_p 25=H，m=(p−1)/(2H)>1，Q=P⁺(m)，a=m/Q，并保留冻结准入条件及其余五行删除。式 (8) 要求 p∣D 且 p<D，D 为指定带符号分量或其已证正因子。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 4548059e32dbbec29cc6bf597bea3591698a380c，Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa，W4-R04-S2 §§2、2.1、7 的定义与 (11a)，§7.2 的待证目标及 §8 两个已点名输入。原件 SHA-256 见本报告 §8，(11a) 的所用部分在 §3.3 自证，无外部定理依赖。
Proof location (section numbers of this report): §§2–3 给出标量 gcd、两个误差位和逐素数幂对接，§4 证明惰性符号，§5 给出 (10c) 排除式，§6 说明两种求值法及有理端点比较。
Most fragile step: 对每个 q∣Φ_H(b)，两个线性项的根在模 q 下已不同，所以赋值只能来自其中一项；反推带符号条件时，平方可逆性仅在已证的 H 次单位根群中使用。
Numerical checks done (what, code location, result): §§7、9 的 Python 标准库程序通过。两个真实输入的 88 个有序格点逐格对照四角商，均在误差位 2 命中且 m=1。模 361 每分支穷举 116964 对任意单位，12 对保留 19²。指定 CRT 验出两个互素非平方自由分量 361 和 1369。另核验 128 层标签、形式循环群、余类、4000 个整分式上界及严格 (10c) 的有理比较。
What this does NOT show: 两个原生控制均在六行后的实际余集之外。未得到中间深度平均 (12)、一般余集预算或 (N)；R04 的质量界保持其待审状态。本卡尚无独立 referee 票或人类审查。
Inputs still missing for the target: 需要随 k 增长的深度范围内，冻结余集真实不同素因子对数质量的有效统一节省，以及相应有限桥段费用。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对固定的 χ₅ 符号和误差位，估计通过 (10c) 严格补集的真实素因子在增长深度范围内的对数质量。
=== END CARD ===
