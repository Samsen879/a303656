# #787 定理索引附录 · 第八轮

锚定 #787 草稿头 `5949d9fe385e4d938dea8bb1ca4f5c0db1dc0dbb`，固定 FOLLOWUP blob `5250b7305a586518b4c193b964d4bd82ee0d72a0`。#872–#876 均按 PR 编号核对了题名、头和文件路径，查验时为开放且未合并的草稿。 [固定基线][787]

## #876 · 单图模 11^19 完整计数

**十支只剩 \(\lambda=4,7\)，各 \(11^{45}\) 个原坐标根，总计 \(2\cdot11^{45}=145780967370206104285805733575523678758880278902\)。** 范围沿用 #845 和 #853 的同一固定源图：index 14，\(j=9\)，twist 1，\(x_0=1\)，标签 \((1740,1722,1688,1362)\)，\(\alpha=(1,47,9,0)\)，首键 \((8,10,3,0,5)\)，未约化中心 \((41,32,3,0,5)\)，交点 \((6,2)\)，截面 \((4,6,1,0,\ldots,0)\)。#845 在模 \(11^{17}\) 排除了该图的 20 个非交点块，#853 的十支各有 \(11^{43}\) 个模 \(11^{18}\) 根。 [#845][845] · [#853][853] · [#876][876]

