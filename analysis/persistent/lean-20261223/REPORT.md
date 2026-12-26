F1–F4 与 F5 的有限 D-CRIT 判据已证，截断面板的数值证书作为显式前提保留。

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
|`AC.IP.fibre_nat`、`AC.IP.partition`、`AC.IP.row_formula`、`AC.IP.row_class`、`AC.IP.fibre_matching`|dossier §2.1 L77–86|
|`AC.IP.weight_eq`、`AC.IP.weight_bound`、`AC.IP.lifted_density`|D-CRIT §2 L24–28，TARGET §2 L23|
|`AC.Grid.sliceCard_eq`、`AC.IP.count_bound`、`AC.IP.trace_one`|D-CRIT §2 式 (1)，L30–46|
|`AC.avoids_iff`、`AC.bill_eq`|dossier §2.2 L90–108，TARGET §2 L46–54|
|`AC.second_le_Phi`、`AC.Phi_le_Psi`、`AC.dcrit_phi`|D-CRIT §§4–5 式 (5)、(6)、(9)|
|`AC.dcrit`、`AC.dcrit_period`、`AC.finite_certificate`|D-CRIT §§2–6，尤其 L103–107、131–137、153–161|
|`AC.subpanel_bound`|D-CRIT §10 L395，TARGET §2 L46–54|

## FINDINGS

目前未发现已核实的数学缺口。

## 剩余的 sorry 和难点

当前 0 处 sorry，尚未写出的结论见 STATUS.md。当前账户没有预装 Lean。工具链与依赖均已安装，官方缓存 CONNECT 403，改在本地分批编译。

## 复现命令

在本目录按 [TOOLCHAIN.md](TOOLCHAIN.md) 设置环境，运行 `lake build && python3 -I -B code/compare.py --check && python3 -B code/audit.py --check`。

## 唯一最好的下一步

在同一自适应测度下验证新旧二阶费用的合并及正部拆分，连接 §10 式 (12)、(14)。
