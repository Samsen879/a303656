# A303656 · R8-02：原整数的 genus-2 同步下降

## 研究结果与量词

本轮取得一个无须已知子群分类、秩上界或饱和结论的原整数排除定理。
在实际共同横坐标的 genus-2 曲线 \(D\) 上，令
\[
\mathcal A=\operatorname{Jac}(D),\qquad
\iota(Q)=[Q-\infty].
\]
用两张原商 \(E_2,E_4\) 在 3 处的有向分量同态定义
\[
\kappa:\mathcal A(\mathbf Q)\longrightarrow
(\mathbf Z/45220\mathbf Z)^2.
\]
由实际原锚 \(Q_*\) 构造 \(D_+=[\eta(Q_*)-\infty]\)，本轮选择
\[
\boxed{\mathcal C=-35D_++\ker\kappa
       =\kappa^{-1}(37800,37800).}
\]
核取整个 \(\mathcal A(\mathbf Q)\) 的核。因 \(-35D_+\) 是明确的有理除子类，
\(\mathcal C\) 是确实非空的全局 Jacobian 陪集。

**新证：任何保留原 \(J\in\{f[34],f[36]\}\)、真实三进相位、
\(Eu\mid N\)、两个剪切端点、原两个整数平方和原整数逆门的轴，
其 genus-2 像均不落入 \(\mathcal C\)。**

即
\[
\boxed{\iota(D_{\rm original\ integer})\cap\mathcal C=\varnothing.}
\]
证明先把这个陪集的原整数同步纤维严格缩成
\[
(J,\tau)=(F,3710)\quad\text{或}\quad(G,18900),
\]
再用两张精确整数短关系证书排除二者。这个结论不局限于已知
\(\Gamma_i\) 或已知 Jacobian 子群。

另取得适用于全部原整数轴的连续相位带排除。当前正式交付的界为
\[
\boxed{r=v_3(T)\le3572\quad(J=F),\qquad
       r\le3570\quad(J=G).}
\]
等价地，\(F\) 支必须 \(\tau\le3572\)，\(G\) 支必须
\(\tau\ge19040\)。该最终界已经由主程序和独立实现逐整数验收；未验收的生成候选不计入界。

这没有证明全部原桥为空，也没有构造新的全原门 witness。
本报告证明的是指定全局陪集的原整数交集为空及上面的普遍必要界。
没有声称 \(\mathcal C\cap\iota(D(\mathbf Q))\) 为空；全局除子类代表
也不能代替共同 \(x\) 的有理曲线点或整数轴。

## 1. 冻结对象与输入来源

仓库和用户指定基线：

~~~text
https://github.com/Samsen879/a303656
21ca85cc4eb2058ea165ceedabeb60425532a54d
~~~

已独立读取该基线的递归树；其中不包含完整 Q6c 接力输入包。
本轮用到的三份实际接力输入与公开固定来源
34e9a45740dab59c18303239e30d568f2b555aa5 的
analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json
解包结果逐字节一致。这个来源单独标为接力输入，未冒称已在冻结 main 中。
没有写 GitHub、创建 Space 或向外发消息。

| 输入 | SHA256 |
|---|---|
| axes.json | 9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88 |
| bridge_case.json | a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6 |
| compact_stock.txt | 5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6 |

公开来源的 Git blob SHA1 为
5a541a3eee71498db73adc02ffbef07018fcbc32；
解码 ZIP 的 SHA256 为
0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957。
认证收据在 provenance/source_authentication_receipt.json。

来源层只继承输入字节。下列常数、端点、曲线映射、原控和证书均在本轮重建。
没有把 R7 的 \(\Gamma_i\) 分类、2-saturation、旧 \(7P+20\mathbf ZP\)
排除或旧有限扫描上界作为本轮黑箱。

## 2. 原量词完整保留

### 2.1 固定接收者

\[
m=22610,\quad g=3^m,\quad B=3^{92378},\quad
A=(B-g)/2,\quad S=(B+g)/2.
\]
使用第一条实际原轴重建 \(U\)，其 tag 为 1694572635，
二进制长度为 146417。\(U\) 的无前缀小写十六进制串 SHA256 为

~~~text
484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf
~~~

\[
\alpha=52A,\qquad \beta=26(U-B),\qquad \gamma=\beta+52S.
\]
第二条 tag 337744603 只作为原来源的独立正控制，
没有把它的 \(U,\beta\) 或 13-adic 性质混入本轮曲线。

### 2.2 全部原整数轴

量词从普通正整数 \(a,b,d,t\) 开始：
\[
ab=A,\quad dt=S,\qquad
L=b-13a<0,\quad M=b+13a>0,
\]
\[
T=t-13d>0,\quad V=t+13d>0.
\]
必须同时有两个原整数平方
\[
\boxed{R_0=\beta-T^2=L^2,\qquad R_1=\beta-T^2+\alpha=M^2.}
\]
反向 \(V^2=T^2+52S\) 不能替代其中任何一个。逆公式保留为
\[
a=(M-L)/26,\ b=(M+L)/2,\ d=(V-T)/26,\ t=(V+T)/2,
\]
并保留原 Gaussian 方向
\[
(3L+2T)/26,\ (3T-2L)/26\in\mathbf Z,\qquad T\equiv5L\pmod{13}.
\]

