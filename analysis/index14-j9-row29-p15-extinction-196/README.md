# Exact row-29 extinction of 196 further native j9 charts at 11^15

Completes the p15 decision for all 200 charts of the #928 complement when combined with #934; the specified first key has 211 p13 source charts in total. The other eleven independently remain live at p17 by #937. This says nothing about the other j9 keys or any unbounded lift.

The complete dense replay exited 0 after processing the 200 old charts and verifying 23,716 nonzero constant vetoes in the 196 new charts. Full stdout SHA-256 `02c5352dbb08680155a36d0b316f777f4f2ecb323b5d8b1672844d8c8b9ab5a3`. The compact included 203-line receipt preserves every chart row and raw control. `compact29.py` independently rebuilds both normalized digests; `raw29_verify.py` separately evaluates all 33 original rows and 32 final-direction invariances on the raw controls.

```sh
python3 -u -B row29_all.py lift15_four.py partition14.py "$D" > full.out
grep -E '^(ROW29|RAW29|TOTAL29) ' full.out > row29_receipt.out
python3 -I -S -B compact29.py row29_receipt.out
python3 -I -S -B raw29_verify.py row29_receipt.out
```

**第 29 行单独排除了其余 196 张图的全部 \(11^{15}\) 根。** 在 #928 固定的 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)、原标签 \((1740,1722,1688,1362)\)、父参数 \((1,47,9,0)\) 和首位键 \((8,10,3,0,5)\) 内，每张图的 121 个 \(11^{14}\) 仿射子块都给出**常数非零**的投影原第 29 行。196 张图共检查了 23,716 个子块，恒零与真正变化两栏均为零。证书只覆盖 #928 的 200 张图中此前未判定的 196 张。此前另行计算的十一张图不在本次范围内。

| \(F_{29}/11^{14}\bmod11\) | 图数 | 子块数 |
|---:|---:|---:|
| 2 | 33 | 3,993 |
| 6 | 44 | 5,324 |
| 7 | 32 | 3,872 |
| 8 | 44 | 5,324 |
| 10 | 43 | 5,203 |
| 恒零 | 0 | 0 |
| 变化 | 0 | 0 |

逐图输出以完整 \(11^{13}\) 系数指纹为键。下表给出同一账本的压缩形式。每条记录是 `q11 前三项 / 图数 / 进位`，配合左列的 \(z_7\) 前三项定位祖先组。每张所列图的计数均为 `(非零常数 121, 恒零 0, 变化 0)`。两张四次图和先前已核验的两张普通图已从表中扣除。

| \(z_7\) 前三项 | 祖先组 |
|---|---|
| `(71,39,7)` | `(67,0,7) / 10 / 10`；`(69,0,7) / 10 / 7` |
| `(32,21,3)` | `(94,0,10) / 11 / 6`；`(89,0,9) / 11 / 7` |
| `(103,58,10)` | `(52,0,5) / 11 / 8` |
| `(64,40,6)` | `(42,0,4) / 11 / 6`；`(100,0,10) / 11 / 2` |
| `(25,11,2)` | `(23,0,2) / 11 / 10`；`(36,0,3) / 11 / 8` |
| `(96,48,9)` | `(62,0,6) / 11 / 8`；`(100,0,10) / 11 / 10` |
| `(57,30,5)` | `(6,1,0) / 11 / 2`；`(10,0,0) / 11 / 6` |
| `(18,12,1)` | `(95,0,10) / 11 / 2`；`(51,0,5) / 11 / 8` |
| `(89,49,8)` | `(56,0,6) / 11 / 6`；`(35,0,3) / 11 / 7` |
| `(50,20,4)` | `(21,0,2) / 11 / 10` |

### 为什么一行足够

设 \(p=11\)，\(Q=F_{\rm tail}/p^4\)。冻结的 27 枢轴图留下原行 \(14,15,28,29,30,31\)。对每张图，我在域上验证了六维尾包中的第 3 个单位协向量属于 \(\Pi=D_{\rm left}B_{\rm left}\) 的行空间。因而在真实旧根叶上，原第 29 行除 \(p^{14}\) 得到的进位确实是剩余投影门的一行。

回放把 \(Q\) 精确读到模 \(p^{11}\)，构造新的正规截面，再依次限制到两层未约化整数截面，才逐系数除 \(p^{10}\)。旧 \(p^7\) 正规位的单位斜率在加入新 \(\theta\) 位后保持，因为该位移至少含 \(p^6\)，混合反馈超出当前精度。随后逐系数检查四个下一 \(\theta\) 方向和 \(U\) 的 \(p^8\) 正规方向均保持这一原行。它们的任意组合也保持该行，高阶反馈至少含 \(p^{14}\) 于 \(Q\) 中。于是每个常数非零的子块整体被排除。解算器只用于恢复旧 \(11^{14}\) 仿射子块，没有求解新的高维 \(11^{15}\) 门。

```text
#928 200 图旧计数账本     629ada0e4adb0008d2b6da119f82c0a6ab521ba253ea8aaf76a34d29c6e6b6a1
本次 200 图完整稀疏回执 cbf9e3a7f3a6005ce978613f27516af332054756069ab2db555a21983df34e7b
196 图逐图计数          f662174b508b0a93f0860dd7617d5d3a5829563e7e032f3ff4052b55c561a318
196 图计数及系数回执    7e506810968c59e0bfb9b8937feb853b801a09ea170251bd29e0a113211afbae
```

全批稀疏回放已完成。下方冻结栈增量入口另在 `14a0c898…` 上跑到退出码 0，逐块系数散列与全批相同。发布端已完成该入口的全批独立重跑，见上方回执。

### 可运行的逐图导出

保存为 `row29.py`。它使用前两轮的完整 `lift15.py`、`partition14.py`，保留其源文件 SHA 和旧计数检查。每行 `ROW29` 输出完整图指纹、按常数 \(0,\ldots,10\) 及最后一栏 `V` 排列的计数、总块数和逐块系数散列。程序可追加一个逗号分隔的完整图指纹列表来只跑指定图。 [#928 旧分区](https://github.com/Samsen879/a303656/pull/928) · [冻结 #771 算术栈](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts)

```bash
python -u -B row29.py lift15.py partition14.py a303656-codex-audit/evidence/771
```

