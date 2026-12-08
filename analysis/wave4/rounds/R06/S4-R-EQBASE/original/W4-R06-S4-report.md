# A303656 · Wave 4 R06 S4 · REF-EQBASE-CORRECTION

## 1. 裁决与适用对象

**ACCEPT WITH CORRECTIONS。** 受审 claim 是 W4-R04-S4，复查对象是 W4-R05-S3 对它的修订。两组大标签的正确配对可以从原文构造式独立恢复，也可以用单位提升判据逐相位确认。整表等号所需的两个相容性条件都能用小素数给出严格反例。R05 将 parity 10 的等号降为区间、将方向问题限定在指定面板并保留全局最小性，是应当保留的修订。本次新增 referee 票数为 0。

**VERIFIED [PROVED]** 审查的量词如下。固定 \(c=(c_1,c_2)\in\{0,1\}^2\)。\(T\) 为有限互异素数集，其中每个 \(p>3,\ p\equiv3\bmod4\)。写 \(m_p=\operatorname{ord}_p9,\ n_p=\operatorname{ord}_p25\)。每个 \(p\) 只有一个 \(z_p\in\mathbb F_p\)，它在所有行、所有相位及所有提升上固定。要求
\[
 z_p\ne0\quad\Longrightarrow\quad m_p\mid315\ \text{或}\ n_p\mid315 .
\]
额外零目标的素数个数可取任意有限值，其阶也须纳入公共模数。取含 315、所有 \(m_p,n_p\) 的公共奇模数 \(L\)。结论是对每一个这样的 \(c,T,z\)，存在一个 \(t\in U(L)\)，使居中点 \((3t,t)\) 在该 parity 上同时避开 \(T\) 中的所有标签。这个 \(t\) 可依赖 \(c,T,z\)。本报告 §6 给出由 R05 的有限输入推出此结论的短证明，并列明哪些输入沿用该记录。

**VERIFIED [FINITE COMPUTATION]** 本槽直接检验的对象是两个 \(p_*\) 标签、六个指名相位、两条射线上的同一张 11 项表、两个小型耦合例，以及 R05 等号条件里已经给出的若干标签。原 R04 的文件顺序、字典中的实际顺序和正文列举相位的顺序是三个不同的事实。这里只需确定后文使用的数学映射。R05-X06 对 S3 所写的是分项 replay；其记录明示没有新增投票或提升整卡状态。

## 2. 原生坐标与一个相位的精确命中判据

**VERIFIED [PROVED]** 令 \(H=(p-1)/2\)，它为奇数。任一非零剩余类乘法置换 \(\mathbb F_p^\times\)，取全体元素乘积得 \(a^{p-1}=1\)。所以 \(9^H=25^H=1\)。在原生坐标中取
\[
 a=3t-c_1/2\bmod m_p,\qquad b=t-c_2/2\bmod n_p .
\]
由于 \(2^{-1}=(H+1)/2\bmod H\)，代回附件 fibrekit 的定义给出
\[
 3^{c_1}9^a+5^{c_2}25^b
 = (3^H)^{c_1}729^t+(5^H)^{c_2}25^t \pmod p.
\]
半平移也可以先在所有 \(m_p\) 的 lcm 和所有 \(n_p\) 的 lcm 上分别做一次，因而得到同一个原生整数对。两个符号都是 \(\pm1\)。

**VERIFIED [PROVED]** 固定 \(v\in U(315)\)。短项的阶整除 315，故在 \(t\equiv v\bmod315\) 上为常数 \(S_v\)；写另一项为 \(e g^t,\ e\ne0\)。令 \(h=\operatorname{ord}_p g,\ d=\gcd(h,315)\)，设 \(X=(z-S_v)/e\)。以下是可提升为公共单位参数的充要条件：
\[
 \operatorname{ord}_p X=h,\qquad X^{h/d}=g^{vh/d}\pmod p. \tag{1}
\]
\(X=0\) 时第一条件失败。证明如下。若 \(X=g^t\) 且 \(t\) 为单位，则 \(X\) 的阶为 \(h\)，第二式由 \(t=v\bmod d\) 得到。反之，\(g^j,\ 0\le j<h\) 是 \(Y^h-1\) 的 \(h\) 个不同根，已经穷尽该多项式在域中的根。故 \(X=g^j\)，精确阶条件等价于 \(\gcd(j,h)=1\)。因 \(g^{h/d}\) 的阶为 \(d\)，第二式等价于 \(j=v\bmod d\)。模 \(h\) 取 \(j\)、模 315 取 \(v\) 可合并：将两同余之差除以 \(d\)，剩下的两个模数互素。所得类在 \(\operatorname{lcm}(h,315)\) 上为单位。扩大到 \(L\) 时，对已出现的素因子自由填高位，新素因子任选非零首位，再用 CRT 合并。单位投影满射且每条纤维大小相同。

**VERIFIED [PROVED]** 式 (1) 判定的是“存在 \(t\equiv v\bmod315\) 命中”，不要求最小整数代表 \(v\) 自身命中。对两个不同低相位，固定同一个 \(z\) 后，命中提升可以各自不同。对同一低相位里的两个素数，若要求它们的命中重叠，就必须用同一个提升。此时两个长项的指数 \(j_i,j_k\) 除了分别通过 (1)，还须在 \(\gcd(h_i,h_k)\) 上相同。逐个素数幂选取精度最高的余类，便证明这个两两相容条件与低相位条件合起来已充分。

**VERIFIED [FINITE COMPUTATION]** 小素数 547 可检验 (1) 两个条件中精确阶的作用。在 00 类、\(v=1\) 取 \(z=143\)。短项 \(729\) 在该相位恒定，长项 \(g=25\) 有阶 273，\(d=21\)。此时 \(X=508=25^{1261}\)，\(1261=1+4\cdot315\) 却是 13 的倍数。故 \(X^{13}=25^{13}=13\bmod547\) 通过相位检验，而 \(X\) 的阶只有 21。所有表示 \(X\) 的指数都等于 0 模 13，因此无单位命中。§7 的第二个失败位置则通过精确阶、败在低相位同余。

## 3. 两个大标签的正配、错配和独立恢复

**FIXABLE [FINITE COMPUTATION]** 写
\[
 p_* =17982707297185911173328698426234220871,\quad
 W_1=(29,134,209,314),\quad W_2=(29,104,209,239).
\]
在 parity 10，\(3^{(p_*-1)/2}=-1\)，所以 \(X_v=25^v-z\)，\(g=729\)。精确阶为
\[
 \operatorname{ord}_{p_*}25=315,\quad
 h=\operatorname{ord}_{p_*}729=999039294288106176296038801457456715,\quad d=105 .
\]
对 \(W_1\cup W_2\) 的六个不同相位、两个指定标签执行 (1)，所得 12 个布尔值如下。每项“命中”都检查精确阶和相位；表只描述这六个相位。

| 指定 \(z_{p_*}\) | 29 | 134 | 209 | 314 | 104 | 239 | 应配 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 5291672781685909325859454413420812982 | 命中 | 命中 | 命中 | 命中 | 空 | 空 | \(W_1\) |
| 17214426203399959042620439502391134065 | 命中 | 空 | 命中 | 空 | 命中 | 命中 | \(W_2\) |

**FALSE [FINITE COMPUTATION]** 若把第二行的 \(z\) 配给 \(W_1\)，取 \(v=134\) 就在必要同余处失败。式 (1) 的左右余数分别为
\[
 8300805014751122383138648400291644122,\qquad
 3552713678800500929355621337890625 .
\]
两次错配在相应四相位内都只命中 29、209。这个反例否定正文中的顺序读法。原 JSON 未随本次输入提供，文件内部是否错配仍无据可判。