原剪切窗仍为固定输入中的
\[
L_0\le L\le L_1<0.
\]
对于正的 \(T,V\)，其真实 \(t\) 端点是
\[
t(L)=\frac{\sqrt{\beta-L^2}+\sqrt{\beta-L^2+52S}}2,\qquad
t_0=\lceil t(L_0)\rceil,\quad t_1=\lfloor t(L_1)\rfloor.
\]
重放程序使用整数平方根及整数不等式判定 floor/ceil，未用浮点端点。
两个端点的十六进制串 SHA256 依次为

~~~text
5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69
182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9
~~~

### 2.3 原 stock 和真实相位

\[
F=f[34]=\Phi_{15504}(3),\quad
G=f[36]=\Phi_{139536}(3)/5302369,\quad H=FG,\quad N=S/(gH).
\]
本轮直接重算 cyclotomic 整数，核对 stock 的乘积、互素性和全部精确除法。
\[
d=3^{m-\tau}Je,\quad t=3^\tau(H/J)k,\quad ek=N,\quad
J\in\{F,G\},\quad 0\le\tau\le m.
\]
\(F\) 支可写 \(k=Eu,\ e=N/(Eu)\)；
\(G\) 支可写 \(e=Eu,\ k=N/(Eu)\)。
所有 \(E,u\) 都是正整数，并保持 \(Eu\mid N\)。
定理对所有这种分解成立，因而也适用于预先固定 \(E\) 的子问题。
没有把某个有理点的标签当成实际 stock 分配。

由两个真实端点直接推出
\[
F:\quad0\le\tau\le4732,\qquad
G:\quad17881\le\tau\le22610.
\]
这一步只用 \(k,e\ge1\) 及 \(ek=N\)，不依赖 R7 的有限扫描。
两区间避开 \(m/2\)，所以
\[
r=v_3(T)=
\begin{cases}\tau,&J=F,\\m-\tau,&J=G.\end{cases}
\]
由于 \(N\) 为奇数，后来出现的所有 \(w=3^j e\) 或 \(3^j k\) 均为奇整数。

## 3. 原共同 \(x\) 与非等价全局陪集

### 3.1 同一个 genus-2 点

两张原商保持
\[
E_2:y_2^2=x(x-\beta)(x-\gamma),\quad y_2=LTV,
\]
\[
E_4:y_4^2=(x-\beta)(x+\alpha)(x-\gamma),\quad y_4=MTV,
\qquad x=L^2.
\]
令 \(W=M+L=2b\)。直接代入给出
\[
D:\quad
Y^2=(X+\alpha)(X^2-4\beta(X+\alpha))
                    (X^2-4\gamma(X+\alpha)),
\]
\[
X=2LW=4b^2-\alpha,\qquad Y=4W^3TV=32b^3TV.
\]
特别
\[
X+\alpha=W^2,\quad
X^2-4\beta(X+\alpha)=-4W^2T^2,\quad
X^2-4\gamma(X+\alpha)=-4W^2V^2.
\]
这是原整数的整系数映射。反向必须核 \(W=\sqrt{X+\alpha}\) 为正整数、
\(L=X/(2W)\) 为整数及全部原逆门；仅满足 \(D\) 的方程不够。

两张商的映射为
\[
x=\frac{X^2}{4(X+\alpha)},\quad
y_2=\frac{XY}{8(X+\alpha)^2},\quad
y_4=\frac{(X+2\alpha)Y}{8(X+\alpha)^2}.
\]
两者在 \(\infty\) 都取 \(O\)。本轮在原锚及其对合像上以普通大整数
交叉相乘核验这些恒等式，没有分别取两个不同 \(x\) 来冒充同步。

### 3.2 真三进分量

两商平移 \(z=x-\beta=-T^2\) 后为
\[
y_i^2=z(z-52S)(z+b_i),\quad
b_2=\beta,\quad b_4=\alpha+\beta.
\]
实际 \(b_i\equiv1\pmod3,\ v_3(52S)=22610\)。
两张模型在 3 处均最小且为 split \(I_{45220}\)。

当 \(r>0\)，设 \(\epsilon_2,\epsilon_4\in\{\pm1\}\) 分别等于物理
\(L,M\bmod3\)。取 \(h_i(z)=\sqrt{z+b_i}\equiv1\pmod3\)，节点坐标
\[
u_i=2z-52S+2y_i/h_i,\qquad
v_i=2z-52S-2y_i/h_i
\]
满足
\[
u_iv_i=(52S)^2,\quad
u_i=-(V-\epsilon_iT)^2,\quad
v_i=-(V+\epsilon_iT)^2.
\]
因此有向分量是
\[
\boxed{\kappa_i=-2\epsilon_i\tau\pmod{45220}.}
\]
\(r=0\) 时约化落在光滑部分，分量均为零。
这里相位来自实际整数 \(d,t\)，不是任意倍点的形式参数。

### 3.3 陪集的确切代表

