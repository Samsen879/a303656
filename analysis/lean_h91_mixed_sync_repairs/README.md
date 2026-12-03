# 混合同步的有限端点修正

Lean 4.28.0 Std 单独模块。对应 [#3126 的固定版本 9153c89373a5b994d14b859473044cc0e764701c](https://github.com/Samsen879/a303656/tree/9153c89373a5b994d14b859473044cc0e764701c/analysis/h91_frozen_mixed_synchronization)。

## 定理

每条同步行携带自己的截断深度 c、精确有限深度 v(x) 和逐深度 veto 函数。原生奇偶 veto 是按 v(x) 为奇数取真。G 是两端共同的截断 veto 并集。S 是端点的同步真 veto 并集，U 是其余各行的真 veto 并集。三个并集都先按点取布尔 OR。

- miss_or 证明在端点所有下一层事件都 miss 时，S=G。
- repair_formula 证明端点修正是 (1−U)(S−G)。若 U 已挡住这一端，或仍保留一个未命中的截断 veto，修正直接为零。其余情况只需命中行的真 veto。
- mixed_exact 证明出端减入端的通过数改变量等于 (1−G)(U_out−U_in) 加出端修正减入端修正。outside_event_union 证明没有不同步 OR 变化，且两端均无下一层事件的步骤不改变通过数。
- clips_of_periods 证明宽度被每条同步行的各所选阈值周期整除，就足以共享截断深度，条件是相应深度阈值确实只依赖该模数的余数。

## 原生控制和边界

采用宽度 2000000001619537，同步 823 到深度 2，6163 到深度 1。五组原生局部控制在 Lean 里核验。共同低奇层把 U_out−U_in=1 门控为零。不同步 4519 veto 遮蔽本会值为 −1 的入端修正。两侧同时命中不同深度的原生例子分别命中 823 的第三层和 6163 的第二层。漏记入端 6163 子类把真实增量 1 错算成 0，违反 NextSound。还有一个逐深度 veto 并非奇偶判据的独立小控制。

NextSound 的外部含义是每个 miss 真能排除达到该行的 c+1 阈值。提供精确阈值表即可调用 next_sound_of_exact。ThresholdByResidue、原始 Pell 到阈值的对应、不同步 OR 的来源仍是外部前提。原生控制依据固定记录中的端点数据，辅助提取器只验证三个命名行在十个指定端点的赋值与非零数字，以及两个同步行各使用到的模 Pell 跳跃和周期整除。其余行未扫描，完整 H91 面板及原程序未在 Lean 中复验。

## 复验

在空目录应用补丁，运行 bash replay.sh。脚本校验文件哈希，按 lean-toolchain 固定的 Lean 4.28.0 release 冷编译并审计 21 项声明。也可以通过 LEAN 指定同版本的二进制。数值控制使用 decide +kernel。

可选的原生复验读取固定目录中的 ROOT_REPLAY.txt 和 h91_compressed_odd_shell_union.py。提取器校验原始字节，不加载面板入口函数。前者的 SHA-256 是 107c75dafb6824cfa2c4b7564f17bab569aef2371797d982990431963712f63a，后者是 182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2。固定的 PROOF.md 是 3af1a19f6061cc05179ff103d520a839b9033c499b2f35c150f88f59165c9827。

~~~sh
set -o pipefail
python3 -IB extract_controls.py PINNED_3126_DIRECTORY | cmp NativeMixedData.lean -
~~~
