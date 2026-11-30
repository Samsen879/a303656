# A303656 定理索引 · Wave 25

锚定已逐字读回的 [#787 固定稿](https://github.com/Samsen879/a303656/blob/e0028c8bf9f635f677295666339786a913ad25a1/analysis/research-index/FOLLOWUP.md)。本轮完成 #345 的跨图重建，固定 #1013–#1017 并独立跑完六个轻量入口。[定理范围和优先值](scope.md) · [机器清单](manifest.json) · [固定源与依赖](source-map.json)

## #345 · 四层对齐与全 121 行重建

**原 \(q=4\) 的四组物理地址逐一对齐。** 对固定 index 76、twist 1、\(x_0=1\) 的 11 个 \(q=4\) 父点，分别用原生成器的 `4-eight`、`4-nine`、`4-ten` 钩子读取真实原截面。取其七自由坐标粗图中的原模 11 地址，与已验 `4-eleven` 分片逐项比较。四层在每个父点都是**同一组 11 个地址**，共 121 个 \((\alpha,\mathrm{地址})\)。每父点在模 \(11^{10}\) 有 \(12\cdot11^{35}\) 个根，第十一层零根。该步按原图、原物理地址和原权计数。[四组精确地址](receipts/q4-join.json)

**全局 121 行逐字相同。** 原跨图断言对 \(q=1,4,8\) 全部通过，包括 \(q=8\) 每父点的 22 个物理平面和 \(22\cdot11^2\) 个互异地址。原收尾也逐父点核对全部先前层级断言、首次失败层和最后活层幂计数，并重跑 index 1 的原 33 行正反控。全局首次失败层分布为 \(6:33,\ 7:44,\ 8:11,\ 10:22,\ 11:11\)。全局行的索引是 \((q,\alpha)\in\mathbb F_{11}^2\)，与上述 \(q=4\) 的 121 个 \((\alpha,\mathrm{地址})\) 是不同对象。[重建账本](receipts/parent_ledger.txt) · [原收尾输出](receipts/tail.stdout) · [固定原账本](sources/345/parent_ledger.txt)

| 校验对象 | SHA-256 |
|---|---|
| 重建的原 121 行字节，与 #345 固定文件相同 | `022902ec79043ed8695c8555de9f36969f129aecb07963c4a454b61e7f392503` |
| 原排序 canonical 账本，与 #345、#693 固定断言相同 | `c7781f5eb5490bcb0a13ef09c1618901cdba23d404c401e67a502cc7f9d41a3e` |
| 额外 index 1 迁移控制，与 #345 固定回执相同 | `bc03b1020b69410ecd4e566eb4873fb9f1050ecb7146b87abd671fa1e91e9e79` |

## 本轮实际运行与继承范围

- **重生成前缀，203.857797 秒。** 验证固定栈 18 个输入后，执行 #345 原生成器到 `q4_tenth` 结束的全部前缀。包括第 5、6 层、`bridge`、`close_remaining`、`slice_transition`、`eighth_transition`、`native_transition` 和 `q4_tenth`。原第三轮前缀计时日志未作为运算输入。
- **接入此前实跑的 33 个部件。** Wave 22 的 \(q=8\) p9、Wave 23 的 \(q=8\) p10、Wave 24 的带符号 \(q=4\) p11，各 11 份。本轮逐字比对三份已发布清单，验证每分片 SHA-256、父点与三组 canonical 摘要。这三个阶段的算术来自前波实跑；本轮从分片重建原 `observe` 和 `chart` 状态。
- **运行原末段断言，0.270633 秒。** 用原 `same` 逐组对齐、重建末账本，再跑原 index 1 迁移检查。该次分段生成与拼接退出 0。[运行日志](receipts/rebuild.stdout) · [覆盖清单](receipts/coverage.json) · [#345 历史对照](sources/345/replay_summary.txt)

#693 的独立合并证据继续沿用。本轮重建的是它所读的 #345 部件，#693 合并器未重跑。

## 离线验收

~~~sh
python3 -B check.py
python3 -B check.py --replay-python --input-root ../../..
python3 -B check.py --replay-light --input-root ../../..
~~~

第一条只读核对冻结输入、四层地址表、收尾断言输出及六个轻量回执。第二条另核验共享原栈并重跑四个 Python 入口，#1017 读器使用共享 `evidence/771`；第三条另需 Node.js 并重跑全部六个。前缀与原收尾可用以下命令重新生成到新的输出目录。

~~~sh
python3 -B -u rebuild.py --input-root ../../.. --output receipts/rebuild-new
~~~