**VERIFIED [PROVED]** 还可从 R04 §14 的构造消除标签顺序歧义。令 \(s_j=25^{v_j}\)，从 \(u=(z-s_i)/(z-s_k)\) 解得
\[
 z=s_k+(s_k-s_i)(u-1)^{-1}\pmod{p_*}.
\]
**VERIFIED [FINITE COMPUTATION]** 对 \(W_1\) 取从零起的 \((i,k)=(3,0)\)、\(u=729^{75+315\cdot44240347796}\)；对 \(W_2\) 取 \((0,2)\)、\(u=729^{-75+315\cdot21563890700}\)。直接模幂核对两次 \(u\ne1\) 并依次给出表的第一、第二个标签。分式恢复本身只用两个位置；四个位置全部命中另由 (1) 确认。

**VERIFIED [FINITE COMPUTATION]** 为使一枚素数上的“掩码”和“实际数字”也能分别检查，表中列出正确配对的具体投影。若 \(X=g^j\)，对 \(q=17,31,181\) 比较 \(X^{h/q}\) 与 \((g^{h/q})^k,\ 0\le k<q\)，恰有一个数字相等。没有在大素数域搜索新标签。

| 表 | 低相位（从左到右） | 对应的 \((j\bmod17,j\bmod31,j\bmod181)\) |
|---|---|---|
| \(W_1\) 的标签 | 29，134，209，314 | (10,25,2)，(5,27,5)，(4,26,119)，(15,10,23) |
| \(W_2\) 的标签 | 29，104，209，239 | (3,2,82)，(13,23,103)，(3,12,146)，(8,23,146) |

**VERIFIED [PROVED]** 可定量区分“大标签纠正”和“全表端点”。这里 \(h/105=17\cdot31\cdot181\cdot237693994591\cdot419648690089638199\)，五个因子均为不同素数且与 315 互素。命中一个指定相位时，\(p_*\) 只禁掉上述每个坐标的一个单位数字，所以被禁的条件比例为 \(1/D_*\)，其中
\[
 D_*=\prod_{q\mid h/105}(q-1)=8618224907969312986120551738048000.
\]
固定恰留下 \(W_i\) 的 head 和所有其他标签，把正确的 \(p_*\) 标签换成另外一个。旧标签在四个相位各能挡住至多 \(1/D_*\)，新标签只在两个相位能挡住这么多。与其他条件相交只会减少这些数。按整条单位射线计，幸存率的变化（新减旧）必在
\[
 \left[-\frac{2}{144D_*},\,\frac{4}{144D_*}\right],\qquad
 \frac{4}{144D_*}=\frac1{310256096686895267500339862569728000}.
\]
该上端点小于 \(3.23\times10^{-36}\)。它限于**其他标签完全固定**的替换。§7 中记录的约 \(1.04634\times10^{-13}\) 余量不可能仅由这次替换解释。这一结论只比较两个给定标签，不对未知标签的达到性作判断。

## 4. 为什么单相位极值不能直接成为整表等号

**VERIFIED [PROVED]** 固定 head 表及其幸存低相位集 \(W\)，记 \(s_v(\mathbf z)\) 为给定 tail 表在 \(v\) 中的实际单位避开比例。整条单位射线避开率是 \(\sum_{v\in W}s_v(\mathbf z)/144\)，因为单位投影等纤维。对有限标签空间有
\[
 \min_{\mathbf z}\sum_{v\in W}s_v(\mathbf z)
 \ \ge\ \sum_{v\in W}\min_{\mathbf z_v}s_v(\mathbf z_v).
\]
每一项与其最小值的差非负。因此取等号当且仅当各相位最优表集合有一个公共元素。亦可先为每个 \(p\) 固定一个实际掩码 \(M_p(z_p)=\{v\in W:\text{式 (1) 成立}\}\)。掩码只记录“在本相位有命中”，没有说明各命中删掉的是哪些提升。

### 4.1 跨相位共用标签的代价

**FALSE [FINITE COMPUTATION]** 在 parity 00，按 \(7,11,19,31,43,71,127,211,379,631,883\) 的 head 顺序，固定
\[
 (3,7,13,27,35,44,95,200,32,385,680).
\]
直接计算 144 个单位相位，只剩 58 和 268。再只用 271、1051，每个相位在模 4725 有 15 个单位提升。原生幂和给出：

| \(v\) | 271 可命中的标签 | 1051 可命中的标签 | 实际固定 \((z_{271},z_{1051})=(184,114)\) 后幸存 |
|---:|---|---|---:|
| 58 | 87，184，190 | 114，163，492，599，867 | 8 |
| 268 | 117，133，211 | 114，163，492，599，867 | 12 |

**VERIFIED [PROVED]** 在每一行，15 个提升的标签对恰好一次遍历 \(3\times5\) 个有序对（附录直接验互异）。两个素数均活跃时剩 \((3-1)(5-1)=8\)。271 的两行标签集不交，它至多在其中一行活跃；在另一行，即使 1051 也命中，仍剩 \(3(5-1)=12\)。故对这张给定 head 表，真实最小和恰为 20；逐行重选所得 16 永远达不到。该例已经在两个 tail 的额外数字彼此独立时造成严格差距。

### 4.2 同一相位内共享的 CRT 数字

**FALSE [FINITE COMPUTATION]** 现在固定 parity 11，在三个指名相位 \(62,197,272\) 只看 547、1171。两者读同一个额外模 13 单位数字，取值共 12 种。固定 \(z_{1171}=818\)，把 \(z_{547}=407\) 改为 395。下表逐相位列出真实禁数；空表示没有命中提升。

| \(v\) | 547 用 407 | 547 用 395 | 1171 用 818 | 两项合用的幸存数字数，旧→新 |
|---:|---:|---:|---:|---:|
| 62 | 10 | 2 | 1 | 10→10 |
| 197 | 空 | 空 | 1 | 11→11 |
| 272 | 10 | 2 | 2 | 10→11 |

**VERIFIED [PROVED]** 两个 547 标签在这三个相位的掩码完全相同，1171 的标签也固定。在 272，旧表删两个不同数字，新表两次删同一个数字。真实条件比例由 \(10/12\) 变为 \(11/12\)。只看这三个相位的两项条件，36 个提升的幸存数由 31 变为 32。此反例已足以否定“由实际掩码即可读出实际局部极值”。R05 对整张 35 素数表给出的增量没有在此重新计量。

**VERIFIED [FINITE COMPUTATION]** 可以把这个局部反例补成两张完全显式的小表，直接比较整条射线。取 \(T=\{43,547,1171\}\)，仍在 parity 11。两张表按此顺序分别为 \((16,407,818)\)、\((16,395,818)\)。公共模数可取 \(4095=315\cdot13\)，共有 \(144\cdot12=1728\) 个单位。下表列出各标签在全部相关小周期的命中，左项是 \(t\) 的低余数，右项是 \(t\bmod13\)；head 不读取 13。

| 素数、标签 | 低模数 | （低余数，模 13 数字） |
|---|---:|---|
| 43，16 | 21 | (2，任意) |
| 547，407 | 21 | (20，10) |
| 547，395 | 21 | (2，11)，(20，2) |
| 1171，818 | 45 | (2，2)，(17，1)，(26，9) |

