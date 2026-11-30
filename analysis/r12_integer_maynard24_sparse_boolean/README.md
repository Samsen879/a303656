# Prove a sparse growing family of true integer Boolean hits with a fixed even-slope sieve

固定斜率 \(24\) 的变体可以闭合。关键是把**筛权的构造**与**素数进程的计数**分开。前者可逐字使用 Maynard 对奇斜率模型的 Lemmas 7.4–7.5。后者须把式 (35)–(38) 改成完整模数 \(24W[d,e]\)，并在所有伴随因子 \(m\) 上共用一个例外素因子。重算末端 Cauchy–Schwarz 后，还可把上一轮的目标数下界加强为
\[
\boxed{X\exp\!\big(-O((\log X)^{1/3})\big)}
\]
个实际目标，每个至少有 \(\gg(\log X)^{1/10}\) 个真两平方标签。这里仍是稀疏目标族。

### 1. 固定输入与筛权

令 \(L=\log x\)，\(k\le L^{1/5}\)，考察互异的 \(L_i(j)=24j+b_i\)，其中 \(0<b_i<x,\ b_i\equiv5\bmod24\)。假定对每个惯性素数存在同时避开所有 \(L_i\) 根的余类。按原文取
\[
W=\prod_{\substack{p\le2L^{1/3}\\p\equiv3(4)\\p\ne p_0}}p,\qquad
R=x^{1/10},
\]
并选 \(v_0\bmod W\) 避开各行。令 \(\nu(\ell)\) 为模 \(\ell\) 的联合根数。筛权支撑于 \(d<R\) 且与 \(Wp_0\) 互素的惯性支撑平方自由数。

