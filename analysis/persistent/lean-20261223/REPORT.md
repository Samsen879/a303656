已完成 F1–F3，变参数 Lemma 3.2、边际 inflation 及真实 CRT 乘积上的有序 pair 界均通过 Lean 与传递公理审计。


## 已形式化的定理

|Lean 名称|原文出处|
|---|---|
|`AC.adapted_iff`、`AC.adapted_slice`|D-CRIT §3，L50–53|
|`AC.normalize`、`AC.badFactor_mass`、`AC.charge_le`、`AC.r_le`|D-CRIT §§3–4，L54–68、90|
|`AC.P_step`、`AC.P_marginal`、`AC.prefix_atom`、`AC.final_mass`|D-CRIT §3，L54–61|
|`AC.lemma32`、`AC.exists_uncovered`|D-CRIT §3 式 (2)–(3)，L63–75|
|`AC.inflate`、`AC.density_inflation`|D-CRIT §4 式 (4)，L83–90|
|`AC.Grid.Fits.trace_count`、`AC.Grid.Fits.trace_le`|D-CRIT §2 (1)，L30–46|
|`AC.Grid.pair_identity`、`AC.Grid.pair_le`|D-CRIT §5 (7)–(8)，L111–131|
|`AC.second_le_psi`、`AC.subfamily_second`|D-CRIT §§4–5 (5)、(9)，L92–137 与 TARGET §2 L36–49|
|`AC.IP.periods`、`AC.IP.support_nonempty`、`AC.value_exp`|dossier §2.1 L73–81，D-CRIT §2 L15–28|

## FINDINGS

目前未发现已核实的数学缺口。

## 剩余的 sorry 和难点

当前 0 处 sorry，尚未写出的结论见 STATUS.md。当前账户没有预装 Lean。工具链与依赖均已安装，官方缓存 CONNECT 403，改在本地分批编译。

## 复现命令

在本目录按 [TOOLCHAIN.md](TOOLCHAIN.md) 设置环境，运行 `lake build && python3 -B code/audit.py --check`。

## 唯一最好的下一步

把纤维的行列单射与 trace 计数对接。