**VERIFIED [PROVED]** 43 删去 \(v=2\bmod21\) 的 12 个单位相位，剩 \(W\) 中 132 个。在这个 **全部** head 幸存集上，两张表的 547 掩码同为 \(v=20\bmod21\)，共 12 个相位。1171 的三个低余数各有 6 个模 315 单位提升，并各与 head 删除集相交一次；这是因为 \(\gcd(21,45)=3,\ \operatorname{lcm}(21,45)=315\)，相关余数都等于 2 模 3。故 1171 在 \(W\) 上读到 15 个相位。旧表的 547 固定数字 10，与 1171 的三个数字皆异；新表的数字 2 只与 1171 的第一行数字重合，重合低相位是 \(20\bmod21,\ 2\bmod45\) 的唯一解 \(272\bmod315\)。因此两张真实表的整射线幸存数分别为
\[
 132\cdot12-12-15=1557,\qquad 132\cdot12-12-15+1=1558 .
\]
这个计数比较在原生定义下只用三枚素数。它直接证明相同的 \(W\) 和相同的 \(M_p(z_p)\subseteq W\) 仍可给出不同的整射线幸存率。相位 272 中，\(t=587\) 是新表的双重命中，三个模值依次为 \((34,395,818)\)。\(t=2792\) 的三个值为 \((34,407,530)\)，它在旧表被 547 命中，在新表同时避开三项。其余相位可能交换被删的具体数字；其幸存数相同。

**VERIFIED [FINITE COMPUTATION]** 还可去掉 head，让两张表在整个 \(U(315)\) 上都有相同掩码。保留 \(z_{1171}=818\)。在 547 上，第一表取 407，第二表取相位 \(20\bmod21\)、数字 \(1\bmod13\) 的真实值：可选 \(t=209\)，得到 \(z_{547}=26\)。直接在 273 的单位中检查，26 的全部命中恰为 \((t\bmod21,t\bmod13)=(20,1)\)。两张表的 547 均恰在 \(v=20\bmod21\) 活跃，因而各命中 12 个完整单位；1171 各命中 18 个。第一表的数字 10 与 1171 的 2、1、9 全异。第二表仅在 \(v=20\bmod21,\ v=17\bmod45\)，即 \(v=62\bmod315\)，与 1171 同读数字 1。其唯一公共提升为 \(t=3212\bmod4095\)。所以两张**两素数全表**分别剩 \(1728-12-18=1698\) 与 \(1728-12-18+1=1699\)。一枚尾素数在给定相位的命中比例由其宽度决定，两枚尾素数已经足以使共享数字改变整射线计数。

### 4.3 整表等号的严格检查

**VERIFIED [PROVED]** 在一个固定相位内，活跃项 \(i\) 的命中是一个单位 CRT 长方体 \(E_i\)，比例记为 \(w_i\)，其读取的额外素数坐标集记为 \(B_i\)。两个长方体互斥，要求至少一个公共坐标上的余数在共用精度不合；在部分坐标上相同仍可互斥。无公共坐标的全部事件只由另一组独立数字决定。对 \(I\) 中的 \(i\)，写 \(J=I\setminus\{i\}\)，\(T_i=\{j\in J:B_j\cap B_i=\varnothing\}\)。若所有有公共坐标的活跃对均互斥，则命中 \(i\) 后只须再避开 \(T_i\)。实际避开率满足
\[
 Z(\varnothing)=1,\qquad Z(I)=Z(J)-w_i Z(T_i). \tag{2}
\]
单相位能采用 (2) 求最小时，其前提是该相位可以安排这种互斥且有相应的真实标签。在 R05 的宽度和支撑模型内，每个坐标的首位可选数至少为读取它的项数。故逐坐标给这些项分配不同首位，就能作这种安排。每个项在这个固定相位独立选一个合适提升的幂和值作标签，因而安排可实现。

**VERIFIED [PROVED]** 对任意真实表写 \(F(I)\) 为实际避开率。因 \(i\) 与 \(T_i\) 所读的全部数字独立，
\[
  F(I)\ge F(J)-w_iF(T_i).
\]
对本模型各子集，R05 宽度的总和 \(\sum w_i<1\) 确保所有 \(F,Z>0\)（§6 的精确算术）。对 \(|I|\) 归纳。沿 \(T_i\subseteq J\) 逐项加入元素，已证的小集合比值相乘得 \(F(J)/F(T_i)\ge Z(J)/Z(T_i)\)。除以上式所需的正分母，得到
\[
 \frac{F(I)}{F(J)}
 \ge 1-w_i\frac{F(T_i)}{F(J)}
 \ge 1-w_i\frac{Z(T_i)}{Z(J)}
 =\frac{Z(I)}{Z(J)}.
\]
空集起步即可。若有共享坐标的两事件 \(i,j\) 实际相交，在二点集上 \(F(\{i,j\})=1-w_i-w_j+\Pr(E_i\cap E_j)>Z(\{i,j\})\)。上述比值归纳说明，加入其余事件后严格性仍在。反向由 (2) 即得等号。因此在所用模型下，真实相位的 \(F(I)=Z(I)\) 当且仅当有公共坐标的每对活跃事件均互斥。

**VERIFIED [PROVED]** 要让掩码下界成为整表极值，须先有一组使总下界取最小的 head 与掩码，再为每个素数选一个同时实现其全部相位要求的标签，最后使每个相位的上述互斥检验通过。反过来，若有一张表满足这三步，逐相位用 (2) 再相加就给达到证书。R04 §13 的论证正文其实已写出只凭掩码得到下界；此次裁决针对的是所声称的全表达到证据。

## 5. 同一张 11 项表为什么给出 54/0

**VERIFIED [FINITE COMPUTATION]** 固定 \(c=00\)，按 §4.1 的 11 个 head 顺序，取另一张表
\[
 (5,9,5,9,21,60,89,97,105,369,729).
\]
逐行代入 \(729^t+25^{st}\bmod p,\ s=1,2\)，只列相应周期的单位命中余数：

| \(p\) | 周期 | \(s=1\) | \(s=2\) |
|---:|---:|---|---|
|7|3|1|2|
|11|5|空|4|
|19|9|空|1|
|31|15|8|13|
|43|21|空|1，19|
|71|35|空|2，6|
|127|21|空|4|
|211|35|空|27|
|379|63|空|31|
|631|105|空|16，104|
|883|63|空|52|

**VERIFIED [PROVED]** 因 \(315=9\cdot5\cdot7\)，单位相位共 \(6\cdot4\cdot6=144\)。第一条射线只删 \(t=1\bmod3\) 的 72 个、\(t=8\bmod15\) 的 18 个单位，两者不交，故剩 54。比如 \(t=2\) 同时避开这 11 项。

**VERIFIED [PROVED]** 第二条射线有一个短的手工覆盖检验。7 已盖 \(t=2\bmod3\)。在另一侧记 \(i=t\bmod9,\ j=t\bmod5,\ k=t\bmod7\)。19 删 \(i=1\)，11、31 删 \(j=4,3\)，43、127 删 \(k=1,5,4\)。剩余是
\[
 i\in\{4,7\},\quad j\in\{1,2\},\quad k\in\{2,3,6\}.
\]
当 \(k=2\)，\(j=1,2\) 分别由 631 的 16 和 71 的 2 盖；当 \(k=6\)，\(j=1,2\) 分别由 71 的 6 和 211 的 27 盖；当 \(k=3\)，\(i=4,7\) 分别由 379 的 31 和 883 的 52 盖。故无单位幸存。直接点数给出恰命中 1、2、3 次的相位数为 79、56、9。两条射线使用完全相同的 \(z_p\)，且 \(25\) 的阶为奇数，平方不改其阶。这就说明相同的有序双阶不能决定覆盖结果。\(t=0\) 在两条射线上均取值 2，所有 11 个标签都与 2 不同；普通全射线和原生二维 torus 均有这个避点。

