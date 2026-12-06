**同一个 catalog index 1、twist-one、\(x_2=1\) 的 mod-\(11\) seed 已全闭。** 全部 \(161{,}051=11^5\) 个真实 mod-\(121\) 父点都已归入互不重叠的首次灭绝层。**未覆盖父点为零。** 最后 16 个父点在 \(11^{10}\) 仍有原坐标根，全部在 \(11^{11}\) 灭绝。

### 完整覆盖表

首次失败于 \(11^L\) 表示该父点在 \(11^{L-1}\) 有原方程根，而在 \(11^L\) 没有。表中 \(X,Y,r,s,t\) 是 #598 的坐标，\((a,b)\) 只用于其 rank-zero 平面。 [#598 的原坐标分类](https://github.com/Samsen879/a303656/pull/598/files)

| mod-\(121\) 父点条件 | 数量 | 首次失败 |
|---|---:|---:|
| \(Y\ne2X\bmod11\) | 146,410 | \(11^3\) |
| \(Y=2X\bmod11\)，且不属于以下两种第四层可达图 | 14,410 | \(11^4\) |
| rank-zero，\(a\notin\{0,6\}\) | 99 | \(11^5\) |
| rank-zero，\(a=6\)，全部 \(b\) | 11 | \(11^6\) |
| rank-zero，\(a=0,b=0\)，即 \(h_2\) | 1 | \(11^{11}\) |
| rank-zero，\(a=0,b=1,\ldots,10\) | 10 | \(11^{11}\) |
| rank-one，\(X=1,2,6,7,9\)，全部 \(s\) | 55 | \(11^6\) |
| rank-one，\(X=4,5\)，全部 \(s\) | 22 | \(11^7\) |
| rank-one，\(X=10\)，全部 \(s\) | 11 | \(11^8\) |
| rank-one，\(X=8,\ s\ne9\) | 10 | \(11^9\) |
| rank-one，\(X=8,\ s=9\) | 1 | \(11^{10}\) |
| rank-one，\(X=3,\ s=1,2,3,4,10\) | 5 | \(11^9\) |
| rank-one，\(X=3,\ s=8\) | 1 | \(11^{10}\) |
| rank-one，\(X=3,\ s=0,5,6,7,9\) | 5 | \(11^{11}\) |

**容易重计的两处已按原坐标对齐。**

- **\(X=3\)**：#617 的 11 个第九层子纤维只投影到 6 个 mod-\(121\) 父点。#632 否决四个子纤维，#636 的七个存活子纤维与这四个严格不交，并与 #638 否决的七个完全相同。只有 \(s=8\) 的所有子纤维在第十层就灭绝。\(s=6,9\) 都有较早被否决的子纤维，但各自仍有第十层根。\(X=8\) 的唯一第九层存活父点是 \(s=9\)，由 #623 排除。 [#602](https://github.com/Samsen879/a303656/pull/602) · [#605](https://github.com/Samsen879/a303656/pull/605) · [#608](https://github.com/Samsen879/a303656/pull/608) · [#615](https://github.com/Samsen879/a303656/pull/615) · [#617](https://github.com/Samsen879/a303656/pull/617) · [#623](https://github.com/Samsen879/a303656/pull/623) · [#632](https://github.com/Samsen879/a303656/pull/632) · [#636](https://github.com/Samsen879/a303656/pull/636) · [#638](https://github.com/Samsen879/a303656/pull/638)
- **rank-zero**：#593 的 121 点是**单个** mod-\(121\) 父点 \(h_2=(114,0,41,33,44)\) 内的 mod-\(1331\) 子平面。我逐点比较了 #593 与 #577 的完整 32 坐标，并将 #590 的 11 个子点逐一对齐到同一子平面。这些子点提供 \(h_2\) 的第十层正控和第十一层否决。另十个 \(a=0\) mod-\(121\) 父点由 #644、#648、#652、#656 和上一轮 \(-\rho^3\) 证书闭合。 [#593](https://github.com/Samsen879/a303656/pull/593) · [#577](https://github.com/Samsen879/a303656/pull/577) · [#590](https://github.com/Samsen879/a303656/pull/590) · [#644](https://github.com/Samsen879/a303656/pull/644) · [#648](https://github.com/Samsen879/a303656/pull/648) · [#652](https://github.com/Samsen879/a303656/pull/652) · [#656](https://github.com/Samsen879/a303656/pull/656)

### SHA 固定的审计复验

复验实际执行了终点证书和各自的依赖链，并以五个**实际自由原坐标** \(h=(x_{27},\ldots,x_{31})\bmod121\) 为键去重。覆盖表的规范格式是按 \(h\) 的数值字典序排序，每行 `h0,h1,h2,h3,h4,L\n`，ASCII、无表头。

| 覆盖表 | 行数 | SHA-256 |
|---|---:|---|
| 全部 mod-\(121\) 父点 | 161,051 | `863cfce2edb02ffc5f4052c31bc3505cde9beff5db7f1835ec08ac6e0860cfdd` |
| 全部第四层可达父点 | 231 | `0b5b5824bf0d8322a7e0a881438fa2b2f38c806805d3334bf566178f572026d7` |
| rank-zero 平面 | 121 | `4fe8eb15d51f0c5f41f405d87853e8b511b23ac91a93736e0469f603385fc475` |

将各 PR 的 `verify.py` 或 `replay.py` 保存为 `<PR编号>.py`。`584.py` 使用 [#590 的固定前驱](https://github.com/Samsen879/a303656/blob/edb508f1e11e4068ef462613ed868d26f4b3e0ab/analysis/index1-survivor-tenth-cubic-veto/verify.py)。`rankzero11.py` 使用 [#659](https://github.com/Samsen879/a303656/pull/659/files) 的 `replay.py`（blob `fe41e004693cff6e397bad1ed70160322608c0ed`）。运行 `python3 -B audit.py FROZEN_DIR rankzero11.py`，当前目录放置编号脚本。前驱会验证[冻结求值器与目录](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)的 SHA-256。

This excludes only the specified native catalog seed and does not solve a global Gram or A303656 problem. The attached `audit.py` asserts every stated ledger checksum.
