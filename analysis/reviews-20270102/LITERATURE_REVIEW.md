# A303656 缺口文献调研（LITERATURE_REVIEW）

- 日期：2027-01-02（UTC）
- 仓库基线：`Samsen879/a303656` main `44587dcd18dfbae079c005c22dd9b69977f4c91b`（只读，未改动）
- 性质：文献调研，不做新的数学研究。§2 的"统一命题"和几条蕴涵是我根据原文陈述做的直接推导（只用部分求和和计数），标为 [推导]，没有经过人工审阅。
- 标签：**VERIFIED** = 本轮读到了原文（arXiv、出版社页、作者稿或作者托管 PDF）中的陈述；**UNVERIFIED** = 只见过转述或只核到书目信息。
- 读取方式的限制：多数原文经 WebFetch 读取，该工具返回的是抽取后的文本，有时是转述而不是逐字原文。凡是"逐字"核对的（用 pdftotext 直接读 PDF 文本）单独注明。定理编号和不等式形状都核过；个别常数在 OCR/抽取中乱码的，已在表里注明"建议人工对照原页"。

---

## 1. 一页结论

**(a) A303656 本身：没有找到任何证明、反例，也没有 almost-all 或正密度以上的结论。** OEIS A303656 仍写作猜想：Sun 验证到 2×10¹⁰，林嘉敏（Jiao-Min Lin）扩到 2.4×10¹¹（2022-07-30），Sun 2018-06-05 悬赏 3500 美元（VERIFIED，OEIS 页，最后修改 2027-01-02）。DeepMind formal-conjectures 也把它列为未解决。

**同类问题里也没有 almost-all 结论。** 最接近的几条：

- Crocker (2008) 证明：对每个 k≥2，有无穷多正整数不能写成两平方加至多两个 k 的幂。按他 pp.262–263 的说法：k≡3,7 (mod 8)（**包括 k=3**）时例外有正密度；k≡5 (mod 8) 中有一族无穷多个 k（例子 5、13、29、61）的例外是否有正密度未知。k=2 的构造用的是模 4 余 3 的素数 pᵢ 与 ord_{pᵢ}2 组成的同余系，也就是仓库 (N) 型覆盖在底数对 (2,2) 上真的存在。
- Platt–Trudgian (arXiv:1610.01672) 把"两平方加至多两个 2 的幂"的例外密度列为公开问题（Question 2）。
- 正面只有正比例型结果：Radomskii (arXiv:2504.09954 v7；以及 arXiv:2609.38207 处理乘积 b₁^{u₁}⋯b_d^{u_d}) 给出正比例的 n 有很多表示。

所以，**"两平方加两个不同固定底数的幂"的 almost-all 结论在文献里没有出现过**，这是本轮最重要的负面发现。对比一下：相同底数 (3,3) 已知有正密度的例外，(2,2) 有覆盖型例外，所以仓库要证的东西必须真正用到 3 和 5 不同这一点。

**(b) 三条缺口都没有被解决，也都不等价于某个有名猜想。但它们各自被已知猜想蕴涵：**

| 缺口 | 被什么蕴涵（已核） | 无条件现状 |
|---|---|---|
| G1 | **GRH**：Pappalardi, JNT 57 (1996) Thm 2.3，所需的 Kummer 域 ℚ(ζ_d,9^{1/d}) 已含在仓库的 GRH₉,₂₅ 里；**Murty–Srinivasan (1987) p.81 Remark** 的猜想 Σ_{p<x}1/f_a(p)=O(x^ε)；**MSS Conj. 1.4 上半** | 停在 1/2 屏障。Agrawal–Pollack 原话："a new idea will be required to replace 1/2 with 1/2+δ"。在 S 上，借大素因子得到 p^{0.677} 的办法按构造失效 |
| G2 | **MSS Conj. 1.4 上半**（仓库 P-WD3-18），以及更弱的 SO_{3v}（P-WD3-19） | 逐项 BCZ/Corvaja–Zannier/Levin 只给 ε·d 级别，差一个幂；没有找到任何平均定理 |
| G3 | 在 GRH 下仍缺一条"Kummer 族上按指标平均的 Brun–Titchmarsh"型不等式。文献中最接近的是 Järviniemi–Teräväinen (arXiv:2010.01789) 的 Conjecture 1.9：他们在一维类比里也需要在 GRH 之外再加 PCC 或这条猜想 | GRH 的逐域误差在 C≍X^{1/4} 处已超过主项；Thorner–Zaman 型无条件 Brun–Titchmarsh 所需的 x 远大于这里的范围 |

**(c) 统一命题（[推导]）。** G1 和 G2 都可以由同一个更干净的命题推出：

> **SO (small-order count).** For every δ>0, #{p prime : ord_p 9 ≤ N} ≪_δ N^{1+δ}.

它等价于 ω(∏_{n≤N}(9ⁿ−1)) ≪ N^{1+δ}，是 MSS Conjecture 1.4 上半（ω ≤ K·N log N）的弱化。用部分求和还可以得到 SO ⇒ Murty–Srinivasan 猜想。G3 不在这条线上：我没有找到从 SO 推出 G3 的办法，G3 的核心是 Kummer 族 Chebotarev 的"中间区间"问题（§3.3）。所以诚实的说法是：**三条缺口背后是两件事**。一件是"阶很小的素数有多少"（SO 型，管 G1、G2），另一件是"共同指标在 p^{1/4} 附近的素数按权求和"（平均 Brun–Titchmarsh 型，管 G3）。两者的共同点是：同一组阶数据被许多不同素数共用的频率，恰好落在 GRH 也给不出控制的范围。

**(d) 哪些子命题可能可做（详见 §6）：** G1 作为 GRH 推论可以直接写成引理（文献现成）；G2 的 §7 素数对命题有 Ailon–Rudnick 和 Corvaja–Zannier 型的函数域或高度工具可借；G3 可以先在一维（单底数）情形检验 Järviniemi–Teräväinen 的框架能否移植。三条无条件的完整形式都应视为超出现有工具。

---

## 2. 精确陈述

记 p 为素数，p≡3 (mod 4)（在 ℤ[i] 中惰性），p>5。h_p=ord_p 9，g_p=ord_p 25，H_p=max(h_p,g_p)，D_p=lcm(h_p,g_p)=|⟨9,25⟩ mod p|，M_p=(p−1)/2，C_p=M_p/D_p（共同指标）。两阶都整除 M_p。

