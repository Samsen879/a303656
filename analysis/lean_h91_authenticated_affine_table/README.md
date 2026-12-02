# 有限仿射提升表的校准与覆盖

这是独立的 Lean 4.28.0 Std 平面源码。复用了 [#3096](https://github.com/Samsen879/a303656/pull/3096) 的仿射周期和 823 数据，以及上一版有限嵌套奇偶计数模块。

## 校验与结论

`panelCheck` 检查面板中的每个素数标签都有覆盖用的表项，每个声明的规范根余数都有对应分支，每条分支也确实来自其根表。对每一行，它检查斜率逆元、子周期 `T*p` 和子余数 `a+T*digit(p,A,i)`，其中 `digit(p,A,i) = (-A*i) % p`。同一个标签可以有多张表，覆盖按物理点取并集。

`checked_panel` 自动构造 `Nested`、`Calibrated` 和 `CoversOdd`。`checked_count` 由此给出现有的有限计数上下界。检查器只遍历输入的有限表和行。证明按同余类处理地址，与物理窗口长度无关。

`checked_stop` 证明离开某个子类时父层深度是精确值。有限表停止后，最后的同余类恰是 unresolved 集合，其赋值至少达到末层深度。若删掉声明根对应的分支，有限检查直接拒绝。若同时删掉真实根和分支，原有的规范余数来源证明也随之失效。

## 外部前提

- 根阈值在根周期下保持不变，且在规范余数上等价于声明的有限根表。
- 每一仿射行的下一深度判据在局部步长模 `p` 下保持不变，且在规范余数上等价于该行的仿射零式。823 示例用已证的有符号仿射周期推出这一有限接口，原始 Pell 轨道对应和四层赋值与整除的联系仍是明确前提。
- 乐观集合中的地址满足给定允许条件，低于所选根深度的赋值在这些地址上为偶数。物理基数的解释沿用上一版对输入地址去重的约定。

## 控制

固定版本的 [#3087](https://github.com/Samsen879/a303656/blob/49b636f4ecf29a4345a6c44a9f54ee54a5df1482/analysis/h91_literal_finite_parity/replay.py)、[#3089](https://github.com/Samsen879/a303656/blob/3d7853489a2eca4ddbd705894323ea560426ac4f/analysis/h91_literal_boundary_parity_shifts/replay.py) 和 [#1434](https://github.com/Samsen879/a303656/tree/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density) 提供 823 的两个三层根余数 `9999385`、`49536485`，周期 `69764887`。原生地址 `-338825050` 落在精确三层壳上，实际四层子类错过填充窗口。另一真实地址 `328596033` 对应的表在三层停止，因此保留为 unresolved。该部分的范围是这张有限表。完整无限 Pell 等价及全窗口计数仍在外部。

反控删除第二条分支，并把第一条分支的 child 偏移一个父周期。偏移后的 child 仍符合旧的嵌套检查，新检查拒绝它。另一个独立小模型在 Lean 中证明所有局部来源前提，再用 `checked_count` 导出上下界。

## 冷复验

在空目录应用补丁后运行

```sh
bash replay.sh
```

可用附带的 Elan 固定版本，或用 `LEAN` 指定 Lean 4.28.0 二进制。脚本检查文件哈希，在临时目录从源码编译，并审计 22 个新增声明和 32 个继承声明。

可选的原生根表重放需要 #3087 和 #3089 各自的 `replay.py` 以及 #1434 的 `verify.py` 和 `base_plane_verify.py`。提取器校验原始字节，只计算 823 的两个根及其后两层提升。

```sh
set -o pipefail
python3 -IB extract823_roots.py SOURCE_3087_DIR SOURCE_3089_DIR SOURCE_1434_DIR | cmp NativeRoots.lean -
```
