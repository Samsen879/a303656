# #787 定理索引附录 · 第九轮

基线是 #787 草稿头 `2421fd0d4ed4c74293a696bf4acec2c7a31d87ae`，固定 FOLLOWUP blob `773ee6dff5dd3967464e9cc41873eb9710dbd649`。#878–#885 均按 PR 编号核对了题名、固定头和路径，查验时为开放且未合并的草稿。 [固定基线][787]

## 保护 Pell-250 原 +2：实际供体、惯性否决与定向符号

- **#878 的精确保护供体。** 同一保护轨道的一个显式子进程 \(k=K+Lb\) 上，\(N=t+2=2(73\cdot1319)^2CW\)，且 \(\gcd(W,73\cdot1319\cdot C)=1\)。\(C=7342297\cdot4909\cdot140015737=5046634250198207101\)，三素数均恰一次，故在任何平方移除后都留在平方自由核。独立供体 \(T(11)+17,T(14),T(23)+17\) 给 \(C=1270447226^2+1852727205^2\) 和模 \(C\) 的根 \(258880047865833644\)。全部 47 原负门本轮实跑通过。\(W\equiv2493\bmod4259\) 的非平方字符只迫使额外奇次素因子。平移 \(L/1319^2\) 的对照保留三块和原负门，却令 \(v_{1319}(N)=1\)。精确 \(K,L\) 见 [清单](manifest.json)。 [#878][878]
- **#881 的原范数否决。** 在同一供体进程内，\(69911\) 的两个根相位为 \(b=1714,4035\bmod6991\)。精确赋值一的指定子类为 \(b\equiv1714,4035\bmod488747801\)，商 \(N/69911\) 的该素数模值分别为 60089、31383。单位斜率给每阶段唯一提升，两个赋值二对照只通过本素数的门。以供体进程中的 \(b\) 为分母，所有奇赋值否决的相对自然密度是 \(139822/488754792\)。因 \(W\equiv1\bmod4\)，奇赋值的 69911 迫使另有不同惯性素数 \(q\) 奇赋值，且 \((q/71)=-1\)。 [#881][881]
- **#884 的字面指数与定向对照。** 令 \(a=(Y^2+44)/5\)，按 \(\sqrt{71}\mapsto-a\bmod q\) 定向。奇赋值素数上的 \(((-1/q),(-a/q),(q/4259))\) 乘积是 \((+,-,-)\)，所以在 \(b=0\) 也有奇赋值的负定向素数。奇 69911 的符号为 \((-,-,+)\)，除去它后是 \((-,+,-)\)。实际已移除的两个分裂素数 4909、7342297 的符号为 \((+,-,+)\)、\((+,+,-)\)，能合成 \(W\) 的三个符号。这两个素数用于检验字符区分能力，均与 \(W\) 互素。字面 \(b=0\) 的原整数范数仍未决。 [#884][884]

## 真实 Boolean 截断区间与局部尾质量

在 #553 的实际切片 \(X<n\le2X,\ n\equiv4\bmod216\) 上，保留原硬权、两素数带、空掩码、完整 \(g=1\) 和实际端点。\(E_X\) 为真 Boolean 正计数，\(E_X(Y)\) 仅把惯性素数的完整奇偶检查截到 \(Y\)。同一个定向块积以 \(\log X/(|\Omega_{X,4}|M_X^2)\) 归一化。 [#553][553]