### 2.1 G1（T 一侧，来源：n-tail CLAIMS P-NTAIL-196；wall WALL.md §2、REPORT.md §2）

**Statement (G1).** Let β=0.453 and a_*=1−β/2=0.7735. For X≥2 let
S(X) = { p : X<p≤2X, p≡3 (mod 4), and ℓ^j ≤ X^β for every prime power ℓ^j dividing p−1 }.
Then for every fixed a<a_*,
  #{ p∈S(X) : max(ord_p 9, ord_p 25) ≤ p^a } = o(#S(X))  (X→∞).
(The repository also uses the version on the subprogressions d | p−1 for admissible odd d ≤ e^{Q/100}, and a positive-proportion version at the threshold X^{a_*}/(10⁴φ(4d)√log X).)

**中文解释。** 在 p−1 的每个素数幂因子都不超过 X^{0.453} 的惰性素数中，绝大多数 p 满足 9 或 25 的阶至少有一个超过 p^{0.7734}。仓库证明的是 T ⇒ G1（P196，AI 推导），所以 G1 是 T 的**必要条件**，不是充分条件：证出 G1 推不出 T，但 G1 若不成立，T 就被否定。仓库 P195 证明 #S(X) ≫ X/log X，因此"几乎所有素数"型结论都能直接限制到 S 上。

### 2.2 G2（WD3 一侧，来源：wd3 REPORT §2.1、§3.3、§7）

固定 0<v≤0.001，u=v/12，V=log X，
C=X^{1/3+3v/2}，Y=X^{1/2+3v/4}，T=X^{1/2+71v/30}。
𝒟_v(X) = { d squarefree : C<d≤Y, every prime factor of d lies in (X^u, X^{43v/20}] }。
对 d∈𝒟_v(X)，令 A_d = gcd(Φ_d(9), Φ_{2d}(5))，ω₃(n) = n 的满足 ℓ>3、ℓ≡3 (mod 4) 的不同素因子个数。