对每个进入筛权的 \(\ell\)，变换 \(j\mapsto24j\bmod\ell\) 可逆。故 \(24j+b_i\) 的 \(\nu(\ell)\) 与**奇斜率**模型 \(j+b_i\) 完全相同。后者也可容许，模 \(3\) 直接取 \(j=0\)，其他惯性素数沿用该变换。于是对奇斜率模型调用 Lemmas 7.4–7.5 所构造的同一组权 \(\lambda_d\)。记
\[
Q_0=\sum_{d,e}\lambda_d\lambda_e
       \prod_{\ell\mid[d,e]}\frac{\nu(\ell)}{\ell},
\qquad
Q_1=\sum_{d,e}\lambda_d\lambda_e
       \prod_{\ell\mid[d,e]}\frac{\nu(\ell)-1}{\ell-1}.
\]
这些引理给出 \(Q_0\gg1\)、\(\max_d|\lambda_d|\ll L^{k/2}\) 及
\[
Q_1\gg k^{-1/2}L^{1/2}\frac{\varphi(W)}W Q_0.
\]
令 \(w_j=\mathbf1_{j\equiv v_0(W)}
(\sum_{d\mid\prod_i L_i(j)}\lambda_d)^2\)。式 (30)–(32) 的整数地址仍为模 \(W[d,e]\)，故
\[
\mathcal W:=\sum_{x<j\le2x}w_j=\frac{x}{W}Q_0+O(x^{1/5+o(1)}).
\]
[Maynard，Lemmas 7.1、7.4–7.5](https://arxiv.org/pdf/1910.13384)

### 2. 式 (35)–(39) 的逐项替换

只数 \(L_i(j)=mP\) 的真命中，其中 \(m<x^{1/3}\) 的素因子全为 \(1\bmod4\)，\(P\) 是素数。该分解唯一，因为 \(P>24x^{2/3}\)。固定 \(i,m\) 以及 \(l=[d,e]\)，对应素数条件为
\[
\frac{24x+b_i}{m}<P\le\frac{48x+b_i}{m},\qquad
P\equiv m^{-1}(24v_0+b_i)\pmod{24Wl}
\quad\text{在其模 }24W\text{ 的投影上}.
\]
模 \(l\) 的条件另行附加。完整 \(24W\) 来自 \(j-v_0\) 的整除条件，尤其在 \(3\mid W\) 时含所需的额外三进位。上面已强制 \(P\equiv1\bmod4\)。对每个 \(\ell\mid l\)，联合禁根有 \(\nu(\ell)\) 个，其中恰一个映到 \(P=0\)，即第 \(i\) 式的根。故模 \(24Wl\) 恰有 \(\prod_{\ell\mid l}(\nu(\ell)-1)\) 个可计单位地址。

令 \(E(U;q)=\max_{(a,q)=1}\max_{y\le U}|\pi(y;q,a)-\pi(y)/\varphi(q)|\)，取 \(U=50x/m\)。这给出式 (36) 的替代式
\[
\frac{\pi((48x+b_i)/m)-\pi((24x+b_i)/m)}{\varphi(24W)}
\prod_{\ell\mid l}\frac{\nu(\ell)-1}{\ell-1}
+O\!\left(k^{\omega(l)}E(U;24Wl)\right).
\]
先保留带符号的 \(\lambda_d\lambda_e\) 汇总主项，只有余项取绝对值。由此得到的式 (39) 主项是
\[
\frac{Q_1}{\varphi(24W)}
\sum_{i,m}\bigl[\pi((48x+b_i)/m)-\pi((24x+b_i)/m)\bigr].
\tag{1}
\]
每个括号由普通素数定理统一地 \(\asymp x/(mL)\)，而所用分裂素数支撑 \(m\) 的倒数和 \(\gg\sqrt L\)。后一界也可直接用小分裂素数的 \(\prod(1+1/p)\)，按其自然权重抽取平方自由 \(m\)，用 \(\mathbb E\log m\ll\log(\text{素数截断})\) 把固定比例权重留在 \(m<x^{1/3}\)。对大 \(x\)，\(3\mid W\) 且 \(W\) 为奇数，所以 \(24/\varphi(24W)=2/\varphi(W)\)。 [Maynard，Lemma 7.2，式 (35)–(41)](https://arxiv.org/pdf/1910.13384#page=11)

### 3. 式 (38) 中共用的 \(p_0\) 与误差

对整个 \(x\) 固定参数 \(D_0=\exp(a\sqrt L)\)，其中 \(a>0\) 是足够小的常数。对导子 \(\le D_0\)、高度 \(\le\exp(\sqrt L)\) 使用经典零自由区和一次 Landau–Page 排除。若有例外导子，令 \(p_0\) 为其最大素因子。标准导子下界 \(f(\log f)^4\gg L\) 及实本原导子的平方自由奇部给 \(p_0\gg\log L\)，尤有 \(p_0>3\)。无例外时取任一大于 \(2L^{1/3}\) 的素数。这个选择与 \(m,i,d,e\) 无关。 [Ford–Maynard–Tao，Lemma 2.1](https://arxiv.org/pdf/1511.04468)

具体地，在全部 \(x^{2/3}\le U\le50x\) 上有
\[
\sum_{\substack{q\le x^{21/100}\\(q,p_0)=1}}E(U;q)
\ll Ue^{-c\sqrt L}.
\tag{2}
\]
小导子部分在上述固定高度应用显式公式。对 \(y\ge Ue^{-c'\sqrt L}\)，零自由区给指数损失，更小的 \(y\) 用平凡界即可。选 \(a\) 足够小，吸收小导子的数目。大导子部分用最大型 Vaughan 界按导子二进分组，除以块导子尺度后给
\[
(\log U)^{O(1)}
 \bigl(U/D_0+x^{21/100}\sqrt U+U^{13/14+\epsilon}\bigr).
\]
取固定 \(\epsilon<1/14\)，因 \(x^{21/100}<U^{1/3}\)，后两项有幂节省。由本原导子提升回模数只损失对数幂，可用 \(\sum_{f\mid q,\ q\le Q}1/\varphi(q)\ll\log(2Q)/\varphi(f)\)。这证明了所需的统一尺度版本。 [Sedunova，Proposition 1](https://arxiv.org/pdf/1705.06660)

每个实际模数 \(q=24Wl\) 都小于 \(x^{21/100}\)，并且与 \(p_0\) 互素。\(l\mapsto q\) 单射。固定平方自由 \(l\) 时，\([d,e]=l\) 至多有 \(3^{\omega(l)}\) 种归属。连同根数误差，用 Cauchy–Schwarz、(2) 和 \(E(U;q)\ll UL/q\) 得
\[
\begin{aligned}
\sum_l(3k)^{\omega(l)}E(U;24Wl)
&\le\left(\sum_l E(U;24Wl)\right)^{1/2}
     \left(\sum_l(9k^2)^{\omega(l)}E(U;24Wl)\right)^{1/2}\\
&\ll U\exp\!\left(-\tfrac c2\sqrt L+O(k^2\log L)\right).
\end{aligned}
\]
第二个和只需 \(\prod_{\ell\le x^{1/5}}(1+9k^2/\ell)\)。再乘 \(\lambda_{\max}^2\)、求和 \(i,m\)，用 \(\sum_m U\ll xL\) 与 \(k^2\log L=o(\sqrt L)\)，总误差为 \(O(xe^{-c_1\sqrt L})\)。它小于 (1) 所给的 \(\gg\sqrt{k}\,xQ_0/W\) 主项。

### 4. Cauchy 步与实际目标窗

令 \(H_j\) 为真正两平方命中条数。上面证明 \(\sum_j w_jH_j\gg\sqrt k\,\mathcal W\)。取足够小的绝对常数 \(c_2>0\)，令 \(G=\{j:H_j\ge c_2\sqrt{k}\}\)。因为 \(H_j\le k\)，移去 \(G\) 外贡献后有
\[
|G|\gg\frac{\mathcal W^2}{k\sum_jw_j^2}.
\]
四个平方自由除子的最小公倍数 \(l\le x^{2/5}\)，每个素因子至多有 \(15\) 种归属。忽略 \(j\bmod W\) 只会扩大第四次权和，实际整数根计数至多 \(2xk^{\omega(l)}/l\)。因此
\[
\sum_jw_j^2
\ll xL^{2k}\prod_{\ell\le x^{2/5}}(1+15k/\ell)
\le x\exp(O(k\log L)).
\]
保留 Cauchy 中的 \(k\) 因子，得到 \(|G|\gg x/(k W^2\exp(O(k\log L)))\)。由于 \(\log W=O(L^{1/3})\)，这给出开头加强的计数尺度。

原生取 \(k=\lfloor(\log X)^{1/5}/2\rfloor\)、\(s_i=3^{2i}+5^5\)（\(2\le i\le k+1\)）。取 \(A\equiv11\bmod216\) 为大于 \(\max_i s_i+432\) 的最小整数，置 \(b_i=(A-s_i)/9\)、\(x=\lfloor(2X-A)/432\rfloor\)。则 \(n=216j+A\) 将 \(x<j\le2x\) 送入 \(X<n\le2X\)。模 \(3\) 每式恒为 \(2\)。对惯性 \(p>3\)，选择 \(216j+A\equiv5^5\bmod p\)，所有商同时为 \(-3^{2i-2}\not\equiv0\bmod p\)。因此可容许性成立，且每个真商命中乘回 \(9\) 后仍为真命中。

### 短原生控制

取四条 \(d=5\) 标签、\(n=266555\)。复验同时检查 \(24W\) 的三进重叠，以及模 \(11,19\) 从 \(16\) 个禁地址删至 \(9\) 个单位地址。



Replay the explicit control: `python3 -I -S -B verify.py`.