## 6. 修订的结构结论用到了哪些输入

**VERIFIED [PROVED]** 在主单位射线上，同号两项不能相消。因为 \(729,25\) 都是平方，位于阶为奇数的平方子群中，而 \(-1\) 有阶 2。异号时零值要求 \((729/25)^t=1\)。比值的阶整除 \(L\)，且 \(\gcd(t,L)=1\)，故比值必须为 1。于是 \(p\mid704=2^6\cdot11\)。唯一合资格因子 11 上，\(5^2=3,\ 4^2=5\bmod11\)，两个 Euler 符号在所有 parity 都为正。故任意有限附加零目标均可由同一个公共单位参数避开。若起初只处理非零目标，扩入外部周期时用 §2 的单位提升即可。

**VERIFIED [FINITE COMPUTATION]** 限制“公共单位”有实际后果。\(p=23,c=01,t=11\) 虽满足 \(\gcd(11,315)=1\)，但两项均升成 1 且符号相反，零目标命中。原生 \(p=7,c=01,z=0\) 的 fibre 在 \(3\times3\) 上有 \((0,1),(1,0),(2,2)\) 三点，是一条完整线。另外在 \(p=7,z=3\)，\(t=1\bmod3\) 时 10 类命中，\(t=2\bmod3\) 时 00 类命中；存在避点的 \(t\) 可以随 parity 改变。

**CONDITIONAL** 本段使用的有限前提如下，均取自 R05 §§3–5：① mixed-315 的完整非零供给恰为该报告的 11 个 head 与 24 个 tail；② R05 §4 表中的每项额外坐标支撑 \(B_p\) 与单位宽度 \(D_p\) 正确；③ 对任意固定 head 表，\(U(315)\) 的 head 幸存数按 \(00,01,10,11\) 至少为 \(2,2,4,3\)。本槽没有对供给完备性、全部阶或 head 最优性重新枚举。在这三个前提下可直接从头推导正密度共同提升，无须全表达到证书。任一 tail 在 \(v\) 内至少有一项固定，解另一个长项至多给一个指数类。通过单位和 CRT 条件后，实际命中比例为 \(0\) 或 \(1/D_p\)。用所给 24 个整数精确相加得到
\[
 \sum_p D_p^{-1}
 =\frac{758305492870998758032312917439831377471036420576100459389607}
 {790878501539130082495858840378111427002868701523789334528000}
 <\frac{24}{25}.
\]
对已经固定的同一张表，在任一 head 幸存相位取并集上界，就有超过 \(1/25\) 的提升同时避开**所有** tail。head 命中的相位会失去整个相位。结合零目标论证，即得完整幸存集在 \(U(315)\) 的投影恰为实际 head 幸存集。这给出了 §1 的共同避点。

**CONDITIONAL** 仍取本节①②③。下界 \(1/3\) 也可只用常数和支撑验证。把 1051、24151 在 5 与 23 坐标上归为一组，用并集界剩 \(1-1/5-1/110=87/110\)。547、1171 在模 13 上为一组，剩至少 \(1-2/12=5/6\)。另外七项 271、5167、7603、11971、19531、23311、34651 都各成一组。九组所读坐标互不相交，所以条件于 \(v\) 后事件独立。其合计幸存率至少
\[
 Q_0=\frac23\frac{87}{110}\frac56\frac{39}{40}\frac{179}{180}
 \frac{17}{18}\frac{29}{30}\frac{35}{36}\frac9{10}.
\]
余下十三项里，一项宽度 576，三项至少 3780，九项至少 15720。在原相位单位测度下扣除其无条件损失，得到
\[
 Q_0-\frac1{576}-\frac3{3780}-\frac9{15720}
 =\frac{211607818061}{627492096000}>\frac13.
\]
分组只须各组独立，组内允许重叠。该式验证了同一张表在每个幸存相位的下界。R05 另行求得的精确单相位极小值 \(\rho\) 允许随 \(v\) 选达到表；§4 解释了这些达到表之间的限制。

## 7. parity 10 的区间及仍然缺少的证据

**[FINITE COMPUTATION] R05 记录，本槽只复核指定的局部证据。** 以下 \(\delta_c\) 的分母为公共单位参数群的大小，极小化取该 parity 上的所有合法固定表。允许增添任意有限外部零标签，因单位投影等纤维及 §6 的零保护，比例不变。R05 §8 所记录的结论为
\[
 \delta_{00}=\delta_{01}=A,\quad B\le\delta_{10}\le B+\varepsilon,\quad
 \delta_{11}=C.
\]
为使上下界可直接转录，常数完整写作
\[
\begin{aligned}
 A&=\frac{6874875274731840188590607842634597918346407283563171416247840059494119681267}
 {1075101399460249997875345968220888605818297030773458157998162629382635520000000},\\
 B&=\frac{5400160565466914114253065276170518407016257802867437543792176286556978822751291}
 {359391039248140713575472795090982762516402150287127441387957221822195302400000000},\\
 C&=\frac{1424876550189994347187109116055656973953796863246179604163493386440188431754508559}
 {136185244472428787730865824486476401476215321482135491789943256589157206589440000000},\\
 \varepsilon&=\frac{3040670561242175462782916562476156324066888234090269617941}
 {29059963747279786446688867147789306260887905480301103385977815040000000}.
\end{aligned}
\]
**VERIFIED [FINITE COMPUTATION]** 用整数分数直接比较，\(1.046343\times10^{-13}<\varepsilon<1.046344\times10^{-13}\)。R05 给出的是有理数上界，显示精度没有把 \(\varepsilon\) 变为零。R05 报告其两张近极值表都达到 \(B+\varepsilon\)。R04 的原字典与 R05 独立构造的字典系不同来源，本槽不推断两者逐标签相同。

**VERIFIED [FINITE COMPUTATION]** 在另一个素数 \(p_0=23792163643711\)，两张 R05 表各有一个可指认的失败相位。此处 \(\operatorname{ord}_{p_0}25=63,\ h=\operatorname{ord}_{p_0}729=3965360607285,\ d=105,\ X_v=25^v-z\)。仅对原先给出的两个标签、两个失败位置代入：

| 形状 | 固定 \(z_{p_0}\) | \(v\) | \(X_v^{h/105}\) | 所需 \(729^{vh/105}\) | \(\operatorname{ord}X_v=h\) |
|---|---:|---:|---:|---:|---|
| \(W_1\) | 14405396970711 | 314 | 18111020248886 | 15293510983186 | 否 |
| \(W_2\) | 13696847985780 | 104 | 10571925830787 | 15293510983186 | 是 |

这两项各自否定一处具体的四相位见证。第二行给出只验精确阶仍会误判的实际例子。\(p_0\) 与 §3 成功命中四相位的 \(p_*\) 相差甚远，分工也不同。

**VERIFIED [FINITE COMPUTATION]** R05 §8.6 给出一个更强的归约。其条件之一要求 \(p_0\) 的实际长项指数在每行的模 37 数字避开相邻素数。我们直接用 §2 的判据和不超过 37 个剩余类的数字投影，核对该归约里**给出的**邻居标签。23311 用 7860，169831 在 \(W_1,W_2\) 分别用 57695、103646。所得合并禁集依次为
\[
 W_1:\ \{31,34\},\{3\},\{17,31\},\{3\};\qquad
 W_2:\ \{33,34\},\{26\},\{17,33\},\{26\}.
\]
对四行完整的检验还须有 \(\operatorname{ord}_{p_0}X_v=h\)，并有 \(X_v^{h/105}=729^{vh/105}\)。记 \(a=5078738100479,\ b=15293510983186\)，右端对 \(W_1\) 的次序为 \((a,a,b,b)\)，对 \(W_2\) 为 \((a,b,b,a)\)。若 \(X_v=729^{j_v}\)，则 \(j_v\bmod37\) 还须逐行避开上列禁集。四次检验中 \(z\) 须为同一个数。

