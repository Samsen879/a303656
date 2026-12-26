已完成 F1，变参数 Lemma 3.2 及共同避点推论通过 Lean 编译与传递公理审计。

## 已形式化的定理

|Lean 名称|原文出处|
|---|---|
|`AC.adapted_iff`、`AC.adapted_slice`|D-CRIT §3，L50–53|
|`AC.normalize`、`AC.badFactor_mass`、`AC.charge_le`、`AC.r_le`|D-CRIT §§3–4，L54–68、90|
|`AC.P_step`、`AC.P_marginal`、`AC.prefix_atom`、`AC.final_mass`|D-CRIT §3，L54–61|
|`AC.lemma32`、`AC.exists_uncovered`|D-CRIT §3 式 (2)–(3)，L63–75|

## FINDINGS

目前未发现已核实的数学缺口。

## 剩余的 sorry 和难点

当前 0 处 sorry，尚未写出的结论见 STATUS.md。当前账户没有预装 Lean。工具链与依赖均已安装，官方缓存 CONNECT 403，改在本地分批编译。

## 复现命令

在本目录按 [TOOLCHAIN.md](TOOLCHAIN.md) 设置环境，运行 `lake build && python3 -B code/audit.py --check`。

## 唯一最好的下一步

证明 §4 式 (4)，只对事件实际读取的坐标支付 inflation。
