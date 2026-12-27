# 基线文献与比例量词

## 1. 原页核对

本次从作者公开仓库取得扫描件，逐页核对所引陈述。仅记录链接与摘要，不在分支重发 PDF。下文只把第一份的 Theorem 5(1) 用作分布推论的外部依据。B(2) 的覆盖构造不依赖外部大阶文献。

1. Pál Erdős、M. Ram Murty (1999), [*On the Order of a (mod p)*](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/erdos-ram.pdf), CRM Proceedings and Lecture Notes 19, 87–97。扫描件 SHA-256 `75da28d20c371a3700af9c8a67130f5a8642010e74bab6ae2627bfefa64909a8`。
   - pp. 88–89，**Theorem 5(1)**。固定 $\mathbb Q^\times$ 的 rank $r$ 子群 $\Gamma$，按原文取 mutually coprime 的 $a_1,\ldots,a_r$ 生成，略去坏约化。任意 $\epsilon(x)\to0$，除去 $o(x/\log x)$ 个 $p\le x$，$\Gamma\bmod p$ 的阶 $f_\Gamma(p)\ge p^{r/(r+1)+\epsilon(p)}$。这里仅代入 $\langle9\rangle,\langle25\rangle,\langle9,25\rangle$。前二者 rank 1，后二底数互素且乘法独立，rank 2。在素域乘法群中生成群阶为 lcm。
   - p. 87，固定自然数 $a>1$、$p\nmid a$ 的 **Theorem 1** 在这份扫描件上指数印作 $1/(2+\epsilon(p))$，并写 any function tending to zero。p. 88 的 **Theorem 2** 是固定 $\delta>0$ 时 $p-1$ 在 $(x^\delta,x^{\delta+\epsilon(x)})$ 有除数的 $p\le x$ 仅 $o(x/\log x)$。因此此处直接引用 p. 89 的正增量版本，尤其 rank 2 不能写成 Theorem 2。p. 88 的 Theorem 3 另给某些 $\alpha,\delta>0$ 时 $f(p)\ge\sqrt p\exp((\log p)^\delta)$，例外 $O(x/(\log x)^{1+\alpha})$。这些都是引文范围校正，未改动任何仓库状态。
