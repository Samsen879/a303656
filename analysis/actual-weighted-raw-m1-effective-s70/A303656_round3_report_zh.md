# A303656 第三轮网页 Pro：实际阈值加权二阶与更早整窗起点

## 1. 本轮冻结的实际整数结论

令
\[
\mathcal E=\{n\in\mathbb Z_{>0}:\nexists(a,b,c,d)\in\mathbb Z_{\ge0}^4,
\ n=a^2+b^2+3^c+5^d\},\qquad
N(X)=\lfloor2X\rfloor-\lfloor X\rfloor.
\]

**定理 A（本轮最早冻结起点）。对每一个实数 \(X\ge2^{2^{70}}\)，**
\[
\boxed{\frac{\#(\mathcal E\cap(X,2X])}{N(X)}
<\frac{224202350191918}{10^{18}}
=224.202350191918\ \mathrm{ppm}.}
\]

**定理 B（较简洁的参考模数、较紧的率）。对每一个实数 \(X\ge2^{2^{71}}\)，**
\[
\boxed{\frac{\#(\mathcal E\cap(X,2X])}{N(X)}
<\frac{224202254723318}{10^{18}}
=224.202254723318\ \mathrm{ppm}.}
\]

这里的量词包括所有实数窗起点，不限于双指数端点或整数 X。分母始终是真实窗内整数个数。
这两个结论是本轮新证明的充分起点与异常率上界；不是这些范围的逐整数枚举，不证明原逐点猜想，也不声称起点最优。

| 结果 | 对每个实数 X 的充分起点 | 严格 ppm 上界 |
|---|---:|---:|
| 输入 #2138 | \(2^{2^{76}}\) | 224.202358692674 |
| 输入 #2138 的较紧率 | \(2^{2^{77}}\) | 224.202201611838 |
| 本轮定理 A | \(2^{2^{70}}\) | 224.202350191918 |
| 本轮定理 B | \(2^{2^{71}}\) | 224.202254723318 |

定理 A 将原 s=76 的充分起点降到 s=70；比较的是 log₂X 的 64 倍缩小。它没有压过原 s=77 的较紧率，表中分别保留两种比较。

本轮另证了 s=75、73、72 及一个 \(2^{7\cdot2^{68}}\) 的中间门，作为独立退路保存在研究包中。它们不参与定理 A 的逻辑循环。

## 2. 冻结输入、来源与审计边界

仓库：[Samsen879/a303656](https://github.com/Samsen879/a303656)。用户冻结 main 为
`21ca85cc4eb2058ea165ceedabeb60425532a54d`。本轮只读项目与公开数学资料，没有写仓库、创建 Space 或向他人发送消息。

历史证明按固定提交读取：

- #2138 head `458c0ea6592372d48ed285001cd9a1515aab6ecf`：真实窗口、完整尾、适应阈值、原 s=76 门。
- #2057 head `44316a4502ed45df8908caa74749ac0c0664dcf1`：真实标签归一化、完整模数前缀、格点端点、任意有限惯性集合的低头。
- #166 head `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`：原生删除账本、私有新数字与 pencil 几何支持。

原始两个 gzip 的 SHA256：

```text
sf35803_extension_certificate.json.gz
3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540
sf35803_rows.json.gz
e15f502ab1335979a25f939ef2f7083418e8b72d54478dc83e3533a13dbd5a28
```

完整物理赢家直方图的规范串 SHA256：

```text
265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0
```

本轮没有把摘要中的强矩当作现成文件使用：#2138 文本提到的部分联合块材料在其固定 head 未附带，因此从 #166 的实际账本和重新生成的物理直方图重建。哈希用于认证输入身份；原生几何 checker 也实际复跑通过全部 3802 行。

两个“1914”指不同素数集合：扩展矩账本有 1914 个惯性行，包含 35803、不含 3；Gaussian 低核取不超过 35801 的 1914 个惯性素数，包含 3、不含 35803。扩展矩最后通过条件 Jensen 返回 Y=35801。

公开解析输入为 Rosser–Schoenfeld 的显式 Mertens/素数函数界、Bennett–Martin–O'Bryant–Rechnitzer 的模 4 素数界、Cochrane–Pinner 的显式子群加法能量界，以及 Selberg 的一致 3/16 谱隙。新算术、加权接口、格点高度求和和常数付款在本包内证明。

## 3. 实际整数对象与原生概率空间

定理 A 固定 \(\eta=99/100\)，写 \(C=\log X\)、\(c=\eta C\)。标签对数长度 c 与后文 Euler 上界 \(C_\star\) 是不同参数。取实际整数矩形
\[
L_j=\left\lfloor\frac{\log(X^\eta/4)}{\log j}\right\rfloor+1,
\quad j=3,5,\qquad M_X=L_3L_5.
\]
标签多重集为 \(\mathscr S_X=\{3^u+5^v:0\le u<L_3,0\le v<L_5\}\)，保留重复值。定义
\[
Y_X(n)=\frac1{\pi M_X}\sum_{s\in\mathscr S_X}r_2(n-s).
\]
标签不超过 \(X^\eta/2\le X/2\)，故原异常事件包含于 \(Y_X=0\)。有符号有序的 Gaussian 重数只用于这个包含关系，没有与 Boolean 表示率混同。

对每个模数 V，令
\[
\nu_V(x)=V^{-1}\#\{(a,b)\bmod V:a^2+b^2=x\},\quad
J_V=\mu_{X,V}*\nu_V,\quad H_V=P_V*\nu_V.
\]
\(\mu\) 是同一实际有限矩形的分布；\(P\) 是两根原始指数各自的最终全周期分布。在所有素数坐标上始终共享原来的两个指数。目标 CRT 坐标的独立性与指数坐标的共享是两件不同的事，证明没有替换后者。有限周期函数的 E 表示共同周期上的均匀平均，p-adic 极限使用相容的 Haar 平均。

## 4. 真正依赖实际阈值形状的 weighted raw 控制

仍用原物理选择器、\(\kappa\in\{1,2\}\) 和完整低层历史 \(S_Y\)，Y=35801。更具体地，令 \(\phi=(c_\phi,d_\phi)\) 为该选择器给出的相位；对有限惯性素数集合 \(\mathcal B\subset\{p\ge7:p\equiv3\ (4)\}\)，定义归一化幸存率
\[
S_{\mathcal B}(n)=\prod_{p\in\mathcal B}\frac p{p-1}\;
 E_{u,v}\prod_{p\in\mathcal B}
 1_{\{n\not\equiv3^{c_\phi+2u}+5^{d_\phi+18v}\pmod p\}}.
\]
E 始终平均同一对共享指数的完整周期。\(S_Y\) 取 \(\mathcal B=\{7\le p\le Y:p\equiv3\ (4)\}\)；后文 \(S_{\mathcal A}\) 取 \(\mathcal A=\{p\mid Q:p\ge7,p\equiv3\ (4)\}\)。令
\[
A=(1-e)^{-1},\quad \alpha=A-1,\quad\beta=(c_0-d_0)A,\quad k_0=8/225,
\]
其中
\[
(c_0,d_0,e)=
(271772074279126736580,759407019371064967,291803558458345998)/10^{24}.
\]
选定 \(C_\star\ge C_{\rm split}(Q)\)，其中
\(C_{\rm split}(Q)=\prod_{p\mid Q,\ p\equiv1\ (4)}(1-1/p)^{-1}\)，令
\[
\lambda=k_0/C_\star,\quad
T=\max(t,\lambda\kappa(AS_Y+\beta)),\quad
\mathfrak a=T^{-1},\quad W=\mathfrak a^2.
\]
为避免与原整数变量 a 混淆，这里用 \(\mathfrak a\) 表示测试权重。它依赖完整原低层历史，周期整除
\[
m_0=216\prod_{7\le p\le35801,\ p\equiv3\ (4)}p.
\]

### 4.1 每一对真实标签的低核界

令 M 包含 Q 在 2 及不超过 35801 的所有惯性素数上的完整素幂部分。逐素幂 norm 计数给出
\[
0\le\nu_M\le K_{\rm low},\quad E\nu_M=1,
\qquad K_{\rm low}=2\prod_{p\le35801,p\equiv3(4)}(1+1/p),\quad K_{\rm low}^2<41.
\]
新认证的原生矩为
\[
E[\kappa^{-6}S_Y^{-6}]<19/100.
\]
因此对**每一对标签 s,t**，Hölder 与移位 Cauchy–Schwarz 给出
\[
\begin{aligned}
E[W\nu_M(n-s)\nu_M(n-t)]
&\le(EW^3)^{1/3}(E\nu_M^3)^{2/3}\\
&<\frac{C_\star^2}{k_0^2A^2}
       \bigl((19/100)41^2\bigr)^{1/3}\\
&<\boxed{\frac{137}{20}\frac{C_\star^2}{k_0^2A^2}}=:V_W.
\end{aligned}
\]
其中 \(E\nu_M^3\le K_{\rm low}^2E\nu_M<41\) 是有限模数事实。没有使用 \(E[W\cdot\mathrm{error}^2]=EW\,E\mathrm{error}^2\)，也没有要求 W 与移位核独立。这个界取代主要完整尾上的最坏情形 \(t^{-2}\)，是真正的 raw 二阶改进。

### 4.2 低深幂与高互素部分的正确拆分

固定非零偶数标签差 h。令 \(L_e\) 为上述低目标加权两点核，\(L_\infty\) 为其低 p-adic 极限，K_H 与 K_R 为高互素部分的无限与有限核。使用精确顺序
\[
L_\infty K_H-L_eK_R=(L_\infty-L_e)K_H+L_e(K_H-K_R).
\]
第二项由 \(V_W\) 乘完整高互素正导子尾控制。第一项保留深幂增量的符号，最后才取正部。

在低惯性奇素数 p，\(\nu_{p^\infty}-\nu_{p^e}\) 只支撑于一个 \(p^e\) 类；在 2 处只支撑于一个 \(2^{e-1}\) 类。固定其他目标坐标后，W 在对应支撑上已可测且为常数，因此加权协方差增量等于该常数乘真实 unweighted 增量。逐素数 telescoping 后得到最多 \(2t^{-2}\) 倍的**带标记次数**正尾。若一个导子含多个遗漏低深幂，它按标记次数计数，不能擅自改成一次。

参见 `root_weighted/LOW_DEEP_WEIGHTED_BRIDGE.md`；字面 norm 枚举对 641 个移位及每一个低权重余类验证支撑、符号和正规化。

## 5. 同余加权移位相关：从有限模到真实窗口

有限模 weighted 尾并不能直接推出整数 raw 定理。本轮另外证明了以下 AP 定理。

对任意整数 M≥1、任意函数 \(W:\mathbb Z/M\to[0,B]\)、任意实数 Y≥2、0≤x≤Y、任意整数 \(1\le h\le Y^{99/100}\) 和整数 t，
\[
\left|\sum_{0\le n\le x}W(n+t)r_2(n)r_2(n+h)-K_W(h;t)x\right|
\le10^{37}(2M)^4B Y^{8191/8192}.
\]
这里主系数是实际全部 p-adic 两点密度；有完全有限的表达式
\[
K_W(h;t)=\frac{24}{h}\sum_{H\in\mathcal H_h}
 E_{g\in SL_2(\mathbb Z/2M)}F(gH),
\quad H=\begin{pmatrix}a&b\\0&d\end{pmatrix},\ ad=h,\ 0\le b<d.
\]
F 包含矩阵对角/反对角同奇偶的 indicator，以及较小 norm 对应的 W。即使 h 与 M 不互素，这个公式仍成立；content 分解、各素幂 lifting 和二进 index-four Jacobian 已明确计入。

### 新的高度求和，而非逐个 Hermite 取最坏高度

对 s>1，取正 Epstein 和
\[
E_s(z)=\sum_{(u,v)\ne(0,0)}(\Im z)^s|uz+v|^{-2s}.
\]
固定向量 (u,v) 被包含在多少个 index-h 行子格中，恰为 \(\sum_{d\mid\gcd(u,v,h)}d\)。由正项换序，
\[
\sum_{H\in\mathcal H_h}E_s(Hi)=h^s\sigma_{1-2s}(h)E_s(i).
\]
若把 Hi 约化到标准基本域，高度为 v_H，则 \(2v_H^s\le E_s(Hi)\)。取 s=1001/1000，由 shell 计数和 \(\zeta(2s-1)\le501\) 得
\[
\sum_H\sqrt{v_H}<2048h^{2003/2002}\log(2Y).
\]
主同余群的正规性保证每个 coset 的局部热质量都可使用该约化高度；没有对同余限制族假设 Hecke 特征值界。热核、紧支撑平滑与 Selberg 3/16 谱隙将非恒定谱项的 h 次数降为 1003/4004。

取平滑宽度 \(Y^{-1/4096}\)、\(\log(2Y)\le16384Y^{1/16384}\)，两个明确指数为
\[
\frac34+\frac{1003}{4004}\frac{99}{100}+\frac2{4096}+\frac2{16384}
<\frac{8191}{8192},\quad
1-\frac1{4096}+\frac1{16384}<\frac{8191}{8192}.
\]
这是有效有常数的定理，不是无常数渐近式。

应用到实际 s<t 标签对时，令 n'=n-t，两个端点为 X-t、2X-t，主项长度严格等于 X。归一化后的 AP 误差不超过
\(10^{39}(2m_0)^4t^{-2}X^{-1/8192}\)。相等数值标签另付对角项，没有把有限原子标签分布的全导子 L² 范数取到无穷。

## 6. 用小阶素数改变实际参考模数

定理 A 的参数全部固定，不随更大的 X 改变：
\[
Z=19\cdot2^{64},\quad H_3=96000^2,\quad H_5=88000^2,
\]
\[
Q=\operatorname{lcm}\left(\operatorname{lcm}(1,\ldots,Z),
\{3^r-1:1\le r\le H_3\},\{5^r-1:1\le r\le H_5\}\right).
\]
无需构造这个巨大整数。完整导子与其有效大小都由显式解析界认证。

令 L=log Z，\(K=(167/500)H_3^2+(49/100)H_5^2\)、\(v=K/((Z-1)L)\)。新加入大素数的全部 Euler 付款为
\[
C_{\rm split}(Q)^2<\frac{(301/500)L}{1-2v},\quad
S_Q<\frac{(891/500)(L+1/(2L))}{1-v},\quad
W_I<\frac{\sqrt{(761/100)L}}{1-v}.
\]
\(Q_I=216\prod_{p\mid Q,p\ge7,p\equiv3(4)}p\) 包括新加入的惯性目标；g 的 signed 投影使用这个扩大后的模数。

### 完整高互素尾

为明确覆盖的全部导子，定义
\[
P_0=2\prod_{p\le35801,\ p\equiv3\ (4)}p,\qquad
\rho(d)=\sum_{r\bmod d}P_d(r)^2,\qquad
B_Q=\sum_{\substack{d\ge1,\ (d,P_0)=1\\d\nmid Q}}\frac{\rho(d)}d.
\]
这里 \(P_d\) 是 §3 的共同两轴最终标签概率分布；该和保留所有混合导子，而非仅对素数求和。

高互素余因子排除了 2 和整个冻结低惯性集合。对 t≥35801，实际 LCM 已包含这些低素数，有限 Euler 认证给
\[
2\prod_{p\le35801,p\equiv3(4)}(1-1/p)^{-1}>37/5.
\]
因此完整余因子函数可得原显式上界的 15/37 倍。这个因子在完整余因子求和中取得，没有把各素数 collision 相乘。

对未进入 Q 的 p>Z，两种阶同时超过 H₃、H₅。所以真正高尾由截断 Mellin 积分控制：
\[
\begin{aligned}
B_Q\le{}&\frac{15}{37}\frac{\lambda\theta_+}{L}
\sum_{j=3,5}\int_{H_j}^{\infty}[-g_j'(u)]\log(1+D_ju^2)\,du\\
&+\frac3Z+168Z^{-7/8}+\frac{6016+10L}{Z}+\frac{T_{\rm old}(Z)}Z,
\end{aligned}
\]
其中 \(\lambda=Z/(Z-1)\)、\(\theta_+=10001/10000\)、\(D_j=A_j/((9999/10000)Z)\)，
\[
g_j(u)=c_j u^{-3/2}\left[\frac{891}{500}\log u+rac{86}{125}-\frac{297}{250}\log c_j\right],
\quad(c_3,c_5)=(28/9,16/7).
\]
\(T_{\rm old}(Z)=12Z^{-3/4}+(3+37/L)/Z\)。最后的 \(T_{\rm old}/Z\) 专门支付新保留素数的所有未保留高幂，不能删去。

积分是完整 Mellin 值减 0 到 H_j 的 16 项偶数交错级数下界。这里 \(D_jH_j^2<1/10\) 且 H_j 为平方，故可用有理数、Machin π 外包及整数根严格认证；未使用数值积分作为证明。

### 全部低深幂

对固定 1913 个低惯性 p≥7，逐个认证 \(k_p=\operatorname{ord}_p3\)、\(b_p=v_p(3^{k_p}-1)\)。唯一 b_p>1 的项是 (11,5,2)，被明确保留。二项式 lifting 给出每个 ν 的精确阶，结合原完整 cofactor I 而非孤立素数相加，得到带标记次数尾
\[
T_L(Z)<\frac{360000L+4500000}{\pi^2Z^2}.
\]
2 的 order 为 \(2^{\nu-2}\)（ν≥3；本次遗漏层均在此范围），3 处使用实际 5 轨道的 order \(2\cdot3^{\nu-1}\)，均完整恢复。该有限素数认证没有假设未知大素数不存在异常 lifting。

## 7. 有限前缀、rough 非零差和真实对角项

本节严格定义 \(E_XF=X^{-1}\sum_{X<n\le2X}F(n)\)，暂以实数长度 X 归一化；§9 再转换为真实整数个数 N(X)。写 c=ηlog X、u=log c，并令
\[
G=\frac{891}{500}\left(2u+\frac1{4u}\right),\quad
S_- =\frac{89}{50}\left(L-\frac1{2L}\right)(1-3/\sqrt Z).
\]
完整实际有限矩形桥为
\[
\begin{aligned}
E_X[W(Y_X-H_Q)^2]\le{}&V_W\{(\sqrt{B_Q}+\sqrt{E_H})^2+R_H\}\\
&+2t^{-2}\{(\sqrt{T_L}+\sqrt{E_L})^2+R_L\}\\
&+t^{-2}\{\Phi+512C/c^2\}+\text{端点付款},
\end{aligned}
\]
其中
\[
M_H=5G/37-2S_-/15,\quad E_H=50M_H/(9c)+125G/(444c^2),\quad R_H=26(1+2u)/c,
\]
\[
E_L=\frac{50}{9c}\frac{8G}{\pi^2}\frac{1917}{Z}
 +\frac{1915\cdot2950}{81\pi^2}\frac G{c^2},\qquad
R_L=\frac{208\cdot1915}{3}\frac{1+2u}{Zc}.
\]
高 smooth 空间仅扣除 q_Z 的已保留质量；不从 c²-smooth 和中错误扣除 Q 的潜在 nonsmooth 导子。低标记使用 q_Z 的较低指数上界，Q⊇q_Z 保证合法。

每根实际幂轨道的精确前缀恒等式保留 3、5 的预周期。即使预周期长度 e 大于 L_j，也有平方距离 \(1/L_j+1/k\le1/L_j+e^2/L_j^2\)。对 d≤Z 只需 L_j≥v_j(d)，完全不要求走完未知 order。充分域 c≥2log Z+140 已明确证明。

相等数值标签的有序对最多 3M_X。其真实 Gaussian 变量仍在 n≈X，故对角项为 **512C/c²**；只把原 512/C 机械换成 512/c 会漏付 \(1/\eta\)。

完整平方误差采用
\[
\Phi=\frac{50}{9c}\left[\frac32(S_Q-L)+\frac85\right]
 +\frac{325}{108}\frac Z{c^2}+\frac{775}{72}\frac{S_Q}{c^2}.
\]
仅 signed 项采用 \(Q_I\) 投影的
\[
\Phi_I=\frac{50}{9c}(W_I-W_0)+\frac{793}{648}\frac Z{c^2}
 +\frac{80}{27}\frac{W_I}{c^2},\qquad W_0=657/50.
\]
新 cyclic 系数来自 1296 周期精确计数及 54 个互素禁除的包含排除，证明短惯性导子的加权个数小于 .61Z。新 W₀ 来自原 10⁶ 短导子和的 21 个 dyadic 分桶，保留每桶实际大小后再加一个唯一大惯性素数；完整下界通过有理级数认证。两者都没有改变目标分布。

## 8. 六阶、十一阶矩的完整低历史认证

原 seed 是插入序前五个单点 [7],[19],[31],[11],[71]。完整惯性账本共 701 个非空 move，包含这五个 seed；其余 coupon/pencil 因子保持原顺序。只联合代码中从 0 起算编号 9、10、11 的三步
\[
\{379,4159\},\quad\{1783\},\quad\{163,811\}.
\]
在任意旧历史纤维，旧 exponent LCM 为 (3465,1155)，新为 (31185,3465)，因此实际新网格是 9×3。任意旧系数比对应 7×73=511 种分区。每一种均至少剩两个点；此外重新计算全部幸存数的精确整数概率。

几何正性也有无需枚举的证明：379/4159 后至少一片 3×3 保留，1783 至多删一行、163 至多删一列，余下 2×2；811 每行至多删一点，所以至少两点。任意旧后验混合用 x↦x⁻ʳ 的 Jensen 处理，不假设各旧纤维独立。

六阶认证：
\[
M_6<471/200,\quad H_6<403/5000,\quad
M_6H_6<189813/10^6<19/100.
\]
十一阶认证：
\[
M_{11}<11067/50,\quad H_{11}<12683/500000,\quad
M_{11}H_{11}<5.61451044<1123/200.
\]
物理直方图覆盖 216 切片、3,220,063 个 seed 地址、原资格和 first-max 规则。\(\kappa\) 与 k 的相关在每个 bin 内保留。最后
\(S_{35801}=E[S_{35803}\mid\mathcal F_{35801}]\)，条件 Jensen 把两个矩返回所需 Y=35801。

root 另写程序，不导入矩 producer：将相同删除 mask 合并并保留其整数重数后，直接枚举 16,165,600 个五目标组合重建 511 张直方图；用不同的概率递推/字典卷积重建六阶 coupon/pencil，并逐格字面计算模 8 κ。严格常数一致。

## 9. 从测试平方到实际整数比例

取 \(\zeta=(k_0/C_\star)\kappa S_{\mathcal A}\le H_Q\)，令 \(g=(1-\mathfrak a\zeta)_+\)。逐个真实整数有
\[
1_{Y_X=0}\le[g-\mathfrak a(Y_X-H_Q)]^2.
\]
原条件方差与低历史适应阈值给
\[
Eg^2\le B+\Delta,\quad
\Delta=\frac{1123}{200}\frac{4\cdot11^{11}}{13^{13}}
 \frac{(w-\beta)^{13}}{A^{12}w^2},\quad w=tC_\star/k_0.
\]
signed 测试平方矩为
\[
D_{\rm test}=\frac{C_\star^2}{k_0^2A^3}
\left(\frac7{20}\alpha+\frac{31}{100}\beta\right)+\Delta/t^2,
\]
故 signed 主付款是 \(2\sqrt{D_{\rm test}\Phi_I}\)。这里 31/100 对应 \(E[\kappa^{-2}S_Y^{-3}]\)，不是误写成 κ⁻³ 的另一个矩。

两盘真实格点估计处理混合项与 periodic 项；exact cancellation 保留
\(\langle WJ,J\rangle-2\langle WJ,H\rangle+\langle WH,H\rangle=\langle W(J-H)^2\rangle\)。没有再人为加一次一阶误差。

基线为 \(B=224201585006408/10^{18}\)，其下的原精确有理数也在短门中核对。令 \(f=1+10^{-18}\)、ε=2⁻²²⁰，保留真实分母桥及两个 ticks 余量。所有周期、AP、格点端点都以明确不等式压入 ε，未构造 X 或 Q。

定理 A 的最后固定值：
\[
w=53/500,\quad C_\star=5355177/10^6,\quad t=33920/48196593.
\]

| 付款 | 独立 root 门的逐项向上 ticks；1 tick=10⁻¹⁸ 概率 |
|---|---:|
| 条件头部增量 | 388,487 |
| 真实阈值加权完整高尾及有限前缀 | 202,535,219 |
| 全部低深幂、其有限前缀和 rough | 1 |
| 真实重复标签对角项 | 1,288,830 |
| 完整模数前缀平方误差 | 800,156 |
| signed 前缀项 | 560,172,810 |
| 所有端点 | 1 |

root 先有理求和再向上取整，得到 765,185,499 ticks；另一套独立实现使用较粗根网格，得到 765,185,508 ticks。本轮冻结较大的 765,185,508，不争最后 9 ticks。因此
\[
224201585006408+765185508+2=224202350191918.
\]

在固定 Q 下，有限 high/low 误差、rough、Φ、ΦI、对角和端点均随更大的 C 下降；高 E_H 的减性另核 c≥3√Z。故端点验证覆盖全部实数半轴。\(\log Q+230\log2<C_0/2\) 与新 AP 的 1/8192 指数门分别验证，没有沿用旧 1/32 门充数。

## 10. 可复验层次与命令

最快的最终有理门（标准库、没有网络依赖）：

```bash
python -I -B verify_m1_s70.py
python -I -B verify_m1_s71.py
```

这些脚本认证常数、对数外包、根、Mellin 截断、端点和最终装配；它们不能代替无限证明。完整研究包提供所有新增解析证明、原输入与独立实现。

主要独立输入复验：

```bash
python -I -B root_audit/verify_sixth_moment.py
python agent_audit/verify_k11.py
python -I -B agent_audit/verify_low_lifting_independent.py
python -I -B root_weighted/verify_sparse_inert.py
python -I -B root_weighted/verify_binned_inert_mass.py
python -I -B agent_raw/verify_epstein_lattice_identity.py
python -I -B agent_raw/verify_ap_main.py
```

要从字面数据重新生成而不信任随包直方图：编译 `root_audit/cube_outcomes.cpp` 与 `agent_audit/physical_histogram.cpp`，依各文件用法生成直方图，再运行上述矩门。原 #166 的几何 checker 及 refined-17 checker 也一并保留。

`REPLAY.md` 给出完整最短执行顺序；`MANIFEST.sha256` 认证交付包内各文件版本。

## 11. 已证、候选、实际整数的区别与下一步

**已证：** 定理 A/B 的真实整数全窗上界；对所有权重/移位的有效 AP 定理；全低历史 K₆/K₁₁；完整高互素尾、全部低深幂、有限 smooth/rough/diagonal 桥；所述半轴量词。

**代码认证：** 有限素数、有限周期、有限分区及物理 seed 的穷尽整数/有理计算；最终常数装配。没有对双指数以上实际整数进行穷举。

**未证：** 每个 n>1 均有表示；s≤69 的同率充分起点；本轮参数全局最优。原 s≤75 障碍和本轮早期 s74 障碍只针对各自明确的旧付款族，不能拿来反驳这里新增的加权整数 AP、低历史 Hölder 和筛入小阶素数的模数。

下一轮的主要目标已从完整 low deep tail 转到 signed 前缀：当前 signed 项约占附加预算 73%，高尾约占 26%。继续压低已近零的低深幂不能带来主要起点收益。可具体推进：

1. 对 \(\langle\mathfrak a g,J-H\rangle\) 保留更细的条件形状，尝试替代单个 Cauchy–Schwarz 付款；保持真实前缀和完整旧历史。
2. 对 \(Z,H_3,H_5,\eta,w\) 的完整 Q 型预算作严格连续区间优化，再判断 s=69；输出可审查的理数参数或明确限定族的反控。
3. 扩展分桶惯性 harmonic 质量，允许更丰富的唯一大素数/多素数分解，但必须证明不重复并保留新 Q 的 Euler 付款。

没有把这三个方向作为本轮已完成的整数结论。

封包前另完成一个未纳入冻结常数的双大素数质量引理：利用唯一的两个大素因子保证跨桶不重计，在定理 A 的 Z 下严格新增质量超过 0.18962，从而短惯性质量大于 13.33036。证明及有理门见 `agent_tail_new/TWO_LARGE_INERT_PRIMES.md` 与 `verify_two_large_inert.py`。它是已证输入改进，但本轮没有重新装配为新的整窗定理；更细 prime rectangles 的浮点探索仍只是候选。

## 12. 时间与复验诚实边界

首次时间工具记录：2026-12-01 洛杉矶 03:35:43（UTC 11:35:43）。本轮持续进行了推导、有限计算、解析接口审核和独立重实现，没有用空等补足时长，也没有把并行代理时间相加。

结束时刻与可核验经过时长见 `RESEARCH_TIME.md`。平台提供经过时间与执行记录，**不提供可独立认证的净数学研究分钟计数**；因此不把经过时间冒称为精确净研究时间。所列计算和证明工作则可按包内材料逐项复验。

## 公开来源

- Rosser–Schoenfeld (1962), *Approximate formulas for some functions of prime numbers*：https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf 。Theorem 15 统一使用 2.51，包含唯一例外式 (3.42)。
- Bennett–Martin–O'Bryant–Rechnitzer (2018), *Explicit bounds for primes in arithmetic progressions*：https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf 。Theorem 1.2 与 Corollary 1.7 的实际适用范围分别核对。
- Cochrane–Pinner, *Explicit bounds on monomial and binomial exponential sums*：https://math.k-state.edu/about/personal/pinner/binsumRevised.pdf 。Theorem 2.1 的显式 16/3 子群能量常数。
- Bourgain–Gamburd–Sarnak, *Generalization of Selberg's 3/16 theorem and affine sieve*：https://www.ias.edu/sites/default/files/math/Bourgain_Gamburd_Sarnak_GenSel.pdf 。开头明确陈述普通同余子群的 Selberg 界。
- Sarnak, *Spectra of Hyperbolic Surfaces*：https://web.math.princeton.edu/sarnak/baltimore.pdf 。同余曲面的谱隙、连续谱与主同余群背景。