另在 34651，给定的两个标签 3015、29373 都只在相位 29 活跃，分别指定模 11 数字 7、3。在 30516557898331，按 R05 给出的五个备选标签顺序，两个可能的逐行模 37 向量为 \((25,2,5,12,14)\) 与 \((9,14,22,36,15)\)。它们在 \(W_1\) 的行序为前、前、后、后，在 \(W_2\) 为前、后、后、前。每一行五个数字互异，且都避开上列对应禁集。

**VERIFIED [PROVED]** 因此，若在 \(p_0\) 给定一个满足四个相位命中及刚性邻居限制的标签，就这组备选而论，每相位至多否决五项中的一项。四个相位合计至多否决四项，可以对所有相位留下同一个备选。在 29 的模 11 数字也可在两个不同数中选一个与之冲突者。这个鸽巢论证给出的是兼容选择的局部充分步骤。对于“所有最优 head 只有这两种形状”“所有最优掩码都强迫所列刚性邻居”“其余整表条件已经由给定字典满足”，本槽沿用 R05 的证据等级，没有重做该报告的必要性穷举或整表计量。

**UNJUSTIFIED [UNRESOLVED]** R05 §8.6 的表述是存在性充要归约。对规定四行的 \(X_v\) 同时满足精确阶、低相位幂同余、共享数字禁集，才是它要求的**同一个** \(z\)。本槽验证了一些具体数据与证明步骤，并没有找到或排除这样的 \(z\)。两张既有见证在 \(p_0\) 的失败只说明这两个标签失败。四个经过独立优化的标签、一个正确的 \(p_*\) 标签、或者一个很短的有理数区间都不能证明 \(\delta_{10}=B\)。

## 8. 各结论登记到什么范围

下表中“R05 记录”表示保留所附修订报告的裁决和原有证据等级。R06 的独立核查覆盖这里逐项写出的范围。

| 步骤或结论 | 判定及证据边界 |
|---|---|
| \(p_*\) 的两组对应、错配反例、构造式 | **FIXABLE [FINITE COMPUTATION]**。正确映射见 §3，直接验证了六个相位。不能仅据正文相位顺序判定外部 JSON 的顺序。 |
| 固定表、共同单位避点、投影恰为 head 幸存集 | **VERIFIED [NEGATIVE STRUCTURAL]**。收窄到 §1 的 mixed-315 模型。由 §6 列出的 R05 有限输入及本报告的逐表论证推出。 |
| 35 项供给、11 head、24 tail，head 最少幸存 \(2,2,4,3\)，单相位 \(\rho>1/3\) | **[FINITE COMPUTATION] R05 记录**。本槽另核了宽度表的标量下界，未重放供给完备性与精确极值的搜索。 |
| 最小正步长 315 与最小 \(315\) 倍数 \(K=7307490017137950364725\) | **[FINITE COMPUTATION] R05 记录**。前者指固定低相位和非零标签，单位命中至多给一个不同原生值对；后者指每个 head 幸存相位中存在一个模 \(K\) 的单位类，其所有更高单位提升均安全。二者都不是选取普通整数见证的最小值。 |
| 同一张表，00 类的 54/0 | **VERIFIED [FINITE COMPUTATION]**。两条射线都用 \(t\in U(315)\)，按各周期提升；直接算数并对照原生 fibre，§5 还有手工覆盖证明。 |
| \(A,A,[B,B+\varepsilon],C\) | **[FINITE COMPUTATION] R05 记录**。本槽独立核对区间的舍入方向、两处具体失败以及共享数字条件。完整整数下界树与三类达到表未重新计量。 |
| 明列的 33 个方向，每方向 \(t=\pm2^j,\ 0\le j\le7\)，共 528 个编号点 | **[FINITE COMPUTATION] R05 记录**。在这个固定面板上，四类最少幸存数为 \(117,175,169,116\)。只对 R04 明定的点和编号陈述，不为 R01 的原始方向文件作身份认证。 |
| 对该面板选四类通用的方向与点 | **[FINITE COMPUTATION] R05 记录**。方向数 \(d_{\min}\) 的范围为 \(6\le d_{\min}\le7\)。指定的七方向 102 点名单四类通用；删去其中任一点后，余下 101 点在 00 类可被一张表盖住。 |
| 最少恰为七方向；用七方向时 102 点基数最小 | **UNJUSTIFIED [UNRESOLVED]**。逐点删除检验只涉及那份具体名单的真子集。另选 101 个点或更换方向所产生的名单均不在这种检验内。这里没有搜索六方向，也没有扩展面板。 |
| 项目目标 | **[UNRESOLVED]**。固定 mixed-315 子题的限制继续有效。一般 EQBASE、(N) 和 A303656 继续开放。 |

**VERIFIED [PROVED]** 完整射线的参数可以依表在全部公共单位中选。方向面板的参数只能从预列的 16 个普通整数中选。故一条完整射线普遍存在避点，与需要多条面板方向才能提供某个预列避点相容。面板“通用”表示同一份点名单适用于四种 parity，每张表和每个 parity 的具体幸存点可变。给一个 parity 中的一条射线找出覆盖，不能据此推出第二个 parity、整个二维类或 genuine zero。

## 9. 陷阱、来源和可复核边界

| 项目 | 在本报告中的检查 |
|---|---|
| P-z0 | **VERIFIED [PROVED]**。§6 在共同单位射线上证明零保护；\(p=7\) 的完整原生零线得以保留。 |
| P-proj | **VERIFIED [FINITE COMPUTATION]**。附件原生 fibre 对 \(p=19,c=00,z=2\) 给出 5 个点；双坐标模 3 投影有 4 点，而 \(a=b=2\bmod3\) 的块有 2 点。§6 的投影等式逐相位证明存在共同提升。 |
| 固定标签、共同避点、统一性 | **VERIFIED [PROVED]**。每个 \(p\) 的标签先于 \(t\) 固定。§4.1 排除逐相位重选，§4.2 排除把掩码等同于完整命中事件。§6 的下界在给定相位上同时避开全表。 |
| 有效性、Proposition H、single-class converse | **VERIFIED [PROVED]**。这里使用有限供给上的显式宽度和有限单位群；没有把截断的解析尾界接到数值 head。所有覆盖与极值均注明定义域，推理未使用 P1 的单类逆向。 |
| 版本与来源 | 所附 dossier §2 和 fibrekit 是原生定义的来源，对应 ACP 指针 4548059e32dbbec29cc6bf597bea3591698a380c；冻结背景为 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa。相关数学来源为所附 R04 §§2、5、6、7、12–14，R05 §§2–5、7–10 及两张卡，X06 仅采用它对 S3 的分项说明。|
| 外部引文 | 本次修订的算术与耦合证明均已在文内给出。R05 §8.5 引 Laigle-Chapuy, Thm 2.4 估计另一组三相位共同标签的数量；这个数量未进入本次证明。该引文及 Crocker、Platt–Trudgian、A303637 的历史来源在本槽为 UNVERIFIED。没有进行外部查询。 |
| 附件边界 | R04 原始字典与 ZIP、R05 所述完整 verifier 和 certificate JSON、R01 原方向字节均不在本次九个输入文件中。故对这些字节的身份及整卡极值保留其原记录。没有咨询另一位 referee，没有对外联络、GitHub 写入、其他轮次或槽位工作。 |