2. Francesco Pappalardi (1996), [On the Order of Finitely Generated Subgroups of ℚ× (mod p) and Divisors of p − 1](https://github.com/papparnta/pappa/blob/master/papers/J_Num_Theory_57_1996.pdf), J. Number Theory 57, 207–222，pp. 207–209，**Lemma 1.2**。扫描件 SHA-256 `efc301e345c748738a8787383bb781cf6235db4d6e13954e6172ae0f2d79131c`。原设定为乘法独立的非零整数，不是完全平方及 $\pm1$。此处仅记正生成元 $a_i>1$ 的情形，$rt^{-1/r}$ 有界时，阶 $\le t$ 的素数数目 $\ll t^{1+1/r}(2^r/r)\sum_i\log a_i/\log t$。可用 $3,5$，平方像阶与原阶至多差因子 2。此累计界和下文的密度结论是两件事。

## 2. 无须判据的正比例结论（P-WALL-04 · PROVED）

**命题。** 给定 $\kappa,\eta>0$，存在 $\gamma>0$ 及 $X_0$，使每个 $X\ge X_0$，在任意 $U\subset(X,2X]$、$|U|\ge\kappa X/\log X$ 的惰性素数集中，至少 $(1-\eta)|U|$ 颗同时有
$$
 \min(h_p,g_p)>p^{1/2+\gamma},\qquad D_p>p^{2/3+\gamma}.            \tag{E}
$$
对 $S(X,1),S(X,3)$ 可以同时取 $\kappa=1/4000$，见 [TARGETS §2](TARGETS.md) 的 P195 应用。$X_0,\gamma$ 在此**未有效化**，只作障碍判断，不代入判据常数。

**证明。** 若某 $\kappa,\eta$ 不行，对各 $j\ge1$ 递推取 $X_j>2X_{j-1}$ 和 $U_j$ 使 $\gamma=1/j$ 失败，首窗也可任意大。定义 $\epsilon(t)$ 在第 $j$ 个窗取 $2/j$，其余取 $1/\log(2+t)$。这是一个固定的趋零正函数。将 Theorem 5(1) 对上述三个固定群分别应用到 $2X_j$，例外并集为 $o(X_j/\log X_j)$。在该并集外，$2/j>1/j$ 保证两个严格不等式都成立，而失败至少需要 $\eta\kappa X_j/\log X_j$ 个例外。矛盾。

所以按题意「多数」若是固定的 51%、90% 甚至 99.99%，这个形式的要求早已无条件成立。$\operatorname{req}(C)>1/2$ 对每个 $C$ 都成立，包括直接取恒真的前提。这里的 $\gamma$ 可以依赖所要的比例。量词 $\forall\eta\,\exists\gamma$ 不给出 $\exists\gamma\,\forall\eta$，更不给出 $.580125$、$.63675$ 或 $.7734$。$d$ 随 $X$ 增大时 (P7) 的密度参数可能趋零，此时也未作统一推广。

## 3. 未核引文的清单（均为 UNVERIFIED）

以下仅作定位。外部入口受限时没有更改权限或转发请求。原文不可得的说法一律不参与本轮证明。前序 AI 记录见 [R01/S3 §§5–6](../../wave4/rounds/R01/S3-L-LIT/report.md) 与 [INPUTS](../n-tail-20261213/INPUTS.md)。

|作者、年与定位线索|核查边界|
|---|---|
|Agrawal–Pollack (2020)，[arXiv:2006.15200](https://arxiv.org/abs/2006.15200)，引言、式 (1) 线索|原文请求 CONNECT 403，公开问题的原话及有无后续突破均未核定。这里不以「仍为公开问题」作逻辑前提。|
|Kurlberg–Pomerance，题述无条件正比例结论，具体年份与定理号未核得|不把基于大素因子的结论套给 $S$。R01/S3 另列的 2013 年 Theorem 2 是条件算术平均，不能替代。|
|García–Voloch (1988)，Corollary 1 线索。Heath-Brown–Konyagin (2000)，Lemma 5 线索|等阶非零单移位或多个异陪集代表的和。后者所录条件 $h^4t<p^3$，总量 $\ll(ht)^{2/3}$。不用于零目标。|
|I. V. Vyugin、I. D. Shkredov (2012)，[Corollary 1.2](https://arxiv.org/abs/1102.1172) 线索|同一子群 $R$，$k\ge1$ 个互异非零平移，前序记录的条件为 $32k\,2^{20k\log_2(k+1)}\le r=\lvert R\rvert$ 且 $p\ge4kr(r^{1/(2k+1)}+1)$。多个平移同时命中不是单个平移的上界。|
|I. D. Shkredov (2016)，[*On tripling constant of multiplicative subgroups*](https://emis.de/ft/19629)，Lemma 1 (8) 线索|一个素域，两群大小 $r,s$，$t$ 个不同的陪集代表对，$(rs)^2t<p^3$ 且 $t\le rs/33^3$ 时所录总界 $\ll(rs\,t^2)^{1/3}$。$t=1$ 不改善幂，多素域不能拼成一个 $t$。|
|Corvaja–Zannier (2013)，[Theorem 2](https://ems.press/content/serial-article-files/31918) 线索|前序在 $\mathbb P^1$ 上对 $r,s\mid p-1$、非零目标记为 $N\le\max(3(2rs)^{1/3},12rs/p)$。本轮使用仓库的三角形支撑自证界。|

未尝试条件定理路线。不能由上述有限检索声称任一指数是文献最优。

## 4. 有限诊断（P-WALL-05 续）

运行 `python3 -I -B -S code/baseline.py`。精确用 60 次幂同时比较 (E) 两个式子，查验由 $3,5$ 到 $9,25$ 各轴和联合阶至多相差因子 2，及 $3\mid p-1$ 的符号。下表是四个**固定诊断值**的人数。没有从 Theorem 5 读出这些数值增量。

|$X$|$d$|总数|$\gamma=0$|$1/60$|$1/20$|$1/10$|
|---:|---:|---:|---:|---:|---:|---:|
|10000|1|65|64|64|60|56|
|10000|3|48|47|47|43|42|
|100000|1|724|716|714|700|682|
|100000|3|467|459|458|450|438|
|1000000|1|6366|6330|6319|6291|6219|
|1000000|3|3955|3930|3921|3901|3848|
|10000000|1|57813|57711|57679|57581|57254|
|10000000|3|34647|34572|34547|34482|34256|
