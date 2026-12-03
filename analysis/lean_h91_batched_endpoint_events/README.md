# 批量端点事件的 Lean 证书

对应 [#3120 的固定版本 b86c8cc531b9cf5bf3362c2d3719ddb48690bcbc](https://github.com/Samsen879/a303656/tree/b86c8cc531b9cf5bf3362c2d3719ddb48690bcbc/analysis/h91_frozen_batch_boundary_events)。Lean 4.28.0 Std。源码原样复用 #3082 后的 BoundaryEvents.lean，SHA-256 为 408eaecd51ac622c799652044c19efefe7173fa786b49a81dbbd4ea71b350a03。

## 精确接口

- 窗口是闭整数区间 [L+s,R+s]，且 L≤R。事件键 s 对应从 s−1 到 s。若 B 是 0–1 veto 指示函数，通过数的改变量为 B(L+s−1)−B(R+s)。负号属于进入时的 veto，正号属于离开时的 veto。
- ExactMasks 要求每侧物理地址表单独无重复，并在所请求的步上与 B 完全相符。同一物理地址可以分别离开和进入，各保留自己的事件。
- net 对每个键将全部带符号出现求和。keys 恰好收集非零净额键，每键一次，升序排列。batch_scan_prefixes 证明每个记录值等于该键处的完整前缀。prefix_perm 和 batch_scan_perm 证明任意事件排列保留同一前缀及批量扫描。cancel_pair 证明同键的 +d 和 −d 可以同时删去，即使该键还有其他事件。
- window_scan_values 给出扫描值与每个合法整数位移上的值之间的充要对应。window_scan_extrema 给出确切上下界且两者都实际达到。给定内部锚点，left_value_from_anchor 只用锚点前的事件恢复左端值。位移范围写成 [a,a+n]，其中 n 为自然数，涵盖包括单点的所有非空有符号闭整数区间。

这是有限列表模型。它按出现列表检查事件支持，未给出原程序归并的复杂度保证。完整 H91 端点掩码与宽窗锚点仍是外部输入，Lean 不执行原始面板或 Python 扫描。

## 固定控制

原生事件键 −999906 的出去和进来地址分别为 −1000000000999907 和 999999999000094。按固定记录，两点均 veto，已知前值与后值均为 72。Lean 核验两个事件键相同、净额为零、交换顺序仍只记录 [72]。若逐条记录，原顺序虚增到 73，反顺序虚减到 71。另一个完全求值的小模型在 [−2,3] 得到极值 0 和 2，并拒绝遗漏进入地址的掩码。

原生输入 ROOT_REPLAY.txt SHA-256 为 a87be2703faf8cf8a271b3cf116fbb1c98dffaf4d39c54e1bf9b25e79323fee3。固定 PROOF.md 为 2d71c5848095c2170d7f0ea89521792204192b2ab1b831629448a0701fd0dc2d，h91_boundary_event_sweep.py 为 6e37d7e7066c50e607a72ae2a9067f9994a3f44805ecfce4aabce4772af4dd7c。

## 冷复验

在空目录应用补丁，然后运行。

~~~sh
bash replay.sh
~~~

可用 Elan 的 lean-toolchain，也可通过环境变量 LEAN 指定 Lean 4.28.0 release 二进制。该脚本校验源码、README、脚本和工具链标记的哈希，然后在临时目录从源文件编译。声明级审计覆盖 28 项，数值控制使用内核的 decide +kernel。

如手头有固定 #3120 的 ROOT_REPLAY.txt，可独立再生五个 Lean 常数。提取器只读这一份文件。

~~~sh
set -o pipefail
python3 -IB extract_pair.py PATH_TO_ROOT_REPLAY.txt | cmp NativePair.lean -
~~~