**VERIFIED [PROVED]** 附录的素性与阶检验只用整数。对待证数 \(n\)，给出 \(n-1\) 的完整分解以及一个 \(a\)，使 \(a^{n-1}=1\bmod n\)，且每个不同素因子 \(q\mid n-1\) 均满足 \(\gcd(a^{(n-1)/q}-1,n)=1\)。对任意素因子 \(\ell\mid n\)，\(a\bmod\ell\) 的阶整除 \(n-1\) 而不整除每个 \((n-1)/q\)，故其阶为 \(n-1\)；又整除 \(\ell-1\)，推出 \(\ell=n\)。较小因子递归认证，末端只试除到整数平方根。对已证素数上的精确阶 \(h\) 则验 \(x^h=1\) 及所有 \(q\mid h\) 的 \(x^{h/q}\ne1\)。特别是 \(p_*\) 超出了附件 fibrekit 所声明的 Miller–Rabin 确定性范围，本槽直接给素性证书。

**VERIFIED [FINITE COMPUTATION]** 文件 W4-R06-S4-check.py 与附录内容相同。复核命令如下。省去末尾路径可独立运行主体；加上原附件可以额外从其真实 fibre 点集重算两条射线及两项陷阱对照。没有枚举任一大素数的标签域。附录的模 11、13、17、31、37、181 短循环只读出已给标签的数字。

~~~sh
python3 -IBS W4-R06-S4-check.py 'fibrekit(20261208-002011).py'
~~~

## 10. 时间记录与交付

首个本槽 UTC 时钟读数为 2026-12-08 00:20:45，最终数学核验结束于同日 00:35:54，两次读数相隔 **15 分 9 秒**。最后一次带原版 fibrekit 的独立进程返回 PASS，单调时钟耗时 0.088 秒。经过时间包括阅读、推导、编写检验器和报告；不能据此逐秒认证思考时间。**实际未达到所请求的 90 分钟。** 本槽只作指定修订以及小型对照，没有以等待、广泛重放或端点搜索补足时长。未观察到可验证的平台硬时限。完整原始 JSON 和面板证书未随此次任务提供，故原字典字节与整卡复验未予认证。

本报告给出的是 AI 对冻结材料的修订复核，尚无人类数学家审阅。附录代码只依赖 Python 标准库。可选原版 fibrekit 的 SHA-256 为 ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674。附录独立脚本的 SHA-256 为 a301005bae35cd7702811d72c480654f15a71a72b1cf5bc27d0a4dda5de6ac48。

## 附录 A　完整独立核验程序

