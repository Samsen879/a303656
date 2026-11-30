**覆盖审计通过。冻结的 index-76 模 \(11\) seed，在原四标签 \((1740,1722,1688,1362)\)、twist-one、\(x_0=1\) 下首次整体灭绝于 \(11^{11}\)。** 全部 \(19,487,171\) 个真实 mod-\(121\) 父点均有确切的首次灭绝层，未覆盖父点为零。最后 11 个父点是 #345 的 \(q=4\) 线，它们在 \(11^{10}\) 仍有原坐标根。

### 首次灭绝层

| 首次无根的模数 | 完整 mod-\(121\) 父点数 |
|---|---:|
| \(11^3\) | 17,715,610 |
| \(11^4\) | 1,767,800 |
| \(11^5\) | 2,429 |
| \(11^6\) | 1,214 |
| \(11^7\) | 64 |
| \(11^8\) | 11 |
| \(11^9\) | 0 |
| \(11^{10}\) | 32 |
| \(11^{11}\) | 11 |
| **合计** | **19,487,171** |

mod-\(121\) 原系统的单位秩为 25。由冻结 seed 重建的七维仿射图给出全部 \(11^7\) 个父点，每个七位参数唯一对应一个完整 32 坐标父点。在该图上，第三层相容条件恰为
\[
(3,-2,5,1,2,8,9)\cdot t=9\pmod{11}.
\]
我从原方程重新恢复了此条件的二次系数门并核对其平移商。它留下 \(11^6\) 个父点。#205 的固定回放再给出 3,761 个第四层可达父点和 1,332 个第五层可达父点。 [#205 普查](https://github.com/Samsen879/a303656/pull/205)

这 **1,332 个第五层可达父点**按完整 32 坐标分成五个互不重叠的集合：

| 证书 | 父点数 | 逐键核对结果 |
|---|---:|---|
| #345 平面 | 121 | 首次灭绝层为 \(6,7,8,10,11\)，各有 \(33,44,11,22,11\) 点 |
| #236 | 1 | 首次灭绝于 \(11^7\)，与 #666 的 \(j=0\) 是同一个完整父点 |
| #666 / #672 | 1,181 | 首次灭绝于 \(11^6\)，包含 #666 已排除的九点；#666 的 \(j=8\) 已计入 #345 |
| #674 | 19 | 首次灭绝于 \(11^7\) |
| #678 / #683 / 第十层增量 | 10 | 三份记录的完整原坐标键一致；第八、九层有根，第十层全为零 |

五个集合的并集与 #205 回放中所有第五层可达的原坐标键**完全相等**，两侧差集均为空。第十层增量使用的十个完整第九层原坐标对照，与 #683 的十个见证具有相同 SHA-256。 [#345](https://github.com/Samsen879/a303656/pull/345) · [#236](https://github.com/Samsen879/a303656/pull/236) · [#666](https://github.com/Samsen879/a303656/pull/666) · [#672](https://github.com/Samsen879/a303656/pull/672) · [#674](https://github.com/Samsen879/a303656/pull/674) · [#678](https://github.com/Samsen879/a303656/pull/678) · [#683](https://github.com/Samsen879/a303656/pull/683)

### 固定摘要与复验

合并回放已实跑通过。#345 在合并程序中使用其 SHA 固定的原坐标账本，并核对公开复验摘要。以下总账将七位参数 \(t\in\{0,\ldots,10\}^7\) 按数值字典序排列，每个参数写一个字节，值为首次灭绝层 \(e\)。晚层账本则是按完整 32 坐标排序的 `[X,e]` 列表，用紧凑 ASCII JSON 加一个末尾换行编码。 [#345 固定账本与复验摘要](https://github.com/Samsen879/a303656/pull/345/files)

| 对象 | SHA-256 |
|---|---|
| 全部 \(19,487,171\) 个父点的灭绝层字节表 | `aa398a457fe0c9c50927529686c3bb921dc20559121c6001f38a67bc5eb81e60` |
| 1,332 条晚层原坐标记录 | `506a671b9a4aecd43682ef43c967d2e7ec0e71f920b7426a39660e8810b9d0af` |
| 参数图元数据及完整字节表 | `7a9e43c8ece873244277fcfd9cb119a2a6fe52cb8a229e25914cc9e52479e98e` |

保存下段为 `audit76.py`。`BASE` 使用 [#217 冻结目录](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)，`LEDGER` 是 #345 的 `parent_ledger.txt`。`236.py` 是 #236 的 `audit_r12_parent.py`，其余编号文件取相应 PR 的 `replay.py`。`tenth10.py` 使用 [第十层的 replay.py](https://github.com/Samsen879/a303656/pull/686/files), exact Git blob `027b5be71f78498ed2366a2c0e0d7483763b7a71`。

```sh
python3 -B audit76.py BASE LEDGER \
  236.py 666.py 672.py 674.py 678.py 683.py tenth10.py
```

Place the attached `audit.py` at `audit76.py`. The complete pinned replay was run independently, including the three SHA-256 assertions. This result concerns only the specified index-76 seed; it neither determines the remaining catalog nor establishes an integer Gram or solves A303656.