**Statement (G2 = (S)).** For each fixed v∈(0,0.001],
  (1/#𝒟_v(X)) Σ_{d∈𝒟_v(X)} ω₃( gcd(Φ_d(9), Φ_{2d}(5)) ) = o_v( X^{97v/60} log X ).
Equivalently (repo P-WD3-21, using #𝒟_v ≍_v Y/V): the number of primes ℓ≡3 (mod 4) with ord_ℓ 9 = ord_ℓ 25 = d ∈ 𝒟_v(X) and 5^d ≡ −1 (mod ℓ) is o_v(T).

**中文解释。** 对 d>P⁺(d)²，ℓ | A_d 当且仅当 ord_ℓ 9 = d 且 ord_ℓ 5 = 2d（本原因子，不会混入 ℓ | d）。所以 (S) 问的是：在约 Y/log X 个指定的无平方因子阶 d 上，平均每个 d 有多少个"两个底数同阶、且 5 取负号"的惰性素数。要求的平均值只有 X^{O(v)}，而逐项平凡界（BCZ：log A_d ≤ εd）给出的是 d^{1−o(1)}，差一个固定的幂。

**Statement (G2′, §7 pair statement).** With q=P⁺(d) and, for 1≤t≤q−1,
M_{d,t} = ω₃( gcd(A_d, 9^{d/q} − 25^{td/q}) ),
  Σ_{d∈𝒟_v(X)} ((q−1)/d) Σ_{t=1}^{q−1} M_{d,t}(M_{d,t}−1) = o_v(X^{24v/5} log X).

**中文解释。** 这里数的是**两个不同素数** ℓ≠ℓ′ 具有同一阶 d，并且在最大素因子 q 处"同斜率"（9^{d/q} ≡ 25^{td/q} 对两者同时成立）的有序对。仓库（DIRECTIONS (41)）称这条就足以无条件推出整类 (JZ2)。

### 2.3 G3（GRH 一侧，来源：grh REPORT §3.1.1–3.1.4 (5600)、§6、HANDOFF）

(5600) 本身是一个有限维优化（Gram/半正定约束、删格集、对所有截点 J 取 sup），这里不复述。它实际要求的算术输入有三块：

**(a) 桥段同 top 素数对和。** 写 D_p = q^a r（q=P⁺(D_p)，q^a‖D_p）。需要对 2^{41}<p,p′≤2^{256} 的有序对（含对角），只在 q_p = q_{p′} 时求和
  𝔊_ax = Σ κ_q I([r,r′]) Γ_pΓ_{p′} / (q^{a+a′}[r,r′]) · min{Z_p, Z_{p′}}。
注意 1/(q^{a+a′}[r,r′]) = (r,r′)/(D_pD_{p′})，所以这是一个**只在同一 top 素数内配对、带 gcd 权的倒数阶对和**，需要给出带显式常数的上界（预算 .1011…）。

**(b) 远段大指标一阶和。** 对 p>2^{256}，主要的两项权重是 C_p·1_{C_p^6>X}/p 和 (h g)^{−2/3}·1_{指标积大}。按 REPORT §6.2，障碍在 C≍X^{1/4}：相应 Kummer 域 ℚ(ζ_C, 9^{1/C}, 25^{1/C}) 的次数约为 C²φ(C)≍X^{3/4}，GRH 下每个域的误差约为 √X·log，乘上权重 C/M 再对这一带的 C 求和后不趋于零。

**(c) 跨截点的共同见证。** (5600) 要求对所有截点同时成立，并共用同一批实际素数的"低位方向"。REPORT §6.5 的原话是：GRH 没有"对每个真实方向轨道提供可直接代入 (5659) 的统一重数界"。

**Extracted arithmetic requirement (G3\*).** Assume GRH for the fields ℚ(ζ_m, 9^{1/u}, 25^{1/v}) (u,v | m) and their compositum with ℚ(i). Show, with explicit constants small enough for (5600), that
  Σ_{C odd, X^{1/4−η}<C≤X^{1/4+η}} (C/X) · #{ X<p≤2X : p splits completely in ℚ(ζ_C, 9^{1/C}, 25^{1/C}) } → 0
uniformly over dyadic X, together with the analogous same-top pair sum (a) and a uniform bound on how many distinct primes share the same (D, q, low-direction) data.

**中文解释。** 按启发式，每个 C 的素数个数约为 X/(C³ log X)，总和非常小。但 GRH 给的误差是 √X 级，而无条件的 Brun–Titchmarsh 只能用 p≡1 (mod C)，丢掉 C² 因子。两条路都不够，这正是 Hooley 型"中间区间"在 rank 2、带权情形下的版本。

### 2.4 统一命题（[推导]）

**Statement (SO_δ).** #{ p : ord_p 9 ≤ N } ≤ K_δ N^{1+δ} for all N≥2.

等价说法：ω(∏_{n≤N}(9ⁿ−1)) ≪ N^{1+δ}，或者 Σ_{n≤N} ω(Φ_n(9)) ≪ N^{1+δ}。

1. **SO_δ（任意 δ>0）⇒ G1，且对任意 a<1 都成立。** 对 p∈(X,2X]，H_p ≤ p^a 推出 h_p ≤ (2X)^a，所以个数 ≤ K_δ(2X)^{a(1+δ)} = o(X/log X) = o(#S(X))，只要 a(1+δ)<1。
2. **SO_{3v} ⇒ G2。** 这是仓库 P-WD3-19 的陈述（AI 推导，本轮只复算了指数）：N_v(X) ≤ #{ℓ: h_ℓ ≤ Y} ≪ Y^{1+3v} = X^{1/2+2.25v+O(v²)} = o(X^{1/2+71v/30})。
3. **SO_δ ⇒ Murty–Srinivasan 猜想** Σ_{p<x}1/f_9(p)=O(x^{δ′})：对 N<x 部分求和。
4. **MSS Conj. 1.4 上半 ⇒ SO_δ（对所有 δ）。** MSS 上界是 N log N。
5. **GRH 不推出 SO（就所查文献而言）。** GRH-Chebotarev 只在指标 ≲√p 时给出控制，而 SO 数的是 p 可以大到 9^N 的素数，这些素数的指标约为 p/N。
6. **G3 与 SO：未见蕴涵关系。** G3 的障碍在 p^{1/4} 附近的共同指标，而 SO 管的是极小阶区间。

---

## 3. 每条缺口最接近的已知结果与差距

### 3.1 G1

| 结果 | 精确陈述（出处） | 标签 | 与 G1 的关系 |
|---|---|---|---|
| Erdős–Murty (1999) Thm 5(1) | 秩 r 子群 Γ（两两互素生成元），对任意 ε(x)→0，除 o(x/log x) 个 p≤x 外 |Γ_p| ≥ p^{r/(r+1)+ε(p)}。CRM Proc. Lecture Notes 19 (AMS, 1999) 87–97，pp.88–89 | 仓库 SOURCES 据扫描件核过；本轮扫描件 SHA-256 与仓库记录一致（75da28d2…），但 PDF 无文字层，本轮未能再读，**UNVERIFIED（本轮）** | 秩 1 给出 1/2+ε(p)：**弱于** G1（需要 0.7734） |
| Agrawal–Pollack, arXiv:2006.15200 Thm 1.1 | a,b 乘法无关时，对几乎所有 p，a、b、ab、a²b、ab² 中至少一个的阶 > p^{8/15}/exp(2√log p)；引言："a new idea will be required to replace 1/2 with 1/2+δ" | **VERIFIED**（arXiv v1；未见期刊版） | **弱于** G1：需要五个元素，指数 8/15<0.7734；而且说明单元素超过 1/2 是公开问题 |
| Matthews (1982) BLMS 14, 149–154 | |⟨a,b⟩ mod p| ≥ p^{2/3}/log p 对几乎所有 p | **UNVERIFIED**（付费墙；转述见 Agrawal–Pollack 引言，VERIFIED 转述） | D_p ≥ p^{2/3} 只推出 H_p ≥ p^{1/3}，**远弱于** G1 |
| Kurlberg–Pomerance (2005) Acta Arith. 119, 149–169（DOI 10.4064/aa119-2-2；arXiv math/0405120）Lemma 19–20 | Baker–Harman：正比例素数有素因子 q|p−1，q>p^{0.677}；因此正比例素数 ord_p(e)>p^{0.677} | **VERIFIED**（arXiv） | 依赖 p−1 的大素因子，而 S 按定义排除了它，**不适用** |
| 同文 Theorem 23（GRH） | 1≤y≤log x 时 #{p≤x: ord(e,p) ≤ p/y} ≪ π(x)/y + x log log x/log²x | **VERIFIED** | GRH 下 **蕴涵** G1 |
| Pappalardi (1996) JNT 57, 207–222，Thm 2.3（GRH for ℚ(ζ_d,a^{1/d})） | 对任意 ψ→∞，除 O(π(x) log ψ(x)/ψ(√x)) 个外 |Γ_p| ≥ p/ψ(p) | **VERIFIED**（作者托管扫描件，OCR 对例外项的准确形状不清，建议人工对照） | GRH 下 **蕴涵** G1；仓库 grh GRH.md §4 也已指出这一点 |
| Murty–Srinivasan (1987) Canad. Math. Bull. 30(1), 80–85（DOI 10.4153/CMB-1987-012-5），p.81 Thm 4 后 Remark | "It is probably true that Σ_{p<x} 1/f_a(p) = O(x^ε) for every ε>0"；Thm 4(ii)：O(x^{1/4}) 就推出 Artin | **VERIFIED（逐字，pdftotext）** | 该猜想 **蕴涵** G1（个数 ≤ X^a·Σ1/h ≪ X^{a+ε}） |
| Kim, arXiv:1509.01752 | 转述：Murty–Srinivasan 证 Σ_{p<x}1/ℓ_a(p)=O(√x)；Pappalardi 改进到 O(√x/log^{1+γ}x)；Kurlberg–Pomerance 证正比例 ℓ_a(p)>p^{1/2+γ} | **VERIFIED（转述层）** | O(√x) 只给出 G1 中 a<1/2 的情形 |
| Kurlberg, arXiv:math/0202053 Thm 2（GRH） | 双曲 A∈SL₂(ℤ)：至多 O(x/(log x·f(x)^{1−ε})) 个 p≤x 使 ord_p(A)<p/f(p) | **VERIFIED**（预印本，期刊信息未核） | 矩阵版类比，同样依赖 GRH |
| Just–Pollack (2021) NYJM 27, 600–614 | 比较 ord_p α 与 ord_p β 的大小（order-dominance）；只有"无穷多 p"型结论 | **VERIFIED** | 两个阶的联合分布，方向不同，不给大阶 |

**差距。** 无条件已知的最好结果，在任何正密度素数集上都是 1/2+ε(p)（Erdős–Murty 转移，仓库 P-WALL-04）；五个元素时是 8/15。G1 要的是两个元素中至少一个超过 0.7734，而且是在按构造排除了"大素因子技巧"的光滑移位素数上。这属于 Agrawal–Pollack 所说的需要新想法的范围。G1 在文献里**没有独立名字**，但它是 GRH 和 Murty–Srinivasan 猜想的直接推论。

### 3.2 G2

| 结果 | 精确陈述 | 标签 | 与 G2 的关系 |
|---|---|---|---|
| Murty–Séguin–Stewart (2019) JNT 194, 8–29，DOI 10.1016/j.jnt.2018.06.017 | Conj. 1.4：非退化二阶递推 u_n，存在 C₁,C₂>0 使 C₁N log N ≤ ω(∏_{n≤N, u_n≠0} u_n) ≤ C₂N log N；Thm 1.2：>(1−1/√2−ε)N；Thm 1.3（Lucas）：≥N−9 | **VERIFIED**（UWSpace accepted manuscript，2018-06-28 稿）。arXiv:1711.06410 v1 中同一猜想编号为 **Conjecture 2.3** | 上半 **蕴涵** G2；下界方向无关 |
| Bugeaud–Corvaja–Zannier (2003) Math. Z. 243, 79–84，DOI 10.1007/s00209-002-0449-z | a,b 乘法无关，任意 ε>0，n 充分大时 gcd(aⁿ−1,bⁿ−1) < exp(εn) | 原文 **UNVERIFIED**（付费墙；作者 .ps 无法解析）。三处独立转述一致：Ailon–Rudnick、Corvaja–Zannier 2005、Corvaja–Rudnick–Zannier（均 VERIFIED 转述） | 逐项界，代入后差一个固定的幂，**弱于** G2 |
| Corvaja–Zannier (2005)，arXiv math/0311030（Monatsh. Math. 144, 203–224 按仓库） | Thm 1：Γ⊂𝔾_m²(ℚ̄) 有限生成，p,q 互素非常数且不同时在原点为零；对每个 ε>0，h(p(u,v)/q(u,v)) < h(p:q:1) − ε max{h(u),h(v)} 的解的 Zariski 闭包是有限个一维子环面平移之并加有限集；Cor. 1；(1.3) | **VERIFIED**（arXiv；期刊信息未核） | 同为固定 ε 的线性尺度，**弱于** G2 |
| Corvaja–Rudnick–Zannier, arXiv math/0309215 | Thm 1：A∈Mat_d(ℤ) 非例外，则 ord(A,N)/log N → ∞；Lemma 4：与 BCZ 型 gcd 界等价 | **VERIFIED**（arXiv；期刊 CMP，本轮未核卷页） | A=diag(9,25) 时 ord(A mod p)=D_p，只给对数级下界 |
| Ailon–Rudnick (2004) Acta Arith. 113, 31–38，DOI 10.4064/aa113-1-3（arXiv math/0202102） | Thm 1：f,g∈ℂ[t] 乘法无关，则存在多项式 h 使 gcd(f^k−1,g^k−1) | h 对所有 k；若 gcd(f−1,g−1)=1，则除有限个真算术级数 d_iℕ 外 gcd=1。Conjecture A：整数 a,b 乘法无关且 gcd(a−1,b−1)=1 时，有无穷多 k 使 gcd(a^k−1,b^k−1)=1 | **VERIFIED**（arXiv） | 函数域版是 G2 的"理想形态"；整数猜想只管无穷多个 k，不管平均，且 (9,25) 有 gcd(8,24)=8 |
| Silverman (2005) Monatsh. Math. 145, 333–350（arXiv math/0407415 v2） | Thm 2（在 ℙⁿ 沿光滑余维 r≥2 子簇 V 的 blowup 上假设 Vojta）：对任意 ε>0 有非零 g，使 g(x)≠0 的本原整向量满足 gcd(f_i(x)) ≪ (max|x_i|^ε · |x₀⋯x_n|′_S)^{1/(r−1)} 型上界 | **VERIFIED**（arXiv；不等式在抽取中部分乱码，结构与仓库转录一致，建议人工对照指数） | 条件性的 ε·d 尺度，**弱于** G2 |
| Levin (2019) Invent. Math. 215, 493–533，DOI 10.1007/s00222-018-0831-z | Thm 1.1：Γ⊂𝔾_m^n 有限生成，f,g 互素且不同时在原点为零，则在有限个真代数子群平移之外 log gcd(f(u),g(u)) < ε max h(u_i) | 原文 **UNVERIFIED**；转述见 Grieve–Wang arXiv:1902.09109（VERIFIED 转述，与仓库一致） | 同上 |
| Nguyen-Dang, arXiv:2606.07959 v2 (2026-08-25) | gcd(aⁿ−1,bⁿ−1) 满足常系数线性递推当且仅当 a,b 乘法相关 | **VERIFIED**（摘要；仓库所引 TeX 的 Thm 2.2 未再读） | 结构性结果，无平均，**无关** |
| Corvaja–Zannier, arXiv:2608.28255 v1 (2026-08-28)，附录 D. Masser | 摘要：有理函数在有理点上的值域；高度与整性中 gcd 估计起作用；Masser 附录给出"相关 gcd 的有效估计" | **VERIFIED（摘要）**；Thm 3.2 正文未再读 | Masser 的**有效** gcd 估计值得读，但仍是逐项界 |
| Järviniemi, arXiv:1912.02554 Thm 1.1、Cor. 1.2（GRH） | 有理数 a_i≠0,±1：ord_p(a₁)=…=ord_p(a_k) 对无穷多 p 成立，当且仅当两种乘法障碍不同时出现；此时密度存在且为正；正有理数时总成立 | **VERIFIED** | 说明 h_p=g_p 的素数在 GRH 下有**正密度**，但都是小指标的。G2 数的是阶≈X^{1/2}、素数可以大到 exp(X^{1/4}) 的区间，**方向相反** |
| Schinzel–Wójcik (1992) | 无条件：ord_p a = ord_p b 对无穷多 p 成立 | **UNVERIFIED**（经 Järviniemi、Just–Pollack 转述） | 存在性，不计数 |
| Moree–Stevenhagen, arXiv math/9912250（JNT 85 (2000) 按 MSS 引文） | GRH 下 b∈⟨a mod p⟩ 的素数密度存在，等于正有理数乘 S=∏(1−p/(p³−1)) | **VERIFIED**（摘要） | 两变量 Artin，密度层面，**无关**于 G2 的计数 |
| Granville–Pappalardi, arXiv:2601.10296 v2 (2026-04-11) | Prop. 3：{(m,n): aᵐ≡bⁿ (mod p)} = S(u,v,L)∩ℤ²_{≥0}，L=lcm(ord_p a, ord_p b)；Cor. 1：gcd(aᵐ−bⁿ,Q)>1 对全部 (m,n) 成立当且仅当对应的三元组构成二维覆盖系统；§1.2 (vi)：a+b 为奇数时 aᵐ+bⁿ 不可能被有限个素数覆盖 | **VERIFIED**（arXiv v2） | (N) 的**乘法**（子环面）类比；(N) 是**加法**曲线 3^A+5^B≡z 的版本，文献中未见 |
| Jha–Nath–Tron, arXiv:2408.05820（现为 v4，2026-10-05；仓库核的是 v3） | gcd(n,u_n)^λ 的矩 | **VERIFIED（摘要）** | 指标侧，**无关** |
| Kovač–Luca, arXiv:2506.04883 v4 | 摘要只提 f(2n)/f(n)→∞ 猜想 | 摘要 VERIFIED；仓库所引 "Conjecture 2：ω(Φ_d(2)) ≤ 10 log d" 正文未读，**UNVERIFIED** | 若成立（对底数 2），是 SO 的单底数强化类比 |

**差距。** 所有已知的无条件工具都是逐项的 ε·d 界，对平均没有任何节省。能推出 (S) 的只有 MSS 型（或更弱的 SO 型）猜想，这些都未证。G2′ 的素数对形式在文献里没有找到对应物；函数域里的 Ailon–Rudnick 是"gcd 有界"这一理想形态的唯一严格版本。

### 3.3 G3

| 结果 | 精确陈述 | 标签 | 关系 |
|---|---|---|---|
| Grenié–Molteni, arXiv:1709.07609 v2，Thm 1.1 / Cor. 1.2（GRH） | L/K Galois，群 G，共轭类 C：|(|G|/|C|)ψ_C(x) − x| ≤ √x[(log x/(2π)+2) log Δ_L + (log²x/(8π)+2) n_L]（x≥1）；π_C 版见 Cor. 1.2 | **VERIFIED**（期刊信息未核） | 这正是仓库需要的显式 GRH-Chebotarev 常数来源；但它本身就说明误差是 √x 级，在 C≍X^{1/4} 处无法支付 |
| Grenié–Molteni (2016) Math. Comp. 85, 889–906，DOI 10.1090/mcom3031 | GRH 下 |ψ_K(x)−x| 用次数和判别式的显式上界 | **VERIFIED（摘要）** | 素理想定理版 |
| Bach–Sorenson (1996) Math. Comp. 65, 1717–1735 | ERH 下 abelian E/K 中指定 Artin 符号的最小一次素理想范数上界；最小素数 p≡m (mod q) 小于 2(q log q)² | **VERIFIED（摘要）** | 最小素数型，不是计数型 |
| Oesterlé (1979) Astérisque 61, 165–167 | 书目信息 | 书目 **VERIFIED**，内容 **UNVERIFIED** | 3 页的报告 |
| Lagarias–Odlyzko (1977) Durham 会议文集 | — | **UNVERIFIED**（未找到开放全文） | — |
| Thorner–Zaman, arXiv:1606.09238 Thm 1.1 | 无条件 π_C(x,L/F) ≪ (|C|/|G|)Li(x)，要求 x ≫ D_K^{246}Q^{185} + … | **VERIFIED** | 对 ℚ(ζ_C,9^{1/C},25^{1/C})，取 K=ℚ(ζ_C) 时 D_K 约为 C^{φ(C)}，远大于 X，**不适用** |
| Järviniemi–Teräväinen, arXiv:2010.01789 | 在 GRH 加 PCC（或 Conj. 1.9：Kummer 族 ℚ(ζ_m,(ba^{−r})^{1/m′}) 上、y≥m·exp((log m)^{1/2}) 的均方 Brun–Titchmarsh）下，aⁿ−b 对密度 1 的 n 是合数。作者明言 GRH 误差 ≥√y，处理 y≈m^{1+δ} 是 Conj. 1.9 的实质 | **VERIFIED** | **结构上最接近 G3**：一维覆盖问题在同一"中间区间"也需要超出 GRH 的假设 |
| Pappalardi (1997) Math. Comp. 66, 853–868，DOI 10.1090/S0025-5718-97-00805-3 | GRH 下 r 个乘法无关数生成 𝔽_p* 的素数个数的渐近式 | **VERIFIED（摘要）** | 秩 r Artin 的无权计数可行；G3 的困难来自权重 C/p 放大了误差 |
| Kurlberg–Pomerance (2013) "On a problem of Arnold"，arXiv:1108.5209 Thm 2（GRH） | (1/π(x))Σ_{p≤x}ℓ_g(p) = ½c_g x + O(x/(log x)^{1/2−1/log log log x}) | **VERIFIED**（期刊 Algebra & Number Theory 7 (2013)，按检索结果，未逐页核） | 平均阶，一阶层面 |

**差距。** 就所查文献，**没有**一个在 GRH 下对 C≍x^{1/4} 的秩 2 Kummer 族、按权重 C/p 求和、带显式常数的上界。最接近的是 Järviniemi–Teräväinen 把同类"中间区间"列为一条独立猜想。这意味着 G3 很可能确实**需要 GRH 之外的输入**，而不只是常数优化。仓库 REPORT §6.2 自己也说"不能把这种估计的局限表述为 GRH 与 (3900) 的逻辑独立性"，这一点仍然成立，文献也没有给出独立性结果。

---

## 4. A303656 本身的相关文献

| 文献 | 内容 | 标签 |
|---|---|---|
| OEIS A303656（Sun，2018-04-27） | 猜想 a(n)>0 对 n>1；验证至 2.4×10¹¹（Lin，2022-07-30）；悬赏 3500 美元（2018-06-05） | **VERIFIED** |
| Z.-W. Sun, *Restricted sums of four squares*, arXiv:1701.05868 v10 (2019-10-10) | 摘要末句提出本猜想 | **VERIFIED**（摘要；期刊版本未核） |
| google-deepmind formal-conjectures, OEIS/303656 | 形式化陈述，状态为 open | **VERIFIED** |
| R. C. Crocker, *On the sum of two squares and two powers of k*, Colloq. Math. 112 (2008) 235–267，DOI 10.4064/cm112-2-3 | 对每个 k≥2 有无穷多例外；Thm 1（k=2，偶数，用 p_i≡3 (mod 4) 与 ord_{p_i}2 的同余系加 Lemma 1 的 2^α 放大）；Thm 2（k≡2 mod 8, k≥10）；Thm 3（k≡5 mod 8）；pp.261–263 正密度讨论（k≡3,7 mod 8 正密度；k≡5 mod 8 的一族 k，如 5、13、29、61，正密度未知） | **VERIFIED**（PDF 抽取文本，部分公式乱码） |
| Crocker, Pacific J. Math. 36 (1971) 103–107；Pan, Acta Arith. 148 (2011) 55–61 | 无穷多奇数不是 p+2^a+2^b；Pan：个数 ≫ N^{1−ε} | **UNVERIFIED**（经 Platt–Trudgian 转述） |
| Platt–Trudgian, arXiv:1610.01672 | Thm 1：535903 是最小的不能写成两平方加至多两个 2 幂的 n>1；2^α·1151121374334 都是例外；Question 1–3（密度问题公开） | **VERIFIED** |
| T. Foo, arXiv:1610.05274 | 范数集加若干个 2 或 p 的幂的例外无穷性；转述 Crocker 对 N₀≡0 (mod 36) 的放大引理 | **VERIFIED** |
| Dietmann–Elsholtz, arXiv:1607.02614 | x²+y²+z^k 的例外构造（k≥3），不涉及固定底数幂 | **VERIFIED** |
| R. Burns, arXiv:1708.03930 | ℤ_n 中两平方加幂；§5 给出两平方加一两个 2 幂的例外密度下界（如 12.125%） | **VERIFIED**（摘要层） |
| A. Radomskii, arXiv:2504.09954 v7 (2026-08-27)；arXiv:2609.38207 | Romanoff 型：正比例的 n 有 ≥c(log x)^{d−1/2} 个"两平方 + 幂（积）"表示 | **VERIFIED** |
| Y. Ding, arXiv:2503.22700 | p+⌊a^k⌋ 等的度量版本；squarefree+幂的 almost-all（对几乎所有实数 a） | **VERIFIED** |
| Järviniemi–Teräväinen, arXiv:2010.01789 | 见 §3.3，覆盖型问题在 GRH+PCC 下的 almost-all | **VERIFIED** |
| Zenodo 24707894、24698244（标题：*Sun's Two-Squares Conjecture (OEIS A303656): Positive-Density Multiplicity in Exponent Rectangles*；*Positive density for a special case of Sun's conjecture … a²+b²+3^c+1*） | 只见到检索标题，均为正密度型 | **UNVERIFIED**（zenodo.org 被本环境网络策略拒绝，fetch 服务也限流） |

**结论。** 就所查范围，A303656 的研究只有计算验证和正比例型结果，本仓库的条件 almost-all 归约在文献里没有先例。

---

## 5. 补核结果表

| 仓库原引用（位置） | 正式出处 | 本轮标签 | 与仓库转录是否一致 |
|---|---|---|---|
| MSS 2019 Conj. 1.4（wd3 REPORT §2.2、CONDITIONAL），托管于 mrammurty-ai GitHub | DOI 10.1016/j.jnt.2018.06.017；accepted manuscript：UWSpace handle 10012/14034（uwaterloo.ca PDF，2018-06-28 稿） | **VERIFIED** | **一致**（Conj. 1.4、Thm 1.2 的 (1−1/√2−ε)N、Thm 1.3 的 N−9、非退化定义）。注意 arXiv:1711.06410 v1 的编号不同（Conj. 2.3） |
| Murty–Srinivasan 1987 Remark（wd3 LITERATURE §2.2） | Canad. Math. Bull. 30(1) 80–85，DOI 10.4153/CMB-1987-012-5 | **VERIFIED（逐字）** | **一致** |
| Erdős–Murty 1999 Thm 5（wall SOURCES、wd3 LITERATURE §5） | CRM Proc. Lecture Notes 19 (AMS 1999) 87–97；未找到 DOI | 本轮 **UNVERIFIED**（扫描件无文字层） | 扫描件 SHA-256 与仓库记录一致；内容未能再核 |
| Pappalardi 1996 Lemma 1.2（wall SOURCES、wd3 LITERATURE §5；grh POWER 标 UNVERIFIED） | JNT 57 (1996) 207–222，article no. 0044（作者托管于 papparnta.github.io，大概率是作者页，归属未独立确认） | **VERIFIED**（OCR 丢符号，界的形状为 t^{1+1/r}/Σlog a_i 型） | 与仓库一致；grh POWER.md 的 UNVERIFIED 可以改为已核 |
| BCZ 2003（wd3 LITERATURE §3，原文 UNVERIFIED） | Math. Z. 243 (2003) 79–84，DOI 10.1007/s00209-002-0449-z | 仍为 **UNVERIFIED**（原文）；三处独立转述 VERIFIED | 转述与仓库一致（乘法无关，gcd<exp(εn)） |
| Corvaja–Zannier 2005 Thm 1（经 AlexenderSokolov 语料库的 2026 重述） | arXiv math/0311030 | **VERIFIED**（arXiv 原文） | **一致**；早期原文现已可由 arXiv 直接核 |
| Levin 2019 Thm 1.1、3.1 | Invent. Math. 215 (2019) 493–533，DOI 10.1007/s00222-018-0831-z | **UNVERIFIED**（未找到开放版本）；Grieve–Wang 转述 Thm 1.1 | 转述一致 |
| Silverman 2005 Thm 2（仓库经 Yasufuku 转写） | Monatsh. Math. 145 (2005) 333–350，DOI 10.1007/s00605-005-0299-y；arXiv math/0407415 v2 | **VERIFIED**（arXiv） | 结构一致。原文 Thm 2 没有列出正规交叉条件（在 Thm 6 中）；仓库写"与坐标超平面并横截"，建议人工核对 |
| Ailon–Rudnick 2004 Thm 1、Conj. A（经 plasma-ai/erdos 索引） | Acta Arith. 113 (2004) 31–38，DOI 10.4064/aa113-1-3；arXiv math/0202102 | **VERIFIED** | **一致** |
| Nguyen-Dang 2026 Thm 2.2（经 AlexenderSokolov 语料库 TeX） | arXiv:2606.07959 v2 | 摘要 VERIFIED；Thm 2.2 未再读 | 摘要一致 |
| Corvaja–Zannier 2026 Thm 3.2 | arXiv:2608.28255 v1 | 摘要 VERIFIED | 摘要一致；另发现 Masser 附录有有效 gcd 估计 |
| Jha–Nath–Tron Thm 1.4（经语料库 TeX v3） | arXiv:2408.05820（现为 v4） | 摘要 VERIFIED | 版本已更新，Thm 1.4 编号需在 v4 复核 |
| Kovač–Luca Conj. 2（经 plasma-ai 索引） | arXiv:2506.04883 v4 | 摘要 VERIFIED；Conj. 2 **UNVERIFIED** | 摘要未提 Conj. 2 |
| Granville–Pappalardi §1、(vi)（经语料库 TeX） | arXiv:2601.10296 v2 | **VERIFIED** | **一致** |
| Agrawal–Pollack（wall SOURCES §3：原来 CONNECT 403） | arXiv:2006.15200 v1 | **VERIFIED** | 新核：Thm 1.1 与"需要新想法"的原话 |
| Kurlberg–Pomerance（wall SOURCES §3：年份定理号未核） | Acta Arith. 119 (2005) 149–169，DOI 10.4064/aa119-2-2；arXiv math/0405120 | **VERIFIED**（Lemma 19–20、Thm 23） | 新核 |
| Vyugin–Shkredov（wall SOURCES §3） | arXiv:1102.1172 v1 | 摘要 VERIFIED | 摘要：交集 ≪ |R|^{1/2+α_k}，条件 |R| ≤ p^{1−β_k}；仓库所录显式条件未再核 |
| Corvaja–Zannier 2013 "Theorem 2"（wall SOURCES §3） | J. Eur. Math. Soc. 15 (2013) 1927–1942 | **VERIFIED**（ems.press） | **编号不一致**：𝔽_p 上单位根解的计数是 **Corollary 2**，不是 Thm 2。m₁=m₂=m 时所转述的界是 max(3√3/2·m^{2/3}, 12m²/p)，与仓库的 3(2rs)^{1/3} 常数不同，建议人工核对 |
| García–Voloch 1988、Heath-Brown–Konyagin 2000、Shkredov 2016（wall SOURCES §3） | — | 仍 **UNVERIFIED**（本轮未查，不在本次清单中心） | — |
| 有效 Chebotarev：Lagarias–Odlyzko 1977、Oesterlé 1979、Bach–Sorenson 1996、Grenié–Molteni（grh SPLIT/DYADIC 标 UNVERIFIED） | 见 §3.3 | Grenié–Molteni 2019 型 VERIFIED（Thm 1.1 显式常数）；Bach–Sorenson VERIFIED（摘要）；Oesterlé 只核书目；Lagarias–Odlyzko UNVERIFIED | 仓库未使用它们的常数，无冲突 |
| openai/math：*The abc conjecture*、*Vojta's conjecture and strong Bombieri–Lang*（2026-12-11；wd3 LITERATURE §4 "已核预印本陈述"） | github.com/openai/math preprints/ | 仓库 README（2026-10-29 缓存）称结果是"raw research data"，可能有问题。**现状（二手来源，UNVERIFIED）：** Wikipedia《abc conjecture》（2026-12-28 缓存）称 Lean 形式化由 Andrew Sutherland（MIT）独立编译通过，但"两份形式化截至 2026 年 12 月仍待确认是否忠实于问题陈述"；matweb.cz（2026-12-14）称"没有一份被数学界接受"；Yao Xu 的 Bombieri–Lang exposition（GitHub cadamcat，2026-12-25）称未见对 OpenAI Vojta/Bombieri–Lang Lean 开发的独立检查报告，MathDB 仍列为 open。**未找到公开的人工审稿意见，也未找到反驳。** | — | 仓库对两份预印本的使用（只作比较、不作依据）仍然合适。即便 abc 成立，仓库已指出它不给 (S) |

**关于非正式托管：**

- `mrammurty-ai/mrammurty-ai.github.io` 的 index.html 内容是 Ram Murty 的 Queen's 主页（含 2026–2027 课程），而 mast.queensu.ca/~murty/ 现在会重定向走。所以它很可能是作者主页的新址，但归属未能独立确认（GitHub 用户页被限流）。
- `AlexenderSokolov/cross-theory-formal-database` 的 README 自称"人类数学作者题证库"，是第三方汇编。
- `plasma-ai/erdos` 是 Erdős 问题的第三方记录。

上表已把能换的都换成了 DOI 或 arXiv。

---

## 6. 可能可做的子命题及理由

1. **G1 作为 GRH 推论（可做，几乎现成）。** 直接用 Pappalardi 1996 Thm 2.3 或 Kurlberg–Pomerance 2005 Thm 23，加上 #S(X) ≫ X/log X。所需的域 ℚ(ζ_d,9^{1/d}) 已含在仓库的 GRH₉,₂₅ 里。这条引理能把 "T 的必要条件 G1" 从 UNRESOLVED 改为 CONDITIONAL，但它不推进 T。
2. **把 G1、G2 统一到 SO 下写成一条条件定理（可做）。** SO 是 MSS Conj. 1.4 上半的弱化，是比 MSS₉ 更弱、更干净的假设。这是一次改写，不是新进展。
3. **G2′ 的函数域类比（值得一试）。** 把 9、25 换成 𝔽_q[t] 中乘法无关的多项式，Ailon–Rudnick Thm 1 给出 gcd 有界，相应的"同阶同斜率素数对"可以直接计数。这能检验 (41)→(JZ2) 的归约在"理想情形"下是否自洽，但不给整数情形的任何界。
4. **Masser 的有效 gcd 估计（值得读）。** Corvaja–Zannier arXiv:2608.28255 附录。如果它给出 ε 对 d 的显式依赖，就能检验仓库 LITERATURE §4 提到的"取 ε=d^{−1+O(v)}"是否可能，即使预期仍远不够。
5. **G3 的一维试验（值得一试）。** 先在单底数、无权重的情形检验 Järviniemi–Teräväinen Conj. 1.9 是否正好补上仓库在 C≍X^{1/4} 处缺的东西。如果是，G3 可以重述为"GRH + 一条已在文献中出现的平均 Brun–Titchmarsh 猜想 ⇒ (5600)"，这比现在的 (5600) 干净得多。
6. **不建议做的：** 无条件 G1（需要突破 1/2 屏障）、无条件 SO 或 MSS（公开问题）、无条件 (S)。文献中没有任何工具能给出幂次节省。

---

## 附：检索范围

**数据库和站点：** arXiv（abs/pdf/html）、OEIS、AMS（Math. Comp.）、IMPAN（Colloq. Math.、Acta Arith.）、Cambridge Core、EMS Press、Numdam、UWSpace、NYJM、Semantic Scholar 的 PDF 镜像、作者主页（Dartmouth/Pomerance、Pollack、Pappalardi、Murty 镜像）、Wikipedia 和新闻（仅用于 openai/math 现状）、GitHub（openai/math、cadamcat）。

**没能使用的：** api.semanticscholar.org 和 zenodo.org 被本环境的网络策略拒绝，所以 forward citation 只能靠关键词检索完成，不完整；doi.org 和 github.com 的 fetch 被限流；MathSciNet、zbMATH 和各出版社付费全文未尝试绕过。

**关键词（节选）：** "a^2+b^2+3^c+5^d"、"3^c+5^d" Sun conjecture、sum of two squares and two powers、x^2+y^2+2^a+3^b almost all、Crocker two powers of k、Romanoff two squares、order modulo p smooth shifted primes、near-primitive roots、Agrawal and Pollack、Erdős Murty order of a mod p、Kurlberg Pomerance periods power generator、problem of Arnold、sum 1/ord_p、Murty–Séguin–Stewart、two-variable Artin、simultaneous primitive roots Matthews、equality of orders Järviniemi、Schinzel Wójcik、average gcd(a^n−1,b^n−1)、common primitive divisors cyclotomic gcd、Ailon Rudnick、Bugeaud Corvaja Zannier、Levin Vojta blowups tori、Silverman generalized gcd、Corvaja Rudnick Zannier periods of matrices、Kurlberg unimodular matrices order、Granville Pappalardi two dimensional covering、composite values shifted exponentials、r-rank Artin、explicit Chebotarev GRH Grenié Molteni、Bach Sorenson、Oesterlé、Lagarias Odlyzko、Chebotarev Brun–Titchmarsh Thorner Zaman、OpenAI abc Vojta preprint review。

---

## 补记（2027-01-02，放行 Semantic Scholar 与 Zenodo 之后）

**Forward citation（Semantic Scholar API，2019 年以后的引用）。** 只列出与 G1–G3 可能相关的条目。除注明者外均只核到标题或摘要，不改变 §1 的任何结论。

- **Agrawal–Pollack（arXiv:2006.15200）被引 4 次：** Järviniemi, *Orders of algebraic numbers in finite fields*（arXiv:2106.09813）；*Higher-degree Artin conjecture*（Q. J. Math. 2024，DOI 10.1093/qmath/haae012）；另外两条无关（其中一条是 Zenodo 条目）。**没有找到改进 1/2 屏障或 8/15 的工作。**
- **MSS（arXiv:1711.06410）被引：**
  - *A note on the two variable Artin's conjecture*（JNT 2024，DOI 10.1016/j.jnt.2024.03.008）
  - C. L. Stewart, *On prime factors of terms of binary recurrence sequences*（arXiv:2206.01275，Acta Arith.）。摘要只说给出 P⁺(u_n) 的下界，属下界方向。
  - Järviniemi–Teräväinen（已列于 §3.3）
  - *Unified treatment of Artin-type problems*（arXiv:2202.11329）
  - *Variations on a theme of Schinzel and Wójcik*（arXiv:2102.00370）
  - Just–Pollack（已列于 §3.1）

  **没有找到证明 Conj. 1.4 上半或任何 N^{1+δ} 型上界的工作。**
- **Järviniemi（arXiv:1912.02554）被引：**
  - *On the Schinzel–Wójcik problem under Hypothesis H*（Math. Proc. Camb. Phil. Soc. 2025）
  - *A problem in comparative order theory*（arXiv:2107.08998）
  - *Simultaneous elements of prescribed multiplicative orders*（arXiv:2103.04822）

  这些都是存在性或密度型，方向与 G2 相反。
- **BCZ（DOI 10.1007/s00209-002-0449-z）与 Ailon–Rudnick 被引：** 大多是 Vojta 型或 gcd 型的逐项推广，例如 Levin、Grieve–Wang、Yasufuku 2026、arXiv:2411.06050、arXiv:2110.01751。值得一提的是：
  - Campagna–Dill–Wilms, *Arithmetic unlikely intersections in powers of the multiplicative group*（arXiv:2607.15741）**VERIFIED**：Conj. 5.1 把"约化落入子群概形"的规模 Σ mult·deg·log N(Z) 限定为 ε·C(H)^{dim V}+c；Thm 5.4 证明了 dim V=1 的情形（依赖 Corvaja–Zannier）。这是 G2′"约化落入指定子环面"的自然框架，但量级仍是 ε·C(H)，**不是平均节省**。
  - Varjú, *On the multiplicative group generated by two primes in ℤ/Qℤ*（arXiv:2104.04367，摘要层）：用 S-adic subspace theorem 研究 ⟨p₁,p₂⟩ 回到小代表元的情形，与 S-unit 差的 gcd 相关。
- **Granville–Pappalardi（arXiv:2601.10296）被引 1 次：** *On integers not representable as ±p±a^k or ±p±a^k±a^ℓ*（arXiv:2612.48630，未读），属 Crocker 型例外构造。
- **Platt–Trudgian 被引：** 其中 Sun 的 *Restricted sums of four squares* 已正式发表，DOI 10.1142/S1793042119501045（Int. J. Number Theory）。
- **Semantic Scholar 中另有一批 2026 年 Zenodo 条目引用上述论文**，题目与本项目主题接近，例如 *An effective common divisor bound for two rational almost units*、*A numerical obstruction to the primitive-support criterion for the Ailon–Rudnick coprimality conjecture*、*Complete matchings of large simple primitive prime divisors of cyclotomic values*。它们看起来是未经审阅的自存档稿，本轮未读，**UNVERIFIED**。
- **Järviniemi–Teräväinen 与 Radomskii 的被引列表** 被 API 限流（HTTP 429），没有取到。

**Zenodo。** 放行后 zenodo.org 的 API 持续返回 HTTP 429（限流），间隔 30 秒重试两次仍然如此。两份 A303656 记录（24707894、24698244）仍只知道标题，继续标 **UNVERIFIED**。