原锚的实际赋值为
\[
(v_3(a_*),v_3(b_*),v_3(d_*),v_3(t_*))
=(0,22610,19486,3124),
\]
其 \((L_*,M_*)\bmod3=(2,1)\)，两商分量为
\[
(6248,38972).
\]
曲线有对合
\[
\eta(X,Y)=\left(-\frac{\alpha X}{X+\alpha},
               \frac{\alpha^3Y}{(X+\alpha)^3}\right).
\]
它把原锚送到实际整数点 \(Q_+\)，且
\[
\pi_2(Q_+)=-P_2,\qquad \pi_4(Q_+)=P_4.
\]
故
\[
\kappa(D_+)=(38972,38972),\qquad
\kappa(-35D_+)=(37800,37800).
\]
这给出了全局陪集的真正有理代表，不依赖推测某个未知全局点存在。
代表是 Jacobian 类，不能当作曲线点。事实上，独立在好约化素数 59 上算得
\[
P_2=(27,52),\quad P_4=(27,21),\quad
(35P_2,-35P_4)=((27,7),(56,0)).
\]
两横坐标不同，所以代表 \(R=-35D_+\) 确定不是
\(\iota(D(\mathbf Q))\) 中的曲线点。陪集中是否还有别的全局有理曲线点
仍未证明；这不影响其全局 Jacobian 非空性与本轮原整数交集为空的定理。

### 3.4 全原量词只剩两支

若某个原整数轴的 \(\iota(Q)\) 落入 \(\mathcal C\)，则 \(r>0\)。
\(L,M\) 为三进单位，故 \(a,b\) 中一个赋值为零、另一个为 \(m\)。
若 \(b\) 深，则 \(\epsilon_4=-\epsilon_2\)，分量互为负数；这不可能
等于 \((37800,37800)\)，因为 \(37800\not\equiv-37800\pmod{45220}\)。
所以 \(b\) 为三进单位，\(\epsilon_2=\epsilon_4=\epsilon\)。

\[
\epsilon=1\implies\tau\equiv3710\pmod{22610},\qquad
\epsilon=-1\implies\tau\equiv18900\pmod{22610}.
\]
与原相位域相交，严格只得到

| 原支 | \(\tau\) | 物理 \(L,M\bmod3\) | \(r\) |
|---|---:|---|---:|
| F | 3710 | (1,1) | 3710 |
| G | 18900 | (2,2) | 3710 |

下节的两张单独证书已经覆盖这两种情况。为证明指定陪集定理，
不需要先证明整条较高相位带已经闭合。

### 3.5 非等价的明确范围

