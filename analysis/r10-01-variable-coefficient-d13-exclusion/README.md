# R10-01 原整数 D13 变系数排除

在原物理整数母域内，对所有整数 `n ≥ 2`，以下最简系数对定义的耦合图均被排除。

- `gcd(r,s)=1`，`s≠0`，`r²≠s²`。
- `(n−1)r−(n+1)s≡0 (mod P)`，其中 `P` 是固定 29 素数面板的积。
- `|r|+|s|≤2K₂₉n`，其中 `K₂₉` 由 662551 阶的准确高度比较定义。

这包括自然族 `(n+1)/(n−1)`。在实际有符号整数负圆源
`(85407175557−118189244324i)/145818665165` 上，自然族的每一阶也避开
旧 `1103/1000` 图的所有正、负及零幂取值。这个源通过原方向和两组物理窗口，
完整原整数点还需要正圆耦合、四正整数逆切及准确 stock。

## 离线复验

把固定提交中的
[原始 pinned-parent.json](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json)
保存到本地。固定源提交为 `34e9a45740dab59c18303239e30d568f2b555aa5`，
文件 SHA-256 为 `5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c`。
Git blob 为 `5a541a3eee71498db73adc02ffbef07018fcbc32`。原始固定源仅作为字节数据读取。

```sh
sha256sum -c SHA256SUMS
python3 -I -B -O replay.py --parent-json /path/to/pinned-parent.json | diff -u RECEIPT.json -
```

回放使用 Python 3.10+ 标准库和显式失败检查。它重建原始三个输入、完整整数、
原物理端点和全部 662,549 个首见证。它通过反向匹配有限域目标半角坐标，
独立于交付原包的正向范数圆及齐次半角检查来复算首见证。
同时重算首缺口、`K₂₉`、实际负圆源及有符号轨道比较常数。
[原量词、结构证明和边界](PROOF.md)

冻结 main 为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。
[PR #3519](https://github.com/Samsen879/a303656/pull/3519) 在核查时是未合并 draft，
head 为 `b1658309a62627db4650789dbb80bcbfb09a2c01`。
本证明不使用该 PR 的固定系数全阶结论或证书表。
原 R10-01 ZIP 的 SHA-256 为 `27e8ff6836e4211af73a0dc51adf592c61d2ee3d4a75f74e621ce183268a745b`。