- **#879 下端。** \(Y\to\infty,\ \log Y=o(\log X)\) 时，假阳性质量 \(E_X(Y)-E_X\sim c\log X/\log Y\)，\(c\) 是原共享相位的显式正常数。\(Y=X^{7/200}\) 时仍有 \(\liminf(E_X(Y)-E_X)>\pi C_{\rm sh}|\mathcal B|/160>0\)。更小的截断由单调性继承此失败界。有限端点筛预算使用 #874，校验脚本重算了局部禁类和严格算术缺额。 [#879][879] · [#874][874]
- **#882 上端。** \(L=\log X,\ Y=X^{9/20}e^{-w},\ 0\le w\le L/30\) 时，\(0\le E_X(Y)-E_X\ll((1+w)/L)^{5/2}\)。在活跃纤维高轴已精确，真低轴假阳性有唯一分解 \(k=a\ell r\)，\(\ell<r\) 是两个大于 \(Y\) 的不同惯性素数，\(b(a)=1\)。从下方 \(9/20-o(1)\) 即得 \(o(1)\) 误差。此上界与 \(7/200\) 失败界夹出未决区间；它没有证明离 \(9/20\) 固定正距离的截止足够。 [#882][882]
- **#885 局部真实尾质量。** 保留两素数带、两个真两平方商与 \(g=1\)，令 \(\Delta_X(A,J)\) 为校正中 \(a\le A,\ \log p/L\in J\subseteq(2/3,7/10]\) 的部分。其统一上界为
  \[
  \Delta_X(A,J)\ll
  ((1+w)/L)^2\sqrt{(1+\log\min(A,e^{2w}))/L}\,(|J|+1/L)+LX^{-1/10}.
  \]
  因而 \(a\le X^{o(1)}\) 或宽度 \(o(1)\) 的高轴子带只贡献 \(o(1)\)。真实对照 \(n=1910093620\) 用 \(a=1\)，与上述总量趋零相容。余下双素数项的两个单轴模数分别超过所筛素数的平方根，逐纤维半级分布在这里不足。还缺全校正主量、真中心化项符号及新的全局常数。 [#885][885]

## #883 共同实相位松弛的边界

同一个可变实相位 \(u\) 下，余因子 46、104 可同时通过六个有限读数及严格中高度区间 \((R^2/2,3R^2/4)\)，也可同时落在该高度带而失败于深度一。共同斜率模数是 53476639284556800。两类控制均以 \(\Pi<2^{210}\) 重现，每个宽度 \(\Pi+2\) 的实包络内，即使给定分子模 \(1\le d\le5^\nu\) 的低余数，仍可实现两类控制。这限制了仅凭有限标记和粗比值区间作否决的办法。实际 \(N/5^\nu\) 的绝对相位、两条原生取整和完整提升均未求值。 [#883][883] · [#877][877]

## 复验与已有记录

在本目录运行 `python3 -B check.py --replay-light` 可核对 23 个固定 Git blob、回执及七项轻量复验。#878 的 47 门在其固定脚本中实际执行。有限脚本与解析证明的适用范围分列于 [清单](manifest.json)，固定头、路径、blob 和依赖见 [源映射](source-map.json)，退出码、耗时和摘要见 [运行回执](receipts/light-runs.json)。

#880 在锚定草稿中已有条目。本轮只读回相同源图的两个 p20 负控标签及 `ROWS20 ca0dda47a3a04786c3818189e51cf82a2fea4c9cccb17b558494acb1bc4e736b`，与主线程独立密集回放退出码 0 的报告一致。 [#880 固定回执][880-log]

#367 的真实整数例外比例上极限保持全窗 \(224885250841757/10^{18}\) 和每个固定模 216 切片 \(227577731963248/10^{18}\)。分母分别是 \(X<n\le2X\) 的全窗整数数和该切片整数数。 [#367][367]

[787]: https://github.com/Samsen879/a303656/blob/2421fd0d4ed4c74293a696bf4acec2c7a31d87ae/analysis/research-index/FOLLOWUP.md
[878]: https://github.com/Samsen879/a303656/blob/7b3b8f0af4850465b6cb435eadffae7f569bbd39/analysis/pell250_plus2_coprime_donor_blocks/README.md
[879]: https://github.com/Samsen879/a303656/blob/e4995f02beae102ab43ce683fa0fbc5645e8de04/analysis/boolean_native_small_inert_cutoff_false_positives/README.md
[881]: https://github.com/Samsen879/a303656/blob/95a845273357ea9d26b557e2f99fb265c69c50d6/analysis/pell250_donor_residual_paired_inert_veto/README.md
[882]: https://github.com/Samsen879/a303656/blob/64acbbd94ba12e9dc44fcfdd8465892cb3c73596/analysis/boolean_native_two_large_inert_correction/README.md
[883]: https://github.com/Samsen879/a303656/blob/80f24491f4f8fd2fc29d8f59027f782424044cec/analysis/marked_triple_common_phase_relaxation_barrier/README.md
[884]: https://github.com/Samsen879/a303656/blob/18df69dfc089bf3535a684e001f7c2a5b77ca33d/analysis/pell250_oriented_residual_reciprocity/README.md
[885]: https://github.com/Samsen879/a303656/blob/35f5067a5d2c1aa53231d096d0fac411ceb226ff/analysis/boolean_native_two_prime_tail_dispersion_boundary/README.md
[877]: https://github.com/Samsen879/a303656/blob/9cbca34f9c445758d4979232f14e225b742f65a8/analysis/marked_triple_native_rounding_mixed_radix_block/README.md
[874]: https://github.com/Samsen879/a303656/blob/ceed29ef74eda1ac71be2e152f5eafca7dd2a1f7/analysis/boolean_native_endpoint_floor_cancellation/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[880-log]: https://github.com/Samsen879/a303656/blob/3cd98bb4cc34bd398eca08dc7a2bb2c45fae8fca/analysis/index14_j9_p20_fixed_chart_extinction/replay-output.txt

## 随后进展

- [#886](https://github.com/Samsen879/a303656/pull/886) 把 #873 的两候选上界推广到指定小 `k` 窗的全部正深度，普通高度的两个原生斜率仍未求值。发布端复验了原同余常量与一个异标签实际深度二对照。
- [#887](https://github.com/Samsen879/a303656/pull/887) 证明字面 Pell 余因子可与每个有限有理同余组及任一不分歧类相容于分裂素数模型。没有证明相容素数实际整除字面余因子。

以上为发布端随后检查，不计入本轮七项轻量复验。
