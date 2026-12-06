# X5 · A303656 的 ppm 数值复算

四个目标均按指定顺序逐位匹配。源 PR 的实际 head 与固定 SHA 一致。复算使用 `inputs.lock` 中的 Git 对象和文件 SHA-256，解析前提见 [premises.md](premises.md)。

| 目标 | 实测输出 | 数值范围 |
| --- | --- | --- |
| [#166](https://github.com/Samsen879/a303656/pull/166) | `664964/10^9` | 36 个固定相位的 squarefree terminal zero 上界。有限逆矩到 35803，有限尾核对 660,776 行，再代入冻结的解析余项。 |
| [#238](https://github.com/Samsen879/a303656/pull/238) | `227803047565269/10^18`、`230534015944024/10^18` | 实际整数窗口总体及最坏固定模 216 切片的上极限。 |
| [#1529](https://github.com/Samsen879/a303656/pull/1529) | `224.202027299178 ppm` | 总体上极限。全物理地址聚合覆盖 695,533,608 次切片地址，运行 108 个有理数控制。固定切片最大值为 `226.886965867679 ppm`。 |
| [#2056](https://github.com/Samsen879/a303656/pull/2056) | `224.201827084073 ppm` | 总体上极限。复算 36 个相位各 124,960 个状态的 mod-43 整数最小值与 216 切片的精确聚合。偶、奇切片上界分别为 `225.001625411569 ppm`、`226.886806759915 ppm`。 |

#166 原程序同时报告 `665/10^6` 和精确分数。表中的目标值由精确分数乘以 `10^9` 向上取整。#1529 沿用原程序的 binary64 逐运算向外舍入，最终分数汇总及目标比较以整数进行。#2056 的切片分数输入与固定 #1592 文件逐字节相同。

在本目录运行 `bash make_ppm.sh`。逐行输出及耗时见 [results.csv](results.csv)，环境与命令见 [REPLAY.md](REPLAY.md)。

```text
=== TASK CARD ===
Task: X5，四个冻结版本的 ppm 数值复算。
Result (one sentence): 四个目标均逐位匹配，最远到 #2056 的 224.201827084073 ppm。
Exact scope of what was computed or checked: 指定 head、输入 SHA-256、四套原始计算及目标输出。解析前提沿用固定源 PR。
Mismatches / failures / UNKNOWN items: 无。
How to verify (one command): bash make_ppm.sh
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
