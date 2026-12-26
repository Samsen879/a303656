F1 已验证前缀依赖、核表和逐点费用，有限乘积概率与总费用尚在形式化。

## 已形式化的定理

|Lean 名称|原文出处|
|---|---|
|`AC.adapted_iff`、`AC.adapted_slice`|D-CRIT §3，L50–53|
|`AC.normalize`、`AC.badFactor_mass`、`AC.charge_le`、`AC.r_le`|D-CRIT §§3–4，L54–68、90|

## FINDINGS

目前未发现已核实的数学缺口。

## 剩余的 sorry 和难点

当前 0 处 sorry，尚未写出的结论见 STATUS.md。当前账户没有预装 Lean。工具链与依赖均已安装，官方缓存 CONNECT 403，改在本地分批编译。

## 复现命令

在本目录按 [TOOLCHAIN.md](TOOLCHAIN.md) 设置环境，运行 `lake build`。

## 唯一最好的下一步

在有限非空乘积上验证边际质量保存并求和得到 (2)–(3)。