本轮进一步证明该实际曲线
\[
\operatorname{Aut}_{\overline{\mathbf Q}}D
=\{1,h,\eta,h\eta\}\cong C_2\times C_2,
\quad h(X,Y)=(X,-Y).
\]
证明概要如下：两商微分拉回独立，给
\(\operatorname{Jac}(D)\sim E_2\times E_4\)；模 59 精确计数
\(\#E_2=72,\#E_4=60\)，前者 ordinary、后者 supersingular，
故两因子在几何意义下不同源。两者 \(v_3(j)=-45220\)，均非 CM。
因此几何有理自同态代数为 \(\mathbf Q\times\mathbf Q\)，有限阶单位
只有四个符号对。曲线自同构在 Jacobian 上忠实，四个显示对合已穷尽。
完整推导及标准定理出处见 proofs/GENUS2_AUTOMORPHISM_AUDIT.md。

\(h,\eta\) 在两分量上只产生独立符号变化。
虽然 \(\eta(\infty)=(-\alpha,0)\ne\infty\)，该点在两商上都映到 \(O\)，
故没有遗漏 Abel 基点造成的分量平移。
新陪集轨道为 \(\{\pm7420\}^2\)，原锚轨道为 \(\{\pm6248\}^2\)，不相交。
单坐标的阶也分别为 323 和 11305。

这里认证的是同一实际曲线全部几何自双有理变换下的非等价，
没有把任意 Jacobian 平移或非双有理 correspondence 都叫作
保留原整数问题的等价。在原物理区间 \(-\alpha<X<0,Y>0\)，
非平凡三个自同构均离开该物理支；\(\eta\) 的原逆轴还给
\(a'=b/13\notin\mathbf Z\)。

比较对象也必须说清：旧 \(7P+20\mathbf ZP\) 及 R7 的
\([241+660k]P\) 是 E1 上 \(P=P_1\) 的点族；本轮陪集在
E2/E4 同步的 \(\operatorname{Jac}(D)(\mathbf Q)\) 中。
本轮证明的是相对原锚分量陪集、在同一 \(D\) 的全部自双有理变换下的
非等价，未分类它与这些 E1 族在任意跨商对应或共同覆盖拉回意义下的关系。
这些旧族及其排除均不作为新定理依赖；全原相位带证明也没有
E1 投影落入某个倍点族的前提。

## 4. 两原平方共同产生一个小得多的整数

以下限定 \(r>0\)；所排相位带及所选陪集的两种原纤维均满足此条件。
这是本轮下降的核心。保留物理 \(L,M\) 不变，只另取辅助有符号整数根
\(\ell,\mu\)，使
\[
\ell^2=L^2,\quad\mu^2=M^2,\quad\ell\equiv\mu\equiv1\pmod3.
\]
这只是选择辅助根的符号，不改变原方向、端点或轴。
令 \(a_0=\alpha/g\)。由
\[
(\mu-\ell)(\mu+\ell)=g a_0,\qquad\mu+\ell\equiv2\pmod3
\]
得到
\[
\boxed{q=(\mu-\ell)/g\in\mathbf Z,\quad q\mid a_0,\quad q\equiv2\pmod3.}
\]
两个平方缺任意一个，就不能作此推导。

原整数高度给
\[
|q|\le Q=
\left\lfloor
\frac{\lfloor\sqrt{L_0^2+\alpha}\rfloor-L_0}{g}
\right\rfloor.
\]
\(Q\) 只有 37375 bits；原根约有 73209–73211 bits。
这里没有用有限搜索或随机采样代替全称高度。

再由 \(dt=S\)、\(A+S=B\) 直接得到
\[
\boxed{g^2q^4-
(104U-4t^2-676d^2)q^2+a_0^2=0.}
\]
推导是
\[
L^2+M^2=52U-2t^2-338d^2
=\frac{g^2q^2+a_0^2/q^2}{2}.
\]
这是原两商同步的普通整数恒等式，不是单椭圆局部点的条件。

## 5. 原相位带的联合整数格证书

### 5.1 一条同余覆盖整个真实相位带

固定 \(r_0\le r\le r_{\max}\)。

| 支 | 实际整数 \(w\) | 系数 \(c\) | 真整数盒 |
|---|---|---|---|
| F | \(3^{\tau-r_0}k\) | \(3^{r_0}G\) | \(\lceil t_0/c\rceil\le w\le\lfloor t_1/c\rfloor\) |
| G | \(3^{m-\tau-r_0}e\) | \(13\cdot3^{r_0}G\) | \(\lceil S/(3^{r_0}Gt_1)\rceil\le w\le\lfloor S/(3^{r_0}Gt_0)\rfloor\) |

若
\[
K\le\min(2m,2(m-r_{\max})),\qquad \mathfrak m=3^K,
\]
精确四次式中尚未使用的反轴平方及 \(g^2q^4\) 均可合法模去：
\[
(104U-4c^2w^2)q^2\equiv a_0^2\pmod{\mathfrak m}.
\]
证明从未在精度不够时偷删反轴项。

证书给一个整数多项式 \(P(z)\)，重放逐系数验证
\[
P(z)^2(104U-4c^2z)\equiv a_0^2\pmod{\mathfrak m},
\qquad P(z)\equiv2\pmod3.
\]
因 \(q+P(w^2)\equiv1\pmod3\)，于是
\[
\boxed{q\equiv P(w^2)\pmod{\mathfrak m}.}
\]
不要求 \(w\) 是三进单位，所以同一证书真正覆盖整条相位带。

### 5.2 从局部同余到普通整数零

令 \(f=q-P(z)\)。对 \(s\ge1\)，如果显式整数多项式
\[
R(q,z)=\sum c_{ij}q^iz^j
\]
属于理想 \((\mathfrak m,f)^s\)，则每个原整数候选满足
\[
\mathfrak m^s\mid R(q,w^2).
\]
成员关系完全由整数 Taylor 展开检验：在
\[
R(P(z)+v,z)
\]
中，\(v^h\) 的每个系数均被
\(\mathfrak m^{s-h}\) 整除，\(0\le h<s\)。
不需要信任任何 LLL、HNF、秩或软件状态标签。

记真 \(w\) 上端点为 \(W\)。若
\[
\boxed{N_R=\sum |c_{ij}|Q^iW^{2j}<\mathfrak m^s,}
\]
则 \(R(q,w^2)=0\) 是普通整数等式。
这正是不能由“各处可开平方”替代的高度步骤。

### 5.3 指定陪集只需两条奇数关系

最短证明各支只用一条关系：

| 单张证书 | 自身覆盖的 \(r\) 区间 | \(K,s\) | 严格余量 | \(R(q,1)\bmod2\) |
|---|---|---|---|---|
| F3710 | 3710–3804 | 37100, 2 | \(N_R2^{479}<3^{74200}\) | \(q^2+q+1\) |
| G3708 | 3708–3802 | 37080, 2 | \(N_R2^{474}<3^{74160}\) | \(1\) |

原 \(w\) 为奇整数，故 \(w^2\equiv1\pmod2\)。
上述两个余式对任意整数 \(q\) 都为 1。
于是高度与同余先强制 \(R(q,w^2)=0\)，奇偶性又强制其为奇数，矛盾。
这里连额外的 \(4\mid q\) 都无需使用。

两证书分别直接覆盖陪集唯一可能的 \(F,\tau=3710\) 和
\(G,\tau=18900\)，所以第 3.4 节的全原量词定理得证。

### 5.4 更强的连续相位带

以下每行都仅保留一条已经验收的整数关系。每个严格余量均用整数算术算得；
它不是浮点估计或仅比较 bit 长度。

| 支 | \(r\) 区间 | \(K\) | \(s\) | 严格二进制余量 |
|---|---|---:|---:|---:|
| F | 3982–4732 | 31856 | 1 | 8 |
| G | 3980–4729 | 31840 | 1 | 7 |
| F | 3805–3981 | 37256 | 1 | 28 |
| G | 3803–3979 | 37260 | 1 | 32 |
| F | 3710–3804 | 37100 | 2 | 479 |
| G | 3708–3802 | 37080 | 2 | 474 |
| F | 3680–3709 | 36800 | 2 | 16 |
| G | 3678–3707 | 36780 | 2 | 12 |
| F | 3573–3679 | 35730 | 3 | 32 |
| G | 3571–3679 | 35710 | 3 | 25 |

程序重建原相位最大值，并逐区间检查无缺口覆盖，才得普遍深度界。
其中 3680/3678 两行由旧 3682/3680 证书作
\(z_{\rm old}=z_{\rm new}/3^4\)、\(K_{\rm new}=K_{\rm old}-20\)
的精确整数替换得到，并重新核全部原端点和多项式条件。
细节见 proofs/EXACT_PULLBACK.md。

再下移一层的同样替换未通过高度门：
F3679 的范数为 116637 bits，而模数幂为 116622 bits；
G3677 相应为 116578 和 116559 bits。
这是早期固定两行的失败控制；这些层后来已被新的 power-3 证书覆盖。它从未说明那里存在点。

最后两条三阶证书来自一次新的严格传输。在同一深度 \(r_0=3578\)，
\(c_G=13c_F\)。G 支实际生成的一行 \(R_G\) 最高 \(z\) 次数为 9；令
\[
P_F(z)\equiv P_G(z/169)\pmod{3^{35780}},\qquad
R_F(q,z)=169^9R_G(q,z/169).
\]
后式是普通整系数多项式。已逐项核对全部 22 个实际系数，
并分别在 F、G 的原双端点盒内重算范数。F 的实际范数增加 88 bits，
仍通过严格高度门。这里传输的是辅助多项式证书；没有传输原整数点，
也没有假定 \(w_F/13\) 为整数。

再作 \(z_{\rm old}=z_{\rm new}/3^{2\delta}\) 的逐系数精确整数除法，
F 取 \(\delta=5\)、G 取 \(\delta=7\)，同时降低 \(K\) 到
35730、35710。最终重新核源参数、全部多项式恒等式、
三个 Taylor 层、真盒范数及奇偶矛盾；由此才接受表中最后两行。
两者都满足
\[
R(q,1)\equiv1+q^2+q^3\equiv1\pmod2
\]
对任意整数 \(q\) 成立。两份独立实现均验收通过。
细节与确切源系数比较见 proofs/POWER3_TRANSPORT_INDEPENDENT_AUDIT.md。

继续使用这两条固定行，F 的 \(\delta=6\)、G 的 \(\delta=8\)
分别试图覆盖下一层 3572、3570；系数除法虽都精确，范数却分别为
169860、169772 bits，而门槛仅为 169845、169750 bits，均失败。
对原四个 \(q\) 分支盒及真 \(w^2\) 盒的中心展开也仍允许奇数模数倍。
这是当前可复验的具体门槛；它不排除新行、不同支持或保留反轴的下降。

### 5.5 一族确实全局非空的陪集

因
\[
1562^{-1}\equiv5363\pmod{11305},
\]
对每个偶数 \(r\) 定义
\[
s_r=(5363r/2)\bmod11305,\qquad
\mathcal C_r=s_rD_++\ker\kappa.
\]
则 \(\kappa(s_rD_+)=(-2r,-2r)\)。这些都是有明确有理代表的全局陪集。
已经认证的区间立即给出：偶数 \(3574\le r\le4732\) 的 580 个
\(\mathcal C_r\)，原整数同步交集全部为空。
对应的四符号分量轨道两两不交。
这个推论没有对各陪集声称存在共同 \(x\) 的有理曲线点。
其中 \(r=4730,4732\) 的 G 支已因原物理上界 \(r\le4729\) 不可能，
并不需要一张越过该上界的 G 证书。

## 6. 实际正负控制

### 6.1 原全门正控制：原锚，不是桥内正例

第一条原轴以普通大整数重建后，独立核对：

- \(ab=A,dt=S\)、两原平方、原 Gaussian 方向、原两范数恒等式；
- 两个 heads 为 \((U\bmod64,U\bmod3)=(27,2)\)；
- 全部 49 个 marker 精确赋值，以及 42 个 inert 非整除；
- \(\mathscr H=25+B^2<n=25+U^2\le2\mathscr H\)；
- \(\lfloor10^{18}n/\mathscr H\rfloor=1975165424043182580\)。

49 个赋值由实际大整数相除计算，不是只查标签。其素数为
\[
(73,1181,29,5501,53,956353,5301533),
\]
相应指数为
\[
(20748,45220,13260,184756,15708,20020,12540).
\]
所得矩阵为
\[
v_{p_j}(U^2-3^{n_i})=\operatorname{popcount}(i\mathbin{\&}j)\bmod2,
\quad1\le i,j\le7.
\]
inert 素数为 \((7,11,19,23,31,101399)\)；
所有用到的小素数也以试除独立认证。

该原锚还确实满足原 \(J=F,\tau=3124\) 的 stock 分配与 \(ek=N\)，
但 \(L_*<L_0\)，且 \(r=3124\)。
它是完整原对象的正控制，明确不在待排原窄桥中。
第二接收者也通过同一套原门，单独标为来源控制。

### 6.2 与选定陪集匹配的两支实际 stock 负控制

下标均指未改变的原 compact stock；令 \(E=f[29]\)。

| 原支 | \(\tau\) | 小边 \(Eu\) 的 \(u\) 下标 |
|---|---:|---|
| F | 3710 | \(0,6,7,14,15,16,17,19,20,22,23\) |
| G | 18900 | \(3,12,13,15,16,17,19,20,23,24\) |

F 行取 \(k=Eu,e=N/(Eu)\)，G 行取 \(e=Eu,k=N/(Eu)\)。
两行均用普通整数精确核
\[
Eu\mid N,\quad ek=N,\quad dt=S,\quad
t_0<t<t_1,\quad L_1^2<R_0<L_0^2,\quad T,V>0,
\]
以及真实 \(v_3(T)=3710\)。

| 控制 | 原两平方的失败证据 | 模 31 的 \((R_0,R_1)\) | 模 47 |
|---|---|---|---|
| F3710 | \(R_0\equiv2,\ R_1\equiv7\pmod{11}\)，均非平方 | (1,19) | (36,24) |
| G18900 | \(R_0\equiv7\pmod{11},\ R_1\equiv19\pmod{29}\)，均非平方 | (2,20) | (7,42) |

模 31、47 的两原根均能提升。相同的实际整数 \(d,t\) 还分别通过：
3 处至 \(3^{45224}\) 的共同 \(x\) 完整四根和 genus-2 方程，
2 处的原整数逆门，以及 13 处的方向与 \(v_{13}(a,b)=(1,0)\)。
三进根分别取 \((L,M)\equiv(1,1)\) 与 \((2,2)\)，分量均为
\((37800,37800)\)。

这些局部共同 \(x\) 点属于
\(\mathcal C_3=R+\ker(\kappa:\mathcal A(\mathbf Q_3)\to{\rm components})\)。
没有把它们宣称属于 \(\mathcal C\subset\mathcal A(\mathbf Q)\)。
它们是保留真实库存和两端点的实际负控制，因缺原整数 \(L,M\)，
不是全原门 witness。两个独立程序还核对其强制 \(q\) 剩余的最小绝对值
超过原 \(Q\) 整数盒。

### 6.3 不能略掉逆门的 genus-2 控制

\((X,Y)=(-\alpha,0)\) 是实际整数曲线点，但 \(W=0\)，不满足原逆门。
\(Q_+=\eta(Q_*)\) 是实际有理且整数坐标的曲线点，但 \(X>0\)，
且原逆轴 \(a'=b_*/13\) 非整数。
这些控制防止把一个 genus-2 整点自动当作原问题的点。

## 7. 联合局部高度：得到什么，没得到什么

在 canonical x-height 不带 \(1/2\) 的归一化下，直接用两个节点分量得
\[
\lambda_{2,3}=\lambda_{4,3}
=-\frac{2r(m-r)}m\log3.
\]
因此原同步点的三进局部高度差严格为零，深相位本身不会让该差产生
一个额外排除。该归一化与 Cremona–Prickett–Siksek Proposition 5(c)
一致；详见 proofs/JOINT_LOCAL3_PROOF.md。

还把这个比较推进到了所有整除原 \(S\) 的素数。精确重建得
\[
\gcd(S/g,\beta)=\gcd(S/g,\gamma)=1,\qquad
\gcd(S/g,\alpha+\beta)=\gcd(S/g,\alpha+\gamma)=17^2.
\]
因此除 17 外，每个 \(p\mid S\) 的两商显示模型局部高度都相同。
这里没有无条件宣称所有这些模型都 split：当一条 stock 轴为单位时，
两点均在非奇异部分；当两轴均被 \(p\) 整除时，
原平方才保证两个节点都 split，且分量指标的绝对值相同。

唯一例外为 17。E2 是最小 split \(I_4\)；E4 的原显示模型需作
\(z=17^2z',y=17^3y'\)，才成为 good minimal 模型。
按 CPS Lemma 4，必须支付显示高度的 \(-2\log17\) 缩放项。
逐一处理 \((v_{17}(d),v_{17}(t))=(0,2),(1,1),(2,0)\) 后得到
\[
\boxed{\sum_{p\mid S}(\lambda_{2,p}-\lambda_{4,p})
=\mathbf1_{\{v_{17}(d)=v_{17}(t)=1\}}\log17.}
\]
实际原锚实现中间分配，因此这个非零例外不能略去。
这是**原显示方程、canonical x-height 无 \(1/2\) 规范**下的等式。
证明、全部 gcd 与模型缩放的独立验算在
proofs/S_HEIGHT_SUPPORT_AUDIT.md 和 independent/verify_S_height_support.py。
它只处理 \(S\) 的素数支撑，未控制其余有限素数和实处，不能直接称为
全局高度排除或正下界。

另外，对任一真实 S-stock 源、只要 \(r>0\)，两原 radicand
都为 \(1\bmod3\)，故可在 \(\mathbf Z_3\) 中开平方到任意精度。
这证明“单独提高 3 处开方精度”无法区分这些源。
它不是同原全局量词的反例，因为普通整数根尚缺。

真正越过这道障碍的是第 4–5 节的普通整数 \(q\)、
原实端点盒与整除大小比较。单一局部开方或两商高度差为零都不能替代它。

## 8. 探索门槛、未证事项与给 6.2 Sol 的下一步

### 已有可复验门槛

1. 原整数 q 的高度固定为 37375 bits；反轴项只在
   \(K\le2(m-r_{\max})\) 时可以模去。
2. 每个新候选最终必须给至少一条经过精确 Taylor、原盒范数和整数
   余类阻断检查的关系。格行列式有利、浮点 LLL 结束或“所有已试点失败”
   都不构成排除证明。
3. 早期 power-2 的 delta=3 传输与同一旧行的窄盒中心展开均失败；
   这些层后来已被新 power-3 关系覆盖。最终两行再取 delta=6/8 也未过高度门，
   对应 F3572/G3570；失败只属于这些固定行。
4. G 支 22 维约减产生了最后验收的一行，F 支由该行的有理多项式替换取得。
   F 自身未完成的数值约减不构成证明；其他未验收支持仍属探索。

### Sol 的具体接力顺序

先运行本包最短和独立重放，确认指定陪集的全原量词定理。
随后运行全链及原正负控制；不要重做 \(\Gamma_i\)、2-saturation
或旧 31 门族。

下一份有明确参数的候选合同是：只先生成 G 支，取
\[
r\in[3535,3572],\qquad D=5,\quad s=3,\quad K=38076,
\qquad j+4i\le12.
\]
共 28 个单项式，且 \(K=2(22610-3572)\) 已支付反轴精度。
这次 \(v_3(P_5)=10\cdot3535+2=35352\)，支持内交格行列式为
\(3^{69K-7v_3(P_5)}\)。约 208.6 bits 的平均体积裕量只是规划估计，
并不保证存在合格单行。本轮未运行这份 28 维生成。

若 G 找到合格单行，可试
\[
R_F(q,z)=169^{12}R_G(q,z/169),
\]
并重新按 F 的真实两个端点验收。当前规划盒的传输范数倍率有
127 bits 的整数上界，只可用于预筛，不能代替目标 F 范数计算。
初始 GSO 可用 262144 bits 并保留精度自动上调：本轮旧的 131072-bit
起点低于约 143000 bits 的 GSO 指数跨度，已实际修正后才获得 G22 的新行。
精度与冻结记录均保留，正式证书不信任浮点约减状态。

future/ 中 F3633/G3631 的 14 维原输入现在完全位于已排区间，
只作源重建、交格成员与生成器回归范例，不能继续叫作未解决的下一层。

若继续推进较浅相位，首先保留精确四次式
\[
g^2q^4-(104U-4t^2-676d^2)q^2+a_0^2=0,
\]
并在固定当前上端 \(r_{\max}\) 后选择 \(K\)，不能用尚未认证的下一界
来提高精度。可优先用交格的最高系数赋值压缩支持，生成器仅负责找行，
标准库 verifier 独立决定接受。

在本轮 \(K=10r_0,\ v_3(P_3)=6r_0,\ v_3(P_4)=8r_0<K\)
的合同中，degree 4、power 2 的 12 维支持为
\[
\{z^0,\ldots,z^6,\ qz^0,\ldots,qz^3,\ q^2\}.
\]
对应完整交格行列式为 \(3^{21K-24r_0}\)。
degree 4、power 3 的 22 维支持 \(j+3i\le9\) 的行列式为
\(3^{55K-56r_0}\)。这里的行列式结论是所述支持内的精确交格结果，
不是所有可能短关系的普适下界。

生成器可在任何 checkpoint 立即检查单行：先认证原整数范数，
再尝试奇偶矛盾，无需等待全格满秩或全部行变短。
若改用 \(q\bmod8\in\{0,4\},w^2\bmod8=1\)，必须把下面的原门推导
一起纳入新的 verifier 合同，不能只增一个未证 residue mask。

原门确实进一步给
\[
4\mid q;\qquad v_3(b)=0\ \Longrightarrow\ 676\mid q.
\]
因为 \(S\equiv1\bmod4\) 使 \(T\equiv0\bmod4\)，而
\(\beta\equiv4\bmod16\)，所以 \(v_2(L)=v_2(M)=1\)；
\(v_2(A)=4\) 再给 \(v_2(q)\in\{2,4\}\)。
13 方向与 \(v_{13}(S)=0,v_{13}(A)=1\) 给
\(v_{13}(a,b)=(1,0)\)；在 \(b\) 三进单位支 \(q=\pm26a/g\)，
故 \(13^2\mid q\)。
可以按两条 A 轴分支与 q 的正负分成四个真实窄盒，重建新格。
相应精确端点脚本、Padé 恒等式和保留反轴的下一合同
在 proofs/METHOD_THRESHOLDS.md；这些方法合同不冒称已经排除下一层。

保留反轴的合同已有真实库存的独立正负控制：仍取 F3710 那条实际 \(Eu\mid N\)
源，但令相位带基点 \(r_0=3400\)、degree \(5\)、\(K=40000\)。
若错误删掉反轴，强制根的误差精确只有 \(v_3=37800\)，无法满足新精度；
保留
\[
z(q-P_5(z))\equiv Cb/2\pmod{3^{40000}}
\]
则通过，其中 \(C^2=a_0^2/(104U),C\equiv2\bmod3\)，
\(b=676(S/(3^{r_0}G))^2/(104U)\)。
此控制的 \(q\) 只是在三进域里的根剩余，原两整数平方均失败；
它验证下一必要同余及删项边界，不是 \(r_0=3400\) 的排除证明。
可运行 exploration/verify_retained_reverse_contract.py 重放。

若采用 degree 5，必须注意
\(\binom{10}{5}/4^5=63/256\) 含 \(3^2\)，因此顶系数赋值是
\(10r_0+2\)，不能写成 \(10r_0\)。
更高精度的候选参数只能在较高相位链已经认证后启用。

### 仍未证明

未构造新的桥内全原门点；未证明较浅剩余相位为空；
未认证全 Jacobian 秩、完整 MW 基、完整饱和或完整 genus-2 点集；
未证明指定陪集含共同 \(x\) 的全局有理曲线点。
本轮没有把局部点、原 stock 的部分轴或 Jacobian 类当作原 witness。

## 9. 重放与独立性

本包全部正式重放只需 Python 标准库。最短命令：

~~~bash
python3 replay.py
~~~

它重建源、端点、真实全局陪集的相位纤维，并核两张单行证书。
完整区间链及故意损坏数据的拒绝控制：

~~~bash
python3 replay.py --all --mutations
~~~

独立实现完全不导入主 verifier、生成器、LLL 或 R7 的群论程序：

~~~bash
python3 -I -B independent/replay_one_row.py --source-dir fixed_inputs \
  certificates/power_F3710_d4_s2_t0_one_row.json \
  certificates/power_G3708_d4_s2_t0_one_row.json
~~~

原实际正控制和两支负控制：

~~~bash
python3 -I -B controls/original_controls.py
python3 -I -B controls/selected_stock_controls.py
python3 -I -B controls/selected_stock_controls_second.py
python3 -I -B independent/sigma_control_replay.py 3710
python3 -I -B independent/sigma_control_replay.py 18900
python3 -I -B independent/global_sync_coset_replay.py
python3 -I -B independent/genus2_automorphism_replay.py
~~~

主实现从 Mobius 乘积重建 cyclotomic；独立实现从完整除数递归精确除法
重建。两者独立写 Taylor 检查与盒范数计算。
共同使用相同被固定的输入是必要的，不把共享一个核心 verifier 的第二次运行
称为独立复验。原生成器的浮点/GMP LLL 只产生候选数据。

10 个故意损坏控制包括改接收者、改任一端点、缩小 q 高度、
改 Hensel 系数、改关系系数、改范数、超付反轴精度、
用零多项式冒充矛盾，以及把严格小于换成等于边界；均应拒绝。

## 10. 继承、新证、未证与时长

| 类别 | 内容 |
|---|---|
| 继承后独立重建 | 三份固定输入、原接收者、stock、双端点、原锚、实际两商和 genus-2 恒等式 |
| 本轮新证 | 明确全局陪集的全原整数同步交集为空；联合 q 整数下降；单行奇偶证书；连续深相位排除；精确变量传输 |
| 本轮补充审计 | 同一 D 的全部几何自同构及非等价范围；所有 S 支撑上的联合局部高度差（含17模型缩放）；实际正负控制 |
| 明确未证 | 全桥为空、新全原 witness、全秩/全饱和、全部有理点、陪集中共同 x 的全局有理代表 |

研究起始工具时钟为 2026-12-03 07:32:11 UTC。最后一轮数学冷重放
于 09:11:27.152 UTC 完成，墙钟跨度为 **99分16.152秒**；随后工具时钟
为 09:11:42 UTC。各次程序计时和计时范围另见 TIMING.md、
receipts/timing.json 与保留的 time_log.jsonl。
墙钟跨度、各次程序 CPU 和净研究时长分别报告，绝不把并行 CPU 相加。
平台没有可独立认证的连续净研究计时器，因此不能将墙钟跨度冒称
“已核验净研究 90 分钟”。没有安排空等来凑时长。

## 参考资料

外部标准结果仅用于局部高度归一化和自同构补充论证。
本轮原整数格排除证书本身由显式整数恒等式组成。

- J. E. Cremona, M. Prickett, S. Siksek, *Height difference bounds for elliptic curves over number fields*, Proposition 5(c):
  https://johncremona.github.io/papers/CPS.pdf
- J. E. Cremona, *Computing in component groups of elliptic curves*:
  https://johncremona.github.io/papers/ANTS08.pdf
- A. V. Sutherland, *18.783 Lecture 14: Ordinary and supersingular elliptic curves* (2017):
  https://math.mit.edu/classes/18.783/2017/LectureNotes14.pdf
- A. V. Sutherland, *18.783 Lecture 21: The Hilbert class polynomial* (2015):
  https://math.mit.edu/classes/18.783/2015/LectureNotes21.pdf
- J. S. Milne, *Abelian Varieties*, Section 10 and Section 17:
  https://www.jmilne.org/math/CourseNotes/AV.pdf
- J. S. Milne, *Jacobian Varieties*, Albanese property:
  https://www.jmilne.org/math/xnotes/JVs.pdf