~~~python
"""Tiny exact controls for W4-R06-S4. Python 3.9+. An optional argument
is the path to the supplied fibrekit.py. Run without -O (assertions on).
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm, prod
from runpy import run_path
import sys

P = 17982707297185911173328698426234220871
Q = 23792163643711
W1 = (29, 134, 209, 314)
W2 = (29, 104, 209, 239)
Z1 = 5291672781685909325859454413420812982
Z2 = 17214426203399959042620439502391134065
HEAD = (7, 11, 19, 31, 43, 71, 127, 211, 379, 631, 883)
LITERAL_TABLE = (5, 9, 5, 9, 21, 60, 89, 97, 105, 369, 729)
UNITS = tuple(t for t in range(315) if gcd(t, 315) == 1)

# Each row contains a witness and the full factor list of n-1, with multiplicity.
CERT = {
    23311: (3, (2, 3, 3, 5, 7, 37)),
    34651: (2, (2, 3, 3, 5, 5, 7, 11)),
    169831: (7, (2, 3, 3, 3, 5, 17, 37)),
    178093: (2, (2, 2, 3, 3, 3, 17, 97)),
    30516557898331: (7, (2, 3, 3, 5, 7, 37, 7351, 178093)),
    35951: (11, (2, 5, 5, 719)),
    327673: (5, (2, 2, 2, 3, 3, 3, 37, 41)),
    609471781: (2, (2, 2, 3, 5, 31, 327673)),
    6529763711: (7, (2, 5, 23, 43, 283, 2333)),
    52238109689: (3, (2, 2, 2, 6529763711)),
    237693994591: (3, (2, 3, 5, 13, 609471781)),
    Q: (3, (2, 3, 3, 5, 7, 11, 29, 37, 89, 35951)),
    419648690089638199: (3, (2, 3, 3, 7, 103, 619, 52238109689)),
    P: (19, (2, 3, 3, 3, 5, 7, 17, 31, 181, 237693994591, 419648690089638199)),
}


@lru_cache(None)
def certify(n):
    if n not in CERT:
        assert 2 <= n < 10000 and all(n % k for k in range(2, isqrt(n) + 1))
        return
    a, factors = CERT[n]
    assert prod(factors) == n - 1 and pow(a, n - 1, n) == 1
    for q in set(factors):
        certify(q)
        assert gcd(pow(a, (n - 1) // q, n) - 1, n) == 1


def exact_order(x, h, p):
    """p in CERT has already been certified. h is a proposed divisor of p-1."""
    assert (p - 1) % h == 0
    return (pow(x, h, p) == 1 and all(pow(x, h // q, p) != 1
            for q in set(CERT[p][1]) if h % q == 0))


def residue(z, v, p, h):
    x = (pow(25, v, p) - z) % p
    m = h // gcd(h, 315)
    return x, pow(x, m, p), pow(729, v*m, p)


def check_pairing():
    certify(P)
    h = 999039294288106176296038801457456715
    assert P % 4 == 3 and pow(3, (P-1)//2, P) == P-1
    assert exact_order(729, h, P) and exact_order(25, 315, P)
    assert gcd(h, 315) == 105
    for W, i, k, exponent, z in (
        (W1, 3, 0, 75 + 315*44240347796, Z1),
        (W2, 0, 2, -75 + 315*21563890700, Z2),
    ):
        u = pow(729, exponent, P)
        si, sk = pow(25, W[i], P), pow(25, W[k], P)
        assert u != 1 and (sk + (sk-si)*pow(u-1, -1, P)) % P == z

    allowed = sorted(set(W1) | set(W2))
    shared = (17, 31, 181)
    expected_digits = {
        Z1: ((10,25,2), (5,27,5), (4,26,119), (15,10,23)),
        Z2: ((3,2,82), (13,23,103), (3,12,146), (8,23,146)),
    }
    for z, W in ((Z1, W1), (Z2, W2)):
        hits = set()
        digits = {}
        for v in allowed:
            x, lhs, rhs = residue(z, v, P, h)
            if exact_order(x, h, P) and lhs == rhs:
                hits.add(v)
                row = []
                for q in shared:
                    root = pow(729, h//q, P)
                    target = pow(x, h//q, P)
                    choices = [k for k in range(q) if pow(root, k, P) == target]
                    assert len(choices) == 1
                    row.append(choices[0])
                digits[v] = tuple(row)
        assert hits == set(W)
        assert tuple(digits[v] for v in W) == expected_digits[z]
        print("p* fixed label", z, "W1/W2 hits", sorted(hits & set(W1)),
              sorted(hits & set(W2)), "digits in own W", [digits[v] for v in W])
    _, lhs, rhs = residue(Z2, 134, P, h)
    assert (lhs, rhs) == (8300805014751122383138648400291644122,
                          3552713678800500929355621337890625)
    extra = (*shared, 237693994591, 419648690089638199)
    assert h == 105 * prod(extra) and gcd(315, prod(extra)) == 1
    width = prod(q-1 for q in extra)
    assert Fraction(4, len(UNITS)*width) == Fraction(1, 310256096686895267500339862569728000)
    print("crossed v=134", lhs, rhs, "p* unit width", width)


def native(p, c, t, s=1):
    # (p-1)/2 is odd and is a multiple of both native orders.
    H = (p - 1)//2
    half = (H + 1)//2
    u = (3*t - c[0]*half) % H
    v = (s*t - c[1]*half) % H
    return (3**c[0]*pow(9, u, p) + 5**c[1]*pow(25, v, p)) % p


def check_head_and_coupling(ref):
    for p in (*HEAD, 23, 271, 547, 1051, 1171):
        certify(p)
    assert len(UNITS) == 144
    for s, expected in ((1, {0:54, 1:90}), (2, {1:79, 2:56, 3:9})):
        freq = Counter()
        for t in UNITS:
            n = sum(native(p, (0,0), t, s) == z for p, z in zip(HEAD, LITERAL_TABLE))
            freq[n] += 1
        assert dict(freq) == expected
        if ref:
            counts = Counter()
            events = [(set(ref['fibre'](p, (0,0), z)), *ref['periods'](p))
                      for p, z in zip(HEAD, LITERAL_TABLE)]
            for t in UNITS:
                counts[sum(((3*t) % a, (s*t) % b) in f for f, a, b in events)] += 1
            assert counts == freq
        print("s, hit multiplicities", s, sorted(freq.items()))
    assert all(native(p, (0,0), 2) != z for p, z in zip(HEAD, LITERAL_TABLE))
    z_head = (3,7,13,27,35,44,95,200,32,385,680)
    W = [t for t in UNITS if all(native(p, (0,0), t) != z for p, z in zip(HEAD, z_head))]
    assert W == [58,268]
    # All 15 lifts in each specified phase; no other head dictionaries.
    lift_counts = []
    for v, labels in zip(W, ({87,184,190}, {117,133,211})):
        pairs = [(native(271,(0,0),t), native(1051,(0,0),t))
                 for t in range(v,4725,315) if gcd(t,4725) == 1]
        assert len(pairs) == len(set(pairs)) == 15
        assert {a for a,b in pairs} == labels
        assert {b for a,b in pairs} == {114,163,492,599,867}
        lift_counts.append(sum(a != 184 and b != 114 for a,b in pairs))
    assert lift_counts == [8,12]
    print("two phases, fixed tail labels (184,114)", W, lift_counts)

    for v, expected in ((62,((10,), (2,), (1,))), (197,((), (), (1,))),
                        (272,((10,), (2,), (2,)))):
        rows = tuple(tuple(t % 13 for t in range(v, 4095, 315) if gcd(t,4095) == 1
                           and native(p,(1,1),t) == z)
                     for p,z in ((547,407), (547,395), (1171,818)))
        assert rows == expected
        print("v, forbidden mod 13 for 407/395/818", v, rows)
    for p in (547,1171):
        assert pow(729,4095,p) == pow(25,4095,p) == 1
    for p in (271,1051):
        assert pow(729,4725,p) == pow(25,4725,p) == 1
    for p in HEAD:
        assert pow(729,315,p) == pow(25,315,p) == 1

    assert all(native(p,(0,0),0,2) == 2 != z for p,z in zip(HEAD,LITERAL_TABLE))
    assert native(7,(1,0),1) == native(7,(0,0),2) == 3
    # Residues used in the by-hand proof of 54/0. Each local period divides 315.
    periods = (3,5,9,15,21,35,21,35,63,105,63)
    expect1 = ((1,),(),(),(8,),(),(),(),(),(),(),())
    expect2 = ((2,),(4,),(1,),(13,),(1,19),(2,6),(4,),(27,),(31,),(16,104),(52,))
    for s, expected in ((1,expect1),(2,expect2)):
        for p,z,h,rows in zip(HEAD,LITERAL_TABLE,periods,expected):
            assert 315%h == 0 and pow(729,h,p) == pow(25,s*h,p) == 1
            assert tuple(t for t in range(h) if gcd(t,h) == 1
                         and native(p,(0,0),t,s) == z) == rows
    assert gcd(11,315) == 1 and native(23,(0,1),11) == 0
    if ref:
        assert set(ref['fibre'](7,(0,1),0)) == {(0,1),(1,0),(2,2)}
        fibre = ref['fibre'](19,(0,0),2)
        assert len(fibre) == 5 and len({(a%3,b%3) for a,b in fibre}) == 4
        assert sum(a%3 == b%3 == 2 for a,b in fibre) == 2




def check_three_prime_tables():
    # The only period-sized tests below have moduli 21, 273, 585.
    def phase_digits(p, z, low):
        period = 13*low
        assert pow(729,period,p) == pow(25,period,p) == 1
        rows = {}
        for t in range(period):
            if gcd(t,period) == 1 and native(p,(1,1),t) == z:
                rows.setdefault(t%low,set()).add(t%13)
        return rows

    assert pow(729,21,43) == pow(25,21,43) == 1
    assert [t for t in range(21) if gcd(t,21) == 1 and native(43,(1,1),t) == 16] == [2]
    before, after = phase_digits(547,407,21), phase_digits(547,395,21)
    other = phase_digits(1171,818,45)
    assert before == {20:{10}} and after == {2:{11},20:{2}}
    assert other == {2:{2},17:{1},26:{9}}
    W = [v for v in UNITS if v%21 != 2]
    counts = []
    for row in (before, after):
        blocked = [row.get(v%21,set()) | other.get(v%45,set()) for v in W]
        counts.append(sum(12-len(digits) for digits in blocked))
    assert len(W) == 132 and counts == [1557,1558]
    assert native(547,(1,1),209) == 26 and phase_digits(547,26,21) == {20:{1}}
    for z, expected_count in ((407,1698),(26,1699)):
        event = phase_digits(547,z,21)
        assert set(event) == {20}
        assert sum(12-len(event.get(v%21,set()) | other.get(v%45,set()))
                   for v in UNITS) == expected_count
    assert (native(547,(1,1),3212),native(1171,(1,1),3212)) == (26,818)
    assert gcd(3212,4095) == 1 and 3212%315 == 62
    print("two-prime tables: identical masks on all 144 phases, survivors 1698/1699")
    assert [v for v in W if after.get(v%21,set()) & other.get(v%45,set())] == [272]
    assert not any(before.get(v%21,set()) & other.get(v%45,set()) for v in W)
    for p in (43,547,1171):
        assert pow(9,4095,p) == pow(25,4095,p) == 1
    for t, values in ((587,(34,395,818)), (2792,(34,407,530))):
        assert gcd(t,4095) == 1 and t%315 == 272
        assert tuple(native(p,(1,1),t) for p in (43,547,1171)) == values
    print("three-prime fixed tables: identical masks on W, true survivors", counts, "out of 1728")

    # A small nonunit hit that passes the phase-power equation at v=1.
    p, h, v = 547, 273, 1
    assert pow(25,h,p) == 1 and all(pow(25,h//q,p) != 1 for q in (3,7,13))
    assert pow(729,7,p) == 1
    x = pow(25,1261,p)
    assert (729+x)%p == 143 and gcd(1261,h) == 13
    assert pow(x,13,p) == pow(25,13,p) == 13 and pow(x,21,p) == 1
    print("z=143 passes phase power test but fails exact order in the v=1 fibre")


def check_named_neighbours():
    # Fixed R05 labels only. Project to one small coordinate. No trial label at Q.
    def digit(p, g, h, q, z, v):
        certify(p)
        assert exact_order(g,h,p) and pow(3,(p-1)//2,p) == p-1
        if g == 729:
            assert pow(25,315,p) == 1
            x = (pow(25,v,p)-z) % p
        else:
            assert g == 25 and pow(729,315,p) == 1
            x = (z+pow(729,v,p)) % p
        m = h//gcd(h,315)
        if not exact_order(x,h,p) or pow(x,m,p) != pow(g,v*m,p):
            return None
        root, target = pow(g,h//q,p), pow(x,h//q,p)
        digits = [k for k in range(q) if pow(root,k,p) == target]
        assert len(digits) == 1
        return digits[0]

    spare = (5262956928906,14232603128720,5572342457803,21146140123425,11616137225360)
    for W, rigid, expected in (
        (W1,57695,({31,34},{3},{17,31},{3})),
        (W2,103646,({33,34},{26},{17,33},{26})),
    ):
        for v, excluded in zip(W,expected):
            d1 = digit(23311,729,3885,37,7860,v)
            d2 = digit(169831,729,3145,37,rigid,v)
            assert {d1,d2} - {None} == excluded
            d11 = [digit(34651,729,231,11,z,v) for z in (3015,29373)]
            assert d11 == ([7,3] if v == 29 else [None,None])
            d37 = [digit(30516557898331,25,5086092983055,37,z,v) for z in spare]
            assert len(set(d37)) == 5 and None not in d37 and set(d37).isdisjoint(excluded)
            print("named-neighbour digits", v, sorted(excluded), d11, d37)



def check_scalar_bounds():
    # R05 section 4 widths as inputs: arithmetic only, no supply recomputation.
    widths = (3,12,5,12,40,180,18,30,36,110,10,576,
              4176,3780,7920,16128,15720,112302,13418496,35742720,
              31889088000,45312268920,47123143200,8618224907969312986120551738048000)
    lost = sum(Fraction(1,d) for d in widths)
    assert lost == Fraction(758305492870998758032312917439831377471036420576100459389607,
                            790878501539130082495858840378111427002868701523789334528000)
    assert lost < Fraction(24,25)
    # The recorded digit supports of the nine indicated groups are disjoint.
    subtotal = prod((Fraction(2,3),Fraction(87,110),Fraction(5,6),Fraction(39,40),
                     Fraction(179,180),Fraction(17,18),Fraction(29,30),
                     Fraction(35,36),Fraction(9,10)))
    bad = Fraction(1,576) + Fraction(3,3780) + Fraction(9,15720)
    assert subtotal-bad == Fraction(211607818061,627492096000) > Fraction(1,3)
    print("R05 width inputs: sum < 24/25; grouped lower bound", subtotal-bad)


def check_reported_witness_failures():
    certify(Q)
    h = 3965360607285
    assert Q % 4 == 3 and pow(3,(Q-1)//2,Q) == Q-1
    assert exact_order(729,h,Q) and exact_order(25,63,Q) and gcd(h,315) == 105
    a, b = 5078738100479, 15293510983186
    for W, rhs in ((W1,(a,a,b,b)),(W2,(a,b,b,a))):
        assert tuple(pow(729,v*(h//105),Q) for v in W) == rhs
    for z,v,value,full_order in (
        (14405396970711,314,18111020248886,False),
        (13696847985780,104,10571925830787,True),
    ):
        x,lhs,rhs = residue(z,v,Q,h)
        assert lhs == value and rhs == 15293510983186 and lhs != rhs
        assert exact_order(x,h,Q) == full_order
        print("Q, submitted label only", z, v, lhs, rhs, full_order)
    gap = Fraction(3040670561242175462782916562476156324066888234090269617941,
                   29059963747279786446688867147789306260887905480301103385977815040000000)
    assert Fraction(1046343,10**19) < gap < Fraction(1046344,10**19)
    print("reported rational gap strictly between 1.046343e-13 and 1.046344e-13")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O; this verifier uses assertions.")
    if len(sys.argv) > 2:
        raise SystemExit("Pass at most the path to the supplied fibrekit.py.")
    reference = run_path(sys.argv[1]) if len(sys.argv) == 2 else None
    check_pairing()
    check_head_and_coupling(reference)
    check_three_prime_tables()
    check_named_neighbours()
    check_scalar_bounds()
    check_reported_witness_failures()
    print("PASS", "with supplied fibrekit" if reference else "standalone")
~~~

=== REFEREE CARD ===
Claim ID / target: W4-R04-S4 / EQBASE（fixed mixed-315，R05-S3 修订）
Referee number: 1 of 1 的 correction check（W4-R06-S4，复核原 W4-R05-S3 裁决，新增票数 0）
Verdict: ACCEPT WITH CORRECTIONS
Corrected statement (if any): 固定 c∈{0,1}² 及有限互异素数 p>3、p≡3 mod 4，每个 p 在所有行、相位和提升上共用一个 z_p。若 z_p≠0 时 ord_p(9)|315 或 ord_p(25)|315，则居中射线 (3t,t) 在含 315 和全部相关原生阶的公共奇模数上有同时避开全表的单位 t，允许任意有限附加零目标。10 类在 p*=17982707297185911173328698426234220871 的正确对应为 {29,134,209,314}→5291672781685909325859454413420812982，{29,104,209,239}→17214426203399959042620439502391134065。R05 所记录的整射线范围为 δ00=δ01=A、δ11=C、B≤δ10≤B+ε，ε 是本报告 §7 的精确正分数。R05 所记录的指定 528 个编号点极值为 117/175/169/116，指定面板的通用方向数为 6 至 7，指定七方向 102 点名单按包含极小。整表极值和面板证书未在本槽广泛重放。
Most dangerous step: 把逐相位最小值之和当成一张固定表的达到值。每个 p 须用同一个真实标签实现跨相位掩码，每个相位中有共享数字的活跃事件还须实际互斥，才能采用相应的局部等号。
Steps marked FALSE or UNJUSTIFIED (list): FALSE：两个大标签按 R04 §13 的相位列序交叉配对；逐相位重选标签能自动拼成整表；仅凭相位掩码可判定达到局部极小值。UNJUSTIFIED：δ10=B、全局最少恰为七个指定方向、恰用七方向时 102 点为全局最少，以及原 JSON 或 R01 原方向文件的字节内容。一般 EQBASE、(N)、A303656 均开放。
Numerical tests run (what, result): 两个 p* 标签在六个指定相位上的 12 个精确阶与相位联合判定，正确配对 4/4，交叉均仅 29、209；两式反解标签及 134 的失败余数通过。固定 11-head 表在 144 单位相位留 54/0；双相位各 15 个提升给出 8+12=20；547/1171 的模 13 重合在 272 得到 11/12。固定三项表 (43,547,1171) 在相同 head 幸存集和相同掩码下，整射线分别剩 1557/1728、1558/1728；两素数表在全部 144 相位掩码相同时也可剩 1698/1728、1699/1728。另核对 R05 已给邻居的模 11、37 数字及 23792163643711 上两个指名失败位置。代码见报告附录。
Citations not verified: 本次结论没有外部定理依赖。Laigle-Chapuy Thm 2.4（R05 §8.5 的另一个计数）、Crocker、Platt–Trudgian、A303637 的历史来源未在本槽外查。未认证未附的原字典、ZIP 和面板证书。
=== END CARD ===