消去旧正规门后，24 参数截面上的原行除法数位为 \((F_{29},F_{30},F_{31})/11^{18}\equiv(7(\lambda-5/\lambda)^2,0,0)\bmod11\)，行号从零计。八个非零数位正是该层首次灭绝的八支。两支的原 \(F_{28}\) 新位沿 \(e_8\) 的斜率分别为 \(-1,1\)，另一门的单位系数为 7。顺序解两位得每支 \(11^{22}\) 个场解，每场解有 \(11^{23}\) 个原坐标尾位。原 Jacobian 秩 27 给出每支 \(11^{40}\) 个可提升的模 \(11^{18}\) 父根，每父 \(11^5\) 个孩子。该层须保留六次项及早期正规修正的二次反馈。模 \(11^{20}\)、无限提升及其他源图仍待判定。 [#876 固定证明][876]

| 证据 | 范围 |
|---|---|
| 主线程的独立冻结密集回放 | 退出码 0，模 \(11^{19}\) 账本 SHA-256 为 `254aef2b71004b474e7557808f467c4f6dc16a07eb5948b00bcae03787ee2d5e`，模 \(11^{18}\) 重建摘要仍为 `871990a2dcae546c7fa7a008a26e4c9737775b2e5f54bdda80346039ff8697f3`。主线程报告 33 行原坐标控制均通过；回放耗时未提供。 |
| 本轮小型复验 | 重算十支的场位、权重和根数，核对公开摘要与发布回执。重跑固定 `verify_raw.py`，\(\lambda=1\) 负控 33 行通过 \(11^{18}\) 且下一位为 `{14: 7, 15: 4, 28: 4, 29: 2}`，任意一次顶位扰动均保留原末三行。 \(\lambda=4\) 正控 33 行通过 \(11^{19}\)。 |
| 发布端另一支原坐标正控 | \(\lambda=7\) 的坐标 SHA-256 为 `66514f06609d2e8b8d2827e1a90f2f5717784146e094f2cb2363c1cc9fa7a665`。该坐标向量未附在固定原坐标脚本中，本轮据发布说明和主线程回执记录。 |

公开密集回执是节选，含全部十条 LAM、两条 DENSE LIVE 和两层摘要。复验入口和四个脚本的固定头、blob 见 [源映射](source-map.json)。本轮核对了四项 wrapper 输入 SHA-256 及 #771 的固定算术栈，密集枚举沿用主线程回放。 [公开回执][876-log]

## 公式与范围边界

- **#872 → #875，奇核的信息界。** 对 \(t+2=2d^2w\)，固定有理式 \(A(Y,Z)/B(Y,Z)\) 若分母在 \(w\) 模下可逆且平方为 \(-1\)，则 \(w\) 整除八维迹代数中 \(A^2+B^2\) 的乘法行列式分子。该域不含 \(i\)，故分子非零，可能的奇核有效有界。每个固定 \(w\) 的整数点有限性来自 genus-one 曲线和 Siegel，未给出例外指数上界。具体配方 \(Y,Y/35\) 的整除上限分别为 74、1392986，结合保护门后两者全轨道失败。
- **#875 的可变公式高度。** 用 \(T=50Z\)，八基底的约化整系数高度为 \(H\)，则 \(w\le(2C)^8H^{16}\)，其中 \(C=3616305\)。若 \(A,B\) 各有确定奇偶性，则 \(w\le(2C)^4H^8\)。一般指数 16 在大素数核且已给模根时可达到；这种压缩使用已知根。实际 \(k=23\) 只有 \(73^2\) 块的模根 \(4553\) 被压为高度一，剩余奇核和保护原范数未决。 [#872][872] · [#875][875]
- **#873，普通高度深度一的两个待判候选。** 用原 \(g=5^\nu,T=(h_1-h_2)/G,\delta=(H-h_1)/G,p=rg\)。对精确区间 \(|k|\le g^3/(1000T^2)\)，其端点大于 \(10^{11}\) 且小于 \(g/2\)，余因子 2、12、14、22 全部排除。余因子 46、104 各至多一个偶斜率 \(s_r=2\lfloor\tfrac12+pT/[2(p^2+\delta)]\rfloor\)，严格半径在平局时排除两侧。单位导数给出唯一 \(k\bmod g\)，再查三处零读数、实商、六标记和 \(0<W_0^2+V^2\le H/G\)。本轮只验六张零标记表、整数不等式与小型真高度对照。两条原生舍入和提升尚未算出，区间外没有计数结论。 [#873][873]
- **#874，带真互素门的几何端点抵消。** 固定原低带素数 \(q\)，在原高带的任意短子区间平均 \(p\)，对 \(d\le X^{1/8}\)、\((d,q)=1\)、\(q\nmid h\) 的商进程，在 \(1\le |j|\le X^{1/160}\) 上保留慢相位得指数和 \(O(PX^{-1/200})\)。左右实际端点的加权有符号取整误差为 \(O(PX^{-1/250}/\log X)\)，包括端点正落商点的情形。用 \(\gcd(k,(kq-h)/p)=\gcd(k,h)\) 展开完整 \(g=1\) 门，配合大除子尾和共根例外预算。固定同余门亦可汇总。真两平方指示 \(b(k)b((kq-h)/p)\) 的联合波动仍未控制，中心化余项的符号和全局常数仍待定。 [#874][874] · [#866][866] · [#553][553]

## 便携复验

在本目录运行 `python3 -B check.py --replay-light` 可核对 27 个固定 Git blob、四个 wrapper 输入、十个场标签并重跑五项轻量控制。可用 `--stack "$FIXED_771_STACK"` 另查算术栈。每项实跑的退出码、耗时和输出 SHA-256 见 [回执](receipts/light-runs.json)，定量范围见 [清单](manifest.json)。未重跑 #848 的 47 门全套，#872/#875 本轮实际执行的是各自的小脚本。

#367 的真实整数例外率上极限保持全窗 \(224885250841757/10^{18}\) 和每个固定 mod-216 切片 \(227577731963248/10^{18}\)。分母各为 \(X<n\le2X\) 的全窗整数数和该切片整数数。 [#367 固定结果][367]

[787]: https://github.com/Samsen879/a303656/blob/5949d9fe385e4d938dea8bb1ca4f5c0db1dc0dbb/analysis/research-index/FOLLOWUP.md
[845]: https://github.com/Samsen879/a303656/blob/4db3f99855e621a6a9f2e9ab0aff5dddef1464ed/analysis/index14_j9_p17_complete_chart_row29/README.md
[853]: https://github.com/Samsen879/a303656/blob/97287deacad4d04170515a453bd204f75fef8ebf/analysis/index14_j9_p18_hyperbola_branches/README.md
[872]: https://github.com/Samsen879/a303656/blob/be02e1e625924275be5ba6c70ee8cf6d85df629f/analysis/pell250_odd_core_rational_recipe_norm_cap/README.md
[873]: https://github.com/Samsen879/a303656/blob/26c231cf55cef758b30e35f5b6af86cda594daed/analysis/marked_triple_depth_one_two_rounded_candidates/README.md
[874]: https://github.com/Samsen879/a303656/blob/ceed29ef74eda1ac71be2e152f5eafca7dd2a1f7/analysis/boolean_native_endpoint_floor_cancellation/README.md
[875]: https://github.com/Samsen879/a303656/blob/2a108d4fd0150e77177494f46f21fc20753e2c6c/analysis/pell250_sharp_odd_root_coefficient_height/README.md
[876]: https://github.com/Samsen879/a303656/blob/b08c3eadf936b39021a070503f56cab9a1d895d0/analysis/index14_j9_p19_two_surviving_branches/README.md
[866]: https://github.com/Samsen879/a303656/blob/83609bd97a8afa21b5a1a7794db190fd93a53be9/analysis/boolean_moving_prime_shortline_kernel/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[876-log]: https://github.com/Samsen879/a303656/blob/b08c3eadf936b39021a070503f56cab9a1d895d0/analysis/index14_j9_p19_two_surviving_branches/replay-output.txt

## 随后进展

[#877](https://github.com/Samsen879/a303656/pull/877) 为 #873 的两次真实取整给出精确有限混合进制判据；发布端已重算本地筛表和边界两种对照，但两个原生位块本身仍未求值。此项不计入本轮五项轻量复验。

- [#880 的后续固定图结论](https://github.com/Samsen879/a303656/blob/3cd98bb4cc34bd398eca08dc7a2bb2c45fae8fca/analysis/index14_j9_p20_fixed_chart_extinction/README.md)：本轮原快照中的 `11^20` 未决项随后已解决。两支原第 29 行的下一位恒为 2，无任何 `11^20` 原坐标根。发布端独立全系数 `ROWS20 ca0dda47a3a04786c3818189e51cf82a2fea4c9cccb17b558494acb1bc4e736b` 与两个独立 33 行对照均通过。其他图和整个 `j=9` 父球不在覆盖范围。
